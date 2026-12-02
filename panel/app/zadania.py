# -*- coding: utf-8 -*-
"""Prywatna lista zadan projektu. Osobne logowanie (adam + wlasne haslo),
niezaleznie od hasla panelu - Arcada tego nie widzi i nie ma do tego linku.
Haslo ustawia sie przy pierwszym wejsciu i laduje jako hash w bazie,
wiec nie ma go w repozytorium (repo jest publiczne)."""
import datetime
from flask import Blueprint, request, redirect, session
from markupsafe import escape
import bcrypt
from baza import zaloz, log
from szablon import CSS, sygnet, ZIE, MUT

bp = Blueprint('zadania', __name__)
LOGIN = 'adam'
KLUCZ = 'zadania_haslo'

STATUSY = [('do zrobienia','Do zrobienia'),('w toku','W toku'),
           ('czeka','Czeka'),('zrobione','Zrobione')]
BARWY   = {'do zrobienia':'#5A625E','w toku':'#1F5C4A','czeka':'#9A6B1F','zrobione':'#7A837E'}

SCHEMA = """
CREATE TABLE IF NOT EXISTS zadanie (
  id        INTEGER PRIMARY KEY,
  grupa     TEXT NOT NULL DEFAULT '',
  tytul     TEXT NOT NULL,
  opis      TEXT NOT NULL DEFAULT '',
  kto       TEXT NOT NULL DEFAULT '',
  termin    TEXT NOT NULL DEFAULT '',
  status    TEXT NOT NULL DEFAULT 'do zrobienia',
  kwota     TEXT NOT NULL DEFAULT '',
  kolejnosc INTEGER NOT NULL DEFAULT 0,
  utworzono TEXT NOT NULL DEFAULT (datetime('now'))
);
"""

# grupa, tytul, opis, kto, termin, status
ZIARNO = [
 ('Czeka na Arcadę','Zdjęcia z realizacji w Dębnie','Obiekt nie ma ani jednego zdjęcia. Realizacja bez zdjęcia wygląda na wpisaną na siłę.','Arcada','2026-12-11','czeka'),
 ('Czeka na Arcadę','Dodatkowe zdjęcia z Kościelca','Mamy przed i po. Brakuje detali i dokumentacji z przebiegu prac.','Arcada','2026-12-11','czeka'),
 ('Czeka na Arcadę','Wykształcenie, doświadczenie i uprawnienia Huberta','Numer uprawnień i izba. Bez tego nie można napisać na stronie, że je ma.','Arcada','2026-12-11','czeka'),
 ('Czeka na Arcadę','Wykształcenie, doświadczenie i uprawnienia Macieja','Jak wyżej.','Arcada','2026-12-11','czeka'),
 ('Czeka na Arcadę','Portret Macieja','Hubert ma, Maciej nie. Kolorowy, nie czarno-biały.','Arcada','2026-12-11','czeka'),
 ('Czeka na Arcadę','Numery i daty wpisu do rejestru','Z kart ewidencyjnych: Kościelec i Dębno.','Arcada','2026-12-11','czeka'),
 ('Czeka na Arcadę','Skany map z epoki plus prawa do publikacji','Dwa miejsca na stronach obiektów stoją puste.','Arcada','2026-12-18','czeka'),
 ('Czeka na Arcadę','Potwierdzenie, czy Dębno to ich realizacja','Nie mam na to potwierdzenia w żadnym dokumencie. Sprawdzić przed publikacją.','Arcada','2026-12-08','czeka'),

 ('Decyzje Adama','Wybór układu podstrony obiektu: A, B, C czy D','Cztery warianty są na serwerze jako uklad-a.html do uklad-d.html. Po wyborze wdrażam na wszystkie obiekty i kasuję resztę.','Adam','2026-12-04','do zrobienia'),
 ('Decyzje Adama','Czy przenosimy stronę z /strona/ do katalogu głównego','Dziś w katalogu głównym jest wizytówka „strona powstaje”. Podkatalog osłabia adres.','Adam','2026-12-04','do zrobienia'),
 ('Decyzje Adama','Skrzynka pocztowa w domenie do formularza','Bez niej formularz kontaktowy nie wysyła. Potrzebny adres i dane SMTP.','Adam','2026-12-09','do zrobienia'),
 ('Decyzje Adama','Przekazanie hasła panelu Hubertowi','Panel stoi pod arcadaconcept.pl/panel. Hasło ustawione przy pierwszym wejściu.','Adam','2026-12-04','do zrobienia'),

 ('Moja robota','Wdrożenie wybranego układu na wszystkie obiekty','Plus kasacja wariantów uklad-a do uklad-d z serwera.','ja','2026-12-08','do zrobienia'),
 ('Moja robota','Formularz kontaktowy wpięty w skrzynkę domenową','Po otrzymaniu danych skrzynki.','ja','2026-12-11','do zrobienia'),
 ('Moja robota','Przeniesienie z /strona/ do katalogu głównego','Adresy kanoniczne, mapa witryny i okruchy przeliczą się same. Zostaje 301 ze starych adresów.','ja','2026-12-15','do zrobienia'),
 ('Moja robota','Zdjęcie znacznika noindex','Dopiero po usunięciu obiektów fikcyjnych. Inaczej Google zaindeksuje pięć wymyślonych realizacji.','ja','2026-12-16','do zrobienia'),
 ('Moja robota','Search Console: weryfikacja domeny i zgłoszenie mapy witryny','Bez tego nie widać, na co strona się wyświetla.','ja','2026-12-16','do zrobienia'),
 ('Moja robota','Wizytówka Google: kategorie, obszar, usługi, zdjęcia','Obszar działania: cała Polska, nie promień od Żychlina. Zdjęcia tylko z prawdziwych realizacji.','ja','2026-12-18','do zrobienia'),
 ('Moja robota','Kolejne poradniki, po jednym na dwa tygodnie','Sześć jest. Lista kolejnych fraz w dokumencie SEO.','ja','2027-01-08','do zrobienia'),
 ('Moja robota','Przegląd w Search Console: pozycje, wyświetlenia, zapytania','Pierwszy sensowny odczyt dopiero po około sześciu tygodniach od indeksacji.','ja','2027-01-29','do zrobienia'),

 ('Po projekcie','Płatne kampanie Google Ads','Plan gotowy w dokumencie SEO: cztery grupy, wykluczenia, podział budżetu. Data startu otwarta.','Adam','','czeka'),

 ('Zrobione','Dział Poradnik: sześć tekstów','Koszty, zakres ochrony, pozwolenie, zakup obiektu, okna, materiały. Article, FAQPage i BreadcrumbList w każdym.','ja','2026-11-27','zrobione'),
 ('Zrobione','Polityka prywatności','Serwis nie używa cookies ani analityki, więc polityka mówi to wprost. Link w stopce.','ja','2026-11-27','zrobione'),
 ('Zrobione','Rozbudowa kontaktu i dofinansowań','Kontakt 836 na 3020 znaków, dofinansowania 1583 na 6111.','ja','2026-11-27','zrobione'),
 ('Zrobione','Panel na serwerze pod /panel','Obsługa prefiksu ścieżki plus przebudowa stron przy każdej instalacji.','ja','2026-11-27','zrobione'),
 ('Zrobione','Audyt techniczny 21 stron','Zero martwych linków, zero błędów JS, zero problemów z kontrastem. Przy okazji cztery błędy naprawione.','ja','2026-11-27','zrobione'),

 ('Pieniądze i etapy','Potwierdzić z Arcadą podział na etapy i terminy płatności','Podział 50/30/20 poniżej to propozycja, nie ustalenie. Kwoty wpisz w kolumnie obok - zapisują się tylko w bazie na serwerze, nie ma ich w kodzie.','Adam','2026-12-04','do zrobienia'),
 ('Pieniądze i etapy','Etap 1 - faktura (50%)','Oddane: 21 podstron, panel redakcyjny, dział poradników, polityka prywatności, audyt techniczny.','Adam','2026-12-04','do zrobienia'),
 ('Pieniądze i etapy','Etap 1 - wpływ płatności','Przy 14 dniach od faktury. Zmień, jeśli umówiliście inny termin.','Adam','2026-12-18','czeka'),
 ('Pieniądze i etapy','Etap 2 - faktura (30%)','Po publikacji: przeniesienie do katalogu głównego, zdjęcie noindex, Search Console, wizytówka Google, działający formularz.','Adam','2026-12-18','czeka'),
 ('Pieniądze i etapy','Etap 2 - wpływ płatności','Przy 14 dniach od faktury.','Adam','2027-01-04','czeka'),
 ('Pieniądze i etapy','Etap 3 - faktura (20%)','Odbiór: obiekty fikcyjne usunięte, materiały od Arcady wprowadzone, panel i dokumentacja przekazane. Termin zależy od tego, kiedy Arcada dostarczy zdjęcia i dane.','Adam','2027-01-08','czeka'),
 ('Pieniądze i etapy','Etap 3 - wpływ płatności','Przy 14 dniach od faktury.','Adam','2027-01-22','czeka'),
]


def _db():
    d = zaloz()
    d.executescript(SCHEMA)
    if 'kwota' not in {r[1] for r in d.execute('PRAGMA table_info(zadanie)')}:
        d.execute("ALTER TABLE zadanie ADD COLUMN kwota TEXT NOT NULL DEFAULT ''")
    # ile pozycji ziarna juz weszlo - dzieki temu dopisanie nowych na koncu listy
    # trafia tez do bazy, ktora byla zasiana wczesniej, i nie wskrzesza skasowanych
    r = d.execute("SELECT wartosc FROM ustawienie WHERE klucz='zadania_zasiew'").fetchone()
    if r is None:
        # baza sprzed wprowadzenia znacznika: dokladamy po tytule to, czego nie ma
        sa = {w['tytul'] for w in d.execute('SELECT tytul FROM zadanie')}
        brak = [(i, z) for i, z in enumerate(ZIARNO) if z[1] not in sa]
        for i, (g, t, o, k, term, st) in brak:
            d.execute('INSERT INTO zadanie(grupa,tytul,opis,kto,termin,status,kolejnosc)'
                      ' VALUES(?,?,?,?,?,?,?)', (g, t, o, k, term, st, i))
        if brak: log(d, f'Zasiano {len(brak)} zadań')
    else:
        bylo = int(r['wartosc'])
        for i in range(bylo, len(ZIARNO)):
            g, t, o, k, term, st = ZIARNO[i]
            d.execute('INSERT INTO zadanie(grupa,tytul,opis,kto,termin,status,kolejnosc)'
                      ' VALUES(?,?,?,?,?,?,?)', (g, t, o, k, term, st, i))
        if bylo < len(ZIARNO): log(d, f'Dopisano {len(ZIARNO)-bylo} zadań z ziarna')
    d.execute("INSERT OR REPLACE INTO ustawienie(klucz,wartosc) VALUES('zadania_zasiew',?)",
              (str(len(ZIARNO)),))
    d.commit()
    return d


def _hash(d):
    r = d.execute('SELECT wartosc FROM ustawienie WHERE klucz=?', (KLUCZ,)).fetchone()
    return r['wartosc'] if r else ''


def _strzez():
    """Zwraca None gdy zalogowany, inaczej przekierowanie na logowanie."""
    if not session.get('zadania_ok'):
        return redirect('/zadania/logowanie')
    return None


@bp.route('/zadania/logowanie', methods=['GET', 'POST'])
def logowanie():
    d = _db()
    h = _hash(d)
    blad = ''
    if request.method == 'POST':
        lg = request.form.get('login', '').strip().lower()
        p = request.form.get('haslo', '').encode()
        if lg != LOGIN:
            blad = 'Zły login albo hasło.'
        elif not h:
            d.execute('INSERT OR REPLACE INTO ustawienie(klucz,wartosc) VALUES(?,?)',
                      (KLUCZ, bcrypt.hashpw(p, bcrypt.gensalt()).decode()))
            log(d, 'Ustawiono hasło do listy zadań'); d.commit()
            session['zadania_ok'] = True
            return redirect('/zadania')
        elif bcrypt.checkpw(p, h.encode()):
            session['zadania_ok'] = True
            return redirect('/zadania')
        else:
            blad = 'Zły login albo hasło.'
    tytul = 'Ustaw hasło' if not h else 'Lista zadań'
    podp = ('Lista nie ma jeszcze hasła. To, które teraz wpiszesz, zostanie zapisane.'
            if not h else 'Dostęp tylko dla Adama.')
    b = f'<p style="color:#A33A2C;margin-bottom:12px">{blad}</p>' if blad else ''
    return f"""<!doctype html><html lang="pl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>{tytul} · Arcada</title>
<style>{CSS}</style></head>
<body style="display:flex;align-items:center;justify-content:center;min-height:100vh">
<form method="post" class="karta" style="width:100%;max-width:380px;padding:30px">
{sygnet(ZIE,34)}<h1 style="margin-top:18px;font-size:22px">{tytul}</h1>
<p class="lead" style="margin-bottom:20px">{podp}</p>{b}
<label><span>Login</span><input name="login" autofocus required autocomplete="username"></label>
<label><span>Hasło</span><input type="password" name="haslo" required minlength="8"
 autocomplete="current-password"></label>
<button class="btn" style="width:100%;justify-content:center">Dalej</button></form></body></html>"""


@bp.route('/zadania/wyloguj')
def wyloguj():
    session.pop('zadania_ok', None)
    return redirect('/zadania/logowanie')


GRUPY = ['Pieniądze i etapy', 'Decyzje Adama', 'Czeka na Arcadę', 'Moja robota',
         'Po projekcie', 'Zrobione']


def _kwota(t):
    """'1 500', '1500,50', '1 500 zl' -> float albo None. Liczby trzyma baza, nie kod."""
    if not t: return None
    c = ''.join(ch for ch in str(t).replace(',', '.') if ch.isdigit() or ch == '.')
    try:
        return float(c) if c else None
    except ValueError:
        return None


def _suma(w):
    s = [k for k in (_kwota(z['kwota']) for z in w) if k is not None]
    if not s: return ''
    r = sum(s)
    calosc = f'{r:,.0f}'.replace(',', ' ')
    return f'{calosc} zł'


def _wiersz(z, dzis):
    spoz = (z['termin'] and z['termin'] < dzis and z['status'] != 'zrobione')
    zrobione = z['status'] == 'zrobione'
    kolor = BARWY.get(z['status'], MUT)
    znacznik = '✓' if zrobione else ''
    tytul = escape(z['tytul'])
    if zrobione:
        tytul = f'<span style="text-decoration:line-through;color:{MUT}">{tytul}</span>'
    opis = f'<p class="lead" style="margin-top:3px;font-size:13.5px">{escape(z["opis"])}</p>' if z['opis'] else ''
    term_styl = 'border-color:#C9544A;color:#A33A2C' if spoz else ''
    opcje = ''.join(f'<option value="{w}"{" selected" if z["status"]==w else ""}>{e}</option>'
                    for w, e in STATUSY)
    return f"""<form method="post" action="/zadania/{z['id']}/zapisz" class="zad{' zrob' if zrobione else ''}">
<button class="ptak" formaction="/zadania/{z['id']}/przelacz" title="Odhacz"
 style="border-color:{kolor};color:{kolor}">{znacznik}</button>
<div class="tr">{tytul}{opis}</div>
<input name="kto" value="{escape(z['kto'])}" class="kto" aria-label="Kto">
<input name="kwota" value="{escape(z['kwota'] or '')}" class="kw" placeholder="zł"
 inputmode="decimal" aria-label="Kwota">
<input type="date" name="termin" value="{escape(z['termin'])}" class="term"
 style="{term_styl}" aria-label="Termin">
<select name="status" class="st" aria-label="Status">{opcje}</select>
<button class="btn maly">Zapisz</button>
<button class="btn maly zly" formaction="/zadania/{z['id']}/usun"
 onclick="return confirm('Usunąć to zadanie?')">Usuń</button>
</form>"""


@bp.route('/zadania')
def lista():
    p = _strzez()
    if p: return p
    d = _db()
    dzis = datetime.date.today().isoformat()
    wszystkie = d.execute("SELECT * FROM zadanie"
                          " ORDER BY (status='zrobione'), kolejnosc, id").fetchall()
    otw = [z for z in wszystkie if z['status'] != 'zrobione']
    spoznione = [z for z in otw if z['termin'] and z['termin'] < dzis]
    blisko = [z for z in otw if z['termin'] and dzis <= z['termin'] <= (
        datetime.date.today() + datetime.timedelta(days=7)).isoformat()]

    sekcje = ''
    grupy = GRUPY + sorted({z['grupa'] for z in wszystkie} - set(GRUPY))
    for g in grupy:
        w = [z for z in wszystkie if z['grupa'] == g]
        if not w: continue
        ile_otw = len([z for z in w if z['status'] != 'zrobione'])
        licz = f'{ile_otw} z {len(w)} otwartych' if ile_otw else 'wszystko zrobione'
        suma = _suma(w)
        sum_html = (f'<span class="plakietka" style="margin-left:auto">razem {suma}</span>'
                    if suma else '')
        sekcje += (f'<section class="karta"><div class="rzad" style="margin-bottom:10px">'
                   f'<h2>{escape(g)}</h2><span class="plakietka">{licz}</span>{sum_html}</div>'
                   + ''.join(_wiersz(z, dzis) for z in w) + '</section>')

    naglowek = ''
    if spoznione:
        lista_sp = ''.join(f'<li>{escape(z["tytul"])} <span class="mini">termin {z["termin"]}</span></li>'
                           for z in spoznione)
        naglowek += (f'<div class="baner uwaga"><div><b>Po terminie: {len(spoznione)}</b>'
                     f'<ul style="margin:6px 0 0 18px">{lista_sp}</ul></div></div>')
    elif blisko:
        naglowek += (f'<div class="baner ok">W tym tygodniu do zrobienia: {len(blisko)}</div>')

    tresc = f"""<div class="rzad" style="margin-bottom:18px">
<div><h1>Lista zadań</h1>
<p class="lead">Arcada Concept · {len(otw)} otwartych, {len(wszystkie)-len(otw)} zrobionych ·
stan na {datetime.date.today().strftime('%d.%m.%Y')}</p></div>
<a href="/zadania/wyloguj" class="btn maly" style="margin-left:auto">Wyloguj</a></div>
{naglowek}{sekcje}
<section class="karta"><h2>Nowe zadanie</h2>
<form method="post" action="/zadania/nowe" class="zad" style="margin-top:12px">
<span class="ptak" style="border-color:{MUT};color:{MUT}">+</span>
<div class="tr"><input name="tytul" placeholder="Co trzeba zrobić" required
 style="width:100%"></div>
<input name="kto" value="ja" class="kto" aria-label="Kto">
<input name="kwota" class="kw" placeholder="zł" inputmode="decimal" aria-label="Kwota">
<input type="date" name="termin" class="term" aria-label="Termin">
<select name="grupa" class="st" aria-label="Grupa">
{''.join(f'<option>{g}</option>' for g in GRUPY[:-1])}</select>
<button class="btn maly">Dodaj</button></form></section>"""

    return f"""<!doctype html><html lang="pl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Lista zadań · Arcada</title>
<style>{CSS}
.zad{{display:grid;grid-template-columns:30px minmax(0,1fr) 84px 86px 142px 122px auto auto;
 gap:10px;align-items:center;padding:11px 0;border-top:1px solid #E4EAE6}}
.zad:first-of-type{{border-top:0}}
.zad.zrob{{opacity:.62}}
.zad .tr{{min-width:0;font-size:15px;line-height:1.35}}
.zad input,.zad select{{font:inherit;font-size:13.5px;padding:6px 8px;border:1px solid #DDE5E0;
 border-radius:5px;background:#fff;color:inherit;width:100%}}
.zad .ptak{{width:26px;height:26px;border-radius:50%;border:1.5px solid;background:#fff;
 cursor:pointer;font-size:14px;line-height:1;display:flex;align-items:center;justify-content:center;padding:0}}
.btn.maly{{padding:6px 11px;font-size:13px}}
.btn.maly.zly{{background:#fff;color:#A33A2C;border:1px solid #E2C6C2}}
.mini{{color:{MUT};font-size:12.5px}}
@media(max-width:900px){{.zad{{grid-template-columns:30px minmax(0,1fr);row-gap:7px}}
 .zad .kto,.zad .kw,.zad .term,.zad .st,.zad .btn{{grid-column:2}}}}
</style></head><body>
<header class="g"><div class="w">{sygnet()}
<strong style="font-size:15px;letter-spacing:.02em">Arcada · zadania</strong></div></header>
<main><div class="w">{tresc}</div></main>
<div class="stopka"><div class="w">Lista prywatna. Nie ma do niej linku z panelu.</div></div>
</body></html>"""


@bp.route('/zadania/nowe', methods=['POST'])
def nowe():
    p = _strzez()
    if p: return p
    d = _db()
    t = request.form.get('tytul', '').strip()
    if t:
        n = d.execute('SELECT COALESCE(MAX(kolejnosc),0)+1 FROM zadanie').fetchone()[0]
        d.execute('INSERT INTO zadanie(grupa,tytul,kto,kwota,termin,status,kolejnosc)'
                  ' VALUES(?,?,?,?,?,?,?)',
                  (request.form.get('grupa', 'Moja robota'), t,
                   request.form.get('kto', ''), request.form.get('kwota', '').strip(),
                   request.form.get('termin', ''), 'do zrobienia', n))
        d.commit()
    return redirect('/zadania')


@bp.route('/zadania/<int:zid>/zapisz', methods=['POST'])
def zapisz(zid):
    p = _strzez()
    if p: return p
    d = _db()
    st = request.form.get('status', 'do zrobienia')
    if st not in dict(STATUSY): st = 'do zrobienia'
    d.execute('UPDATE zadanie SET kto=?, kwota=?, termin=?, status=? WHERE id=?',
              (request.form.get('kto', ''), request.form.get('kwota', '').strip(),
               request.form.get('termin', ''), st, zid))
    d.commit()
    return redirect('/zadania')


@bp.route('/zadania/<int:zid>/przelacz', methods=['POST'])
def przelacz(zid):
    p = _strzez()
    if p: return p
    d = _db()
    r = d.execute('SELECT status, grupa FROM zadanie WHERE id=?', (zid,)).fetchone()
    if r:
        nowy = 'do zrobienia' if r['status'] == 'zrobione' else 'zrobione'
        d.execute('UPDATE zadanie SET status=? WHERE id=?', (nowy, zid))
        d.commit()
    return redirect('/zadania')


@bp.route('/zadania/<int:zid>/usun', methods=['POST'])
def usun(zid):
    p = _strzez()
    if p: return p
    d = _db()
    d.execute('DELETE FROM zadanie WHERE id=?', (zid,))
    d.commit()
    return redirect('/zadania')
