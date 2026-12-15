#!/usr/bin/env bash
# Instalacja panelu Arcada obok istniejacego kontenera ze strona.
set -euo pipefail
APP=/opt/arcada-src
DANE=/opt/arcada-panel/dane
WWW=/opt/arcada/www
ok(){ printf '\033[32m✓\033[0m %s\n' "$*"; }
die(){ printf '\033[31m✗ %s\033[0m\n' "$*"; exit 1; }

[ -d "$APP/panel" ] || die "Nie widzę $APP/panel - najpierw musi zadziałać arcada-sync"

# Najpierw najswiezszy kod, potem budowa. Bez tego mozna trafic w okno miedzy
# commitem a cronem arcada-sync i zbudowac obraz ze starego zrodla.
if [ -d "$APP/.git" ]; then
  if git -C "$APP" fetch -q origin main 2>/dev/null; then
    PRZED=$(git -C "$APP" rev-parse --short HEAD)
    git -C "$APP" reset --hard origin/main -q
    PO=$(git -C "$APP" rev-parse --short HEAD)
    if [ "$PRZED" = "$PO" ]; then
      ok "Kod aktualny: $PO"
    else
      ok "Kod zaktualizowany: $PRZED -> $PO"
      # Bash czyta skrypt w miare wykonywania, wiec po pobraniu nowej wersji
      # tego pliku dalej leciałaby stara. Przeladowujemy sie raz, zeby zawsze
      # dzialala wersja z wlasnie pobranego commita.
      if [ "${ARCADA_PRZELADOWANY:-0}" != "1" ] \
         && ! git -C "$APP" diff --quiet "$PRZED" "$PO" -- panel/deploy/instaluj.sh; then
        ok "Instalator sie zmienil - przeladowuje nowa wersje"
        ARCADA_PRZELADOWANY=1 exec bash "$APP/panel/deploy/instaluj.sh" "$@"
      fi
    fi
  else
    printf '\033[33m!\033[0m %s\n' "Nie udalo sie pobrac z GitHuba - buduje z tego, co jest na dysku"
  fi
fi
mkdir -p "$DANE/zdjecia" "$WWW/strona"

CADDY=$(docker ps --filter publish=443 --format '{{.Names}}' | grep -E 'caddy' | head -1 || true)
[ -n "$CADDY" ] || die "Nie widzę kontenera Caddy"
NET=$(docker inspect "$CADDY" --format '{{range $k,$v := .NetworkSettings.Networks}}{{$k}} {{end}}' | tr ' ' '\n' | grep -m1 .)
ok "Caddy: $CADDY, sieć: $NET"

cd "$APP/panel"
docker build -q -t arcada-panel:latest -f deploy/Dockerfile . >/dev/null
ok "Obraz zbudowany"

SEKRET=$(cat /opt/arcada-panel/.sekret 2>/dev/null || { openssl rand -hex 32 | tee /opt/arcada-panel/.sekret; })
chmod 600 /opt/arcada-panel/.sekret

docker rm -f arcada-panel >/dev/null 2>&1 || true
docker run -d --name arcada-panel --restart unless-stopped --network "$NET" \
  -e ARCADA_SECRET="$SEKRET" \
  -v "$DANE:/dane" \
  -v "$WWW/strona:/wynik/strona" \
  arcada-panel:latest >/dev/null
sleep 4
docker exec arcada-panel python -c "import urllib.request;urllib.request.urlopen('http://127.0.0.1:8080/zdrowie').read()" \
  && ok "Panel działa" || die "Panel nie odpowiada: docker logs arcada-panel"

# --- zasiew: tylko gdy baza jest pusta, nigdy nie nadpisuje danych klienta ---
ZIARNO=$APP/panel/zasiew-zdjecia
PUSTA=$(docker exec arcada-panel python -c "
import sqlite3
try:
    d=sqlite3.connect('/dane/arcada.db')
    print(d.execute('select count(*) from realizacja').fetchone()[0])
except Exception: print(0)
" 2>/dev/null || echo 0)
if [ "$PUSTA" = "0" ]; then
  mkdir -p "$DANE/zdjecia"
  docker cp "$ZIARNO/." arcada-panel:/ziarno >/dev/null
  for S in zasiew_prawdziwe zasiew wczytaj_zdjecia zasiew_ciekawostki; do
    docker exec -e ARCADA_ZRODLA=/ziarno/demo -e ARCADA_ZRODLA_REAL=/ziarno/prawdziwe \
      arcada-panel python /app/app/$S.py >/dev/null 2>&1 || die "Zasiew przerwany na $S"
  done
  docker exec arcada-panel rm -rf /ziarno >/dev/null 2>&1 || true
  ok "Baza zasiana: 2 obiekty prawdziwe + 5 demo (klient kasuje je w panelu jednym przyciskiem)"
else
  ok "Baza ma juz $PUSTA obiektow - zasiewu nie uruchamiam"
fi

# --- przebudowa stron z bazy: przy kazdym uruchomieniu, zeby nowy kod generatora
# --- od razu trafil na strone. Zrodlem tresci jest baza, wiec nic sie nie gubi.
ILE=$(docker exec arcada-panel python -c "
import sys; sys.path.insert(0,'/app/app')
from baza import zaloz
from budowa import zbuduj
print(zbuduj(zaloz()))
" 2>/dev/null | tail -1) || die "Strona sie nie przebudowala: docker logs arcada-panel"
ok "Strony przebudowane: $ILE plikow"

SRC=$(docker inspect "$CADDY" --format '{{range .Mounts}}{{if eq .Destination "/etc/caddy/Caddyfile"}}{{.Source}}{{end}}{{end}}')
[ -n "$SRC" ] && [ -f "$SRC" ] || die "Nie znalazłem Caddyfile"
if grep -q "handle /panel" "$SRC"; then
  ok "Wpis panelu już jest w Caddy"
else
  cp "$SRC" "$SRC.bak-panel-$(date +%Y%m%d%H%M%S)"
  python3 - "$SRC" <<'PY'
import re,sys
p=sys.argv[1]; t=open(p).read()
blok='''	handle /panel* {
		reverse_proxy arcada-panel:8080
	}
'''
t=re.sub(r'(arcadaconcept\.pl \{\n)', r'\1'+blok, t, count=1)
open(p,'w').write(t)
PY
  grep -q "handle /panel" "$SRC" \
    || die "Nie znalazłem bloku arcadaconcept.pl w Caddyfile - wpis panelu NIE został dodany. Kopia: $SRC.bak-panel-*"
  docker exec "$CADDY" caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile >/dev/null 2>&1 \
    || die "Caddy nie przyjął konfiguracji - przywróć kopię $SRC.bak-panel-*"
  docker exec "$CADDY" caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile >/dev/null 2>&1 || docker restart "$CADDY" >/dev/null
  ok "Panel dodany do Caddy"
fi

# ---- naglowki dla strony publicznej ---------------------------------------
# Caddy nie ustawial zadnych naglowkow dla arcadaconcept.pl - no-cache i
# x-robots-tag przychodza z wewnetrznego kontenera arcada. Dokladamy tu dlugi
# cache na zdjecia i fonty (nie zmieniaja sie, a wazyly 1,3 MB przy kazdym
# wejsciu) oraz HSTS i ostrozne CSP.
# Plik Caddy jest wspolny dla 12 witryn i bywa nadpisywany przez wdrozenia
# PartsHuba, dlatego ten krok jest idempotentny i powtarza sie przy kazdym
# wdrozeniu. Gdy Caddy nie przyjmie konfiguracji, wracamy do kopii SAMI,
# zamiast zostawiac polamany plik.
if grep -qF 'header /strona/img/* Cache-Control' "$SRC"; then
  # wersja bez "defer" tylko dopisywala sie do naglowka z kontenera - wycinamy ja
  cp "$SRC" "$SRC.bak-naglowki-stare-$(date +%Y%m%d%H%M%S)"
  python3 - "$SRC" <<'USUN'
import re, sys
t = open(sys.argv[1], encoding='utf-8').read()
t = re.sub(r'\n\t# arcada-naglowki\n(?:\theader [^\n]*\n)+', '\n', t, count=1)
open(sys.argv[1], 'w', encoding='utf-8').write(t)
USUN
  ok "Usunieto stara wersje naglowkow"
fi
if ! grep -q "arcada-naglowki" "$SRC"; then
  KOPIA="$SRC.bak-naglowki-$(date +%Y%m%d%H%M%S)"
  cp "$SRC" "$KOPIA"
  python3 - "$SRC" <<'WSTAW'
import re, sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
blok = (
 '\t# arcada-naglowki\n'
 '\t# "defer" jest tu konieczne: bez niego Caddy DOPISUJE wartosc do tej,\n'
 '\t# ktora przychodzi z kontenera arcada, i wychodzi\n'
 '\t# "public, max-age=31536000, immutable, no-cache" - czyli no-cache wygrywa.\n'
 '\theader /strona/img/* {\n'
 '\t\tCache-Control "public, max-age=31536000, immutable"\n'
 '\t\tdefer\n'
 '\t}\n'
 '\theader /strona/fonts/* {\n'
 '\t\tCache-Control "public, max-age=31536000, immutable"\n'
 '\t\tdefer\n'
 '\t}\n'
 '\theader Strict-Transport-Security "max-age=31536000"\n'
 '\theader Content-Security-Policy "frame-ancestors \'self\'; object-src \'none\'; base-uri \'self\'"\n')
nowy, ile = re.subn(r'(arcadaconcept\.pl \{\n)', lambda m: m.group(1) + blok, t, count=1)
if ile != 1:
    sys.exit('nie znalazlem bloku arcadaconcept.pl')
open(p, 'w', encoding='utf-8').write(nowy)
WSTAW
  if ! grep -q "arcada-naglowki" "$SRC"; then
    cp "$KOPIA" "$SRC"
    printf '\033[33m!\033[0m %s\n' "Nie dodalem naglowkow - blok arcadaconcept.pl nie pasowal. Plik nietkniety."
  elif docker exec "$CADDY" caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile >/dev/null 2>&1; then
    docker exec "$CADDY" caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile >/dev/null 2>&1 \
      || docker restart "$CADDY" >/dev/null
    ok "Naglowki dodane: cache na zdjecia i fonty, HSTS, CSP"
  else
    # Nie przerywamy wdrozenia: naglowki to dodatek, a "die" tutaj zostawiloby
    # wartownika w petli - probowalby co 2 minuty, bo znacznik zapisuje sie nizej.
    cp "$KOPIA" "$SRC"
    docker exec "$CADDY" caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile >/dev/null 2>&1 || true
    printf '\033[33m!\033[0m %s\n' "Caddy nie przyjal naglowkow - przywrocilem kopie $KOPIA. Reszta wdrozona."
  fi
else
  ok "Naglowki juz sa w Caddy"
fi

# ---- samoczynne wdrozenia -------------------------------------------------
# Po tym kroku nowy commit na GitHubie wjezdza na serwer bez niczyjego udzialu.
if [ -d "$APP/.git" ]; then
  cat > /usr/local/bin/arcada-wdroz <<'WDROZ'
#!/usr/bin/env bash
# Wdraza nowy commit sam: porownuje origin/main ze znacznikiem wdrozonego
# commita i odpala instalator, gdy sie roznia.
set -u
APP=/opt/arcada-src
LOG=/var/log/arcada-wdroz.log
exec 9>/var/lock/arcada-wdroz.lock 2>/dev/null || exit 0
flock -n 9 || exit 0
cd "$APP" || exit 0
git fetch --depth 1 origin main -q 2>/dev/null || exit 0
NOWE=$(git rev-parse origin/main 2>/dev/null)
# Nie porownujemy z HEAD: arcada-sync co 2 minuty robi reset --hard origin/main,
# wiec HEAD jest rowny origin/main, zanim wartownik zdazy spojrzec. Zrodlem prawdy
# jest to, co faktycznie zostalo wdrozone - znacznik zapisuje instalator na koncu.
STARE=$(cat /var/lib/arcada/wdrozony 2>/dev/null || true)
[ -z "$NOWE" ] || [ "$NOWE" = "$STARE" ] && exit 0
echo "$(date '+%F %T')  nowy commit ${NOWE:0:8} - wdrazam" >> "$LOG"
if bash "$APP/panel/deploy/instaluj.sh" >> "$LOG" 2>&1; then
  echo "$(date '+%F %T')  gotowe ${NOWE:0:8}" >> "$LOG"
else
  echo "$(date '+%F %T')  BLAD wdrozenia ${NOWE:0:8}" >> "$LOG"
fi
WDROZ
  chmod +x /usr/local/bin/arcada-wdroz
  # Znacznik wdrozonego commita: zapisujemy go po kazdym udanym przejsciu
  # instalatora, zeby wartownik mial z czym porownac origin/main.
  mkdir -p /var/lib/arcada
  git -C "$APP" rev-parse HEAD > /var/lib/arcada/wdrozony 2>/dev/null || true
  if ! crontab -l 2>/dev/null | grep -q arcada-wdroz; then
    (crontab -l 2>/dev/null; echo "*/2 * * * * /usr/local/bin/arcada-wdroz") | crontab -
    ok "Samoczynne wdrozenia wlaczone (co 2 minuty)"
  else
    ok "Samoczynne wdrozenia juz dzialaja"
  fi
fi

# ---- meldunek o wdrozeniu -------------------------------------------------
# Log wdrozen lezy w /var/log i nikt go zdalnie nie przeczyta. Zapisujemy wiec
# stan do wolumenu panelu, zeby /panel/zdrowie powiedzial, co naprawde wjechalo.
python3 - "$APP" "$DANE" "${ILE:-?}" <<'MELDUNEK'
import json, subprocess, sys, datetime
app, dane, ile = sys.argv[1], sys.argv[2], sys.argv[3]
try:
    commit = subprocess.run(['git', '-C', app, 'rev-parse', '--short', 'HEAD'],
                            capture_output=True, text=True).stdout.strip()
except Exception:
    commit = '?'
with open(dane + '/wdrozenie.json', 'w', encoding='utf-8') as f:
    json.dump({'commit': commit, 'czas': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
               'stron': ile}, f, ensure_ascii=False)
MELDUNEK
ok "Meldunek zapisany - stan widac pod /panel/zdrowie"

echo
echo "Panel:  https://arcadaconcept.pl/panel"
echo "Przy pierwszym wejściu ustawisz hasło (min. 8 znaków)."
echo "Baza i zdjęcia: $DANE  (poza obrazem, przetrwają aktualizacje)"
echo "Wdrożenia:      automatyczne, log w /var/log/arcada-wdroz.log"
