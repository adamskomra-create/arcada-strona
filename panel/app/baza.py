# -*- coding: utf-8 -*-
"""Model danych panelu Arcada Concept. SQLite, bez ORM."""
import sqlite3, os, json, datetime

SCIEZKA = os.environ.get('ARCADA_DB', '/home/claude/panel/dane/arcada.db')

SCHEMA = """
PRAGMA journal_mode=WAL;
PRAGMA foreign_keys=ON;

CREATE TABLE IF NOT EXISTS realizacja (
  id          INTEGER PRIMARY KEY,
  slug        TEXT NOT NULL UNIQUE,
  tytul       TEXT NOT NULL,
  podtytul    TEXT NOT NULL DEFAULT '',
  status      TEXT NOT NULL DEFAULT 'w toku',      -- 'odebrana' | 'w toku' | 'w przygotowaniu'
  material    TEXT NOT NULL DEFAULT '',            -- material wiodacy, np. 'cegła i wapno'
  lead        TEXT NOT NULL DEFAULT '',
  -- lokalizacja
  adres       TEXT NOT NULL DEFAULT '',
  dojazd      TEXT NOT NULL DEFAULT '',
  lat         REAL,
  lon         REAL,
  cel_mapy    TEXT NOT NULL DEFAULT '',            -- nazwa do wyszukania w mapach zamiast wspolrzednych
  epoka_mapy  TEXT NOT NULL DEFAULT 'XIX wieku',
  -- dane formalne; puste = pole ukryte na stronie
  inwestor    TEXT NOT NULL DEFAULT '',
  tryb        TEXT NOT NULL DEFAULT '',
  rejestr     TEXT NOT NULL DEFAULT '',
  pozwolenie  TEXT NOT NULL DEFAULT '',
  finansowanie TEXT NOT NULL DEFAULT '',
  wartosc     TEXT NOT NULL DEFAULT '',
  pokaz_wartosc INTEGER NOT NULL DEFAULT 0,        -- wartosc kontraktu bywa poufna
  nadzor      TEXT NOT NULL DEFAULT '',
  kolejnosc   INTEGER NOT NULL DEFAULT 0,
  opublikowana INTEGER NOT NULL DEFAULT 0,
  demo        INTEGER NOT NULL DEFAULT 0,
  utworzono   TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS wpis (
  id          INTEGER PRIMARY KEY,
  realizacja_id INTEGER NOT NULL REFERENCES realizacja(id) ON DELETE CASCADE,
  data        TEXT NOT NULL,                       -- '1766', 'ok. 1906', '30.10.2024', 'Dalej'
  tytul       TEXT NOT NULL,
  opis        TEXT NOT NULL DEFAULT '',
  rece        TEXT NOT NULL DEFAULT '',            -- czyje rece: 'cieśla, nieznany z nazwiska', 'Arcada Concept'
  rodzaj      TEXT NOT NULL DEFAULT 'historia',    -- 'historia' | 'my' | 'pusty' | 'dalej'
  blok        TEXT NOT NULL DEFAULT '',            -- '' | 'lokalizacja' | 'tabela' | 'porownanie' | 'galeria'
  kolejnosc   INTEGER NOT NULL DEFAULT 0,
  demo        INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS zdjecie (
  id          INTEGER PRIMARY KEY,
  realizacja_id INTEGER REFERENCES realizacja(id) ON DELETE CASCADE,
  wpis_id     INTEGER REFERENCES wpis(id) ON DELETE SET NULL,
  plik        TEXT NOT NULL,
  podpis      TEXT NOT NULL DEFAULT '',
  alt         TEXT NOT NULL DEFAULT '',
  rola        TEXT NOT NULL DEFAULT 'detal',       -- 'przed' | 'po' | 'detal' | 'rysunek' | 'dokument' | 'portret'
  kadr        TEXT NOT NULL DEFAULT '50% 50%',
  kolejnosc   INTEGER NOT NULL DEFAULT 0,
  demo        INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS osoba (
  id          INTEGER PRIMARY KEY,
  imie        TEXT NOT NULL,
  rola        TEXT NOT NULL DEFAULT 'Architekt',
  opis        TEXT NOT NULL DEFAULT '',
  wyksztalcenie TEXT NOT NULL DEFAULT '',
  uprawnienia TEXT NOT NULL DEFAULT '',
  portret     TEXT NOT NULL DEFAULT '',
  kolejnosc   INTEGER NOT NULL DEFAULT 0,
  demo        INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS etap (
  id          INTEGER PRIMARY KEY,
  tytul       TEXT NOT NULL,
  podtytul    TEXT NOT NULL DEFAULT '',
  opis        TEXT NOT NULL DEFAULT '',
  ikona       TEXT NOT NULL DEFAULT 'dom',
  faza        TEXT NOT NULL DEFAULT 'przygotowanie',  -- 'przygotowanie' | 'realizacja'
  kto         TEXT NOT NULL DEFAULT '',               -- co na tym etapie robi klient
  czas        TEXT NOT NULL DEFAULT '',               -- orientacyjny czas trwania
  kolejnosc   INTEGER NOT NULL DEFAULT 0,
  widoczny    INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS ustawienie (
  klucz       TEXT PRIMARY KEY,
  wartosc     TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS dziennik (
  id          INTEGER PRIMARY KEY,
  kiedy       TEXT NOT NULL DEFAULT (datetime('now')),
  co          TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_wpis_real ON wpis(realizacja_id, kolejnosc);
CREATE INDEX IF NOT EXISTS idx_zdj_real  ON zdjecie(realizacja_id, kolejnosc);
"""

def polacz():
    os.makedirs(os.path.dirname(SCIEZKA), exist_ok=True)
    db = sqlite3.connect(SCIEZKA)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    return db

def zaloz():
    db = polacz()
    db.executescript(SCHEMA)
    # migracje dokladane po fakcie - bezpieczne przy istniejacej bazie
    kol = {r[1] for r in db.execute('PRAGMA table_info(realizacja)')}
    if 'nadzor' not in kol:
        db.execute("ALTER TABLE realizacja ADD COLUMN nadzor TEXT NOT NULL DEFAULT ''")
    if 'kod' not in kol:
        db.execute("ALTER TABLE realizacja ADD COLUMN kod TEXT NOT NULL DEFAULT ''")
    _dopelnij_osobe(db)
    zasiej_firme(db)
    db.commit()
    zasiej_etapy(db)
    zasiej_osoby(db)
    return db

FIRMA_START = {
    'firma_nazwa':  'Arcada Concept sp. z o.o.',
    'firma_ulica':  'ul. Wrzosowa 3',
    'firma_kod':    '62-571',
    'firma_miasto': 'Żychlin',
    'firma_lat':    '',
    'firma_lon':    '',
}

def zasiej_firme(db):
    """Adres siedziby. Wpisujemy tylko brakujace klucze - tego, co redaktor
    zmienil w panelu, nie ruszamy."""
    ma = {r[0] for r in db.execute('SELECT klucz FROM ustawienie')}
    for k, w in FIRMA_START.items():
        if k not in ma:
            db.execute('INSERT INTO ustawienie(klucz,wartosc) VALUES(?,?)', (k, w))

ETAPY_START = [
 ('Zgłoszenie', 'Opisujecie obiekt', 'Mail albo telefon z kilkoma zdaniami o budynku i o tym, co chcecie zrobić. '
  'Odpowiadamy w ciągu dwóch dni roboczych. Pierwsza rozmowa nic nie kosztuje.',
  'teczka', 'przygotowanie', 'Opis obiektu i zdjęcia telefonem, jeśli są', 'do 2 dni roboczych'),
 ('Wizja lokalna', 'Przyjeżdżamy i oglądamy', 'Oglądamy budynek, sprawdzamy decyzję o wpisie do rejestru i ustalamy, '
  'co jest objęte ochroną. Rozmawiamy o tym, co chcecie osiągnąć i co jest wykonalne.',
  'lupa', 'przygotowanie', 'Udostępnienie obiektu i dokumentów, które macie', ''),
 ('Inwentaryzacja i pomiar', 'Dron i skaner', 'Dron na zewnątrz, skaner laserowy w środku. Z pomiaru powstaje model '
  'całego obiektu - podkład pod projekt i pod kosztorys. Każdy wymiar zmierzony, żaden zgadnięty.',
  'pomiar', 'przygotowanie', 'Nic. Pracujemy na obiekcie', ''),
 ('Wycena i harmonogram', 'Kosztorys z pomiaru', 'Dopiero teraz da się policzyć remont rzetelnie, bo znamy kubaturę, '
  'stan murów i zakres ochrony. Dostajecie kosztorys i harmonogram, a nie widełki przez telefon.',
  'moneta', 'przygotowanie', 'Decyzja, czy wchodzimy w całość, czy w wybrany etap', ''),
 ('Dokumentacja i pozwolenie', 'Projekt i wniosek do konserwatora', 'Projekt budowlany i wykonawczy z rysunkami detali, '
  'wniosek do wojewódzkiego konserwatora, korespondencja z urzędem. Prowadzimy to za Was.',
  'rysunek', 'realizacja', 'Podpisy na pełnomocnictwie i wniosku', 'konserwator ma 30 dni na uzgodnienie'),
 ('Finansowanie', 'Wniosek o dotację', 'Sprawdzamy wszystkie ścieżki: program ministra, dotację wojewódzkiego '
  'konserwatora, programy gminne. Przygotowujemy dokumentację do wniosku i pilnujemy terminu naboru.',
  'pieczec', 'realizacja', 'Decyzja, o które programy wnioskujemy', 'terminy zależą od naboru'),
 ('Roboty budowlane', 'Budowa z nadzorem', 'Mury, elewacje, tynki renowacyjne, stolarka, kamień, żeliwo i mosiądz. '
  'Jedna osoba prowadzi harmonogram, ekipy, odbiory i kontakt z urzędem.',
  'mur', 'realizacja', 'Jeden telefon do kierownika, zamiast pięciu do podwykonawców', ''),
 ('Odbiór i rozliczenie', 'Komplet dokumentów', 'Odbiór końcowy z konserwatorem i komplet dokumentów do rozliczenia '
  'dotacji. Nadzór autorski prowadzimy do samego końca, nie do podpisania projektu.',
  'oko', 'realizacja', 'Odbiór obiektu', ''),
]

def zasiej_etapy(db):
    """Osiem etapow procesu - tylko gdy tabela jest pusta. Potem rzadzi panel."""
    if db.execute('SELECT COUNT(*) FROM etap').fetchone()[0]:
        return 0
    for i, (t, p, o, ik, f, kto, cz) in enumerate(ETAPY_START):
        db.execute('INSERT INTO etap(tytul,podtytul,opis,ikona,faza,kto,czas,kolejnosc) '
                   'VALUES(?,?,?,?,?,?,?,?)', (t, p, o, ik, f, kto, cz, i))
    db.commit()
    return len(ETAPY_START)

# Pola, ktorych brakowalo w pierwszej wersji tabeli osoba. Dokladamy w locie,
# zeby istniejace bazy na serwerze nie wymagaly recznej migracji.
KOLUMNY_OSOBA = [('doswiadczenie', "TEXT NOT NULL DEFAULT ''"),
                 ('telefon',       "TEXT NOT NULL DEFAULT ''"),
                 ('zainteresowania', "TEXT NOT NULL DEFAULT ''"),
                 ('prace',         "TEXT NOT NULL DEFAULT ''"),
                 ('ciekawostka',   "TEXT NOT NULL DEFAULT ''")]

def _dopelnij_osobe(db):
    sa = {r[1] for r in db.execute('PRAGMA table_info(osoba)').fetchall()}
    for n, typ in KOLUMNY_OSOBA:
        if n not in sa:
            db.execute(f'ALTER TABLE osoba ADD COLUMN {n} {typ}')

OSOBY_START = [
 ('Hubert Rybkowski', 'Architekt · współwłaściciel',
  'Politechnika Poznańska, Wydział Architektury - magister inżynier architekt. '
  'Studia podyplomowe z konserwacji zabytków architektury i urbanistyki.',
  'Od 2011 roku wyłącznie przy obiektach zabytkowych: drewniane kościoły, dwory, kamienice. '
  'Prowadził kilkanaście remontów w uzgodnieniu z wojewódzkim konserwatorem zabytków, '
  'od wniosku o pozwolenie po rozliczenie dotacji.',
  'Uprawnienia budowlane do projektowania bez ograniczeń w specjalności architektonicznej, '
  'nr 000/00/WP.',
  '+48 693 429 479',
  'Kolekcjoner sztuki. Zbiera dziewiętnastowieczny rysunek architektoniczny i grafikę '
  'warsztatową - stąd nawyk, żeby przed projektem obejrzeć każdy zachowany detal.',
  'Kaplica cmentarna z kryptą w Kościelcu - projekt i prowadzenie robót.\n'
  'Dwór w Lipowcu Starym - dokumentacja konserwatorska i wniosek o dotację.',
  'Prowadzi archiwum odcisków profili: przed skuciem tynku zdejmuje formę z każdego gzymsu. '
  'Dzięki temu profil da się odtworzyć nawet wtedy, gdy oryginał rozsypie się przy demontażu.',
  'szkic-hubert.webp'),
 ('Maciej Bartkowiak', 'Architekt · współwłaściciel',
  'Politechnika Poznańska, Wydział Architektury - magister inżynier architekt. '
  'Kurs rzemiosła budowlanego przy renowacji stolarki historycznej.',
  'Od 2013 roku przy renowacji elewacji, stolarki i detalu. Prowadzi obsługę inwestorską: '
  'harmonogram, kontakt z wykonawcami, odbiory i korespondencję z urzędem. '
  'Jedna osoba od pierwszej wizyty do podpisanego protokołu.',
  'Uprawnienia budowlane w specjalności architektonicznej, nr 000/00/WP.',
  '+48 609 103 397',
  'Stolarka historyczna i okucia. Po godzinach odtwarza zamki i zawiasy na warsztacie '
  'w Żychlinie, najczęściej z kawałków znalezionych przy rozbiórce.',
  'Kamienica przy Garbarskiej 14 - obsługa inwestorska i nadzór nad sztukaterią.\n'
  'Wieża ciśnień w Rudnie - renowacja żeliwa i stolarki.',
  'Potrafi odtworzyć profil ramy okiennej z odcisku pozostawionego w tynku, kiedy '
  'oryginalne okno nie dotrwało. Konserwator dostaje rysunek z dowodem, a nie z domysłem.',
  'szkic-maciej.webp'),
]

def zasiej_osoby(db):
    """Dwoje architektow z przykladowa trescia.

    Rekord oznaczony demo=1 nalezy do zasiewu, wiec trzyma biezaca tresc -
    dzieki temu pozniejsze dodatki, jak portrety, trafiaja na serwer, gdzie
    wizytowki zostaly juz raz wypelnione. Pierwszy zapis w panelu ustawia
    demo=0 i od tego momentu rekord jest nietykalny.

    Numerow uprawnien nie wymyslamy z glowy: to jedyna informacja na tej
    stronie, ktora klient sprawdza w publicznym rejestrze.
    """
    ile = 0
    pusta = db.execute('SELECT COUNT(*) FROM osoba').fetchone()[0] == 0
    for i, (im, ro, wy, do, up, tel, za, pr, ci, po) in enumerate(OSOBY_START):
        r = db.execute('SELECT id,demo,rola,wyksztalcenie,doswiadczenie,uprawnienia,telefon,'
                       'zainteresowania,prace,ciekawostka,portret FROM osoba WHERE imie=?',
                       (im,)).fetchone()
        if r is None:
            if not pusta:
                continue          # ktos prowadzi wlasny zespol - nie doklejamy sie
            db.execute('INSERT INTO osoba(imie,rola,wyksztalcenie,doswiadczenie,uprawnienia,'
                       'telefon,zainteresowania,prace,ciekawostka,portret,kolejnosc,demo) '
                       'VALUES(?,?,?,?,?,?,?,?,?,?,?,1)',
                       (im, ro, wy, do, up, tel, za, pr, ci, po, i))
            ile += 1
        elif ((r['demo'] or not (r['wyksztalcenie'] or r['doswiadczenie'] or r['uprawnienia']))
              and (r['rola'], r['wyksztalcenie'], r['doswiadczenie'], r['uprawnienia'],
                   r['telefon'], r['zainteresowania'], r['prace'], r['ciekawostka'],
                   r['portret']) != (ro, wy, do, up, tel, za, pr, ci, po)):
            db.execute('UPDATE osoba SET rola=?,wyksztalcenie=?,doswiadczenie=?,uprawnienia=?,'
                       'telefon=?,zainteresowania=?,prace=?,ciekawostka=?,portret=?,demo=1 '
                       'WHERE id=?',
                       (ro, wy, do, up, tel, za, pr, ci, po, r['id']))
            ile += 1
    if ile:
        db.commit()
    return ile

def log(db, co):
    db.execute('INSERT INTO dziennik(co) VALUES(?)', (co,))

def ile_demo(db):
    """Ile rekordow demo siedzi w bazie - panel pokazuje to na banerze."""
    w = {}
    for t in ('realizacja','wpis','zdjecie','osoba'):
        w[t] = db.execute(f'SELECT COUNT(*) FROM {t} WHERE demo=1').fetchone()[0]
    w['razem'] = sum(w.values())
    return w

def usun_demo(db, katalog_zdjec=None):
    """Kasuje wszystkie rekordy demo razem z plikami zdjec. Nie rusza danych wlasnych."""
    pliki = [r[0] for r in db.execute('SELECT plik FROM zdjecie WHERE demo=1').fetchall()]
    # kasacja kaskadowa: realizacja pociaga wpisy i zdjecia
    db.execute('DELETE FROM realizacja WHERE demo=1')
    for t in ('wpis','zdjecie','osoba'):
        db.execute(f'DELETE FROM {t} WHERE demo=1')
    usuniete = 0
    if katalog_zdjec:
        for p in pliki:
            sc = os.path.join(katalog_zdjec, p)
            if os.path.isfile(sc):
                try: os.remove(sc); usuniete += 1
                except OSError: pass
    log(db, f'Usunięto dane demo: {len(pliki)} zdjęć w bazie, {usuniete} plików z dysku')
    db.commit()
    return {'zdjecia_w_bazie': len(pliki), 'pliki_usuniete': usuniete}

if __name__ == '__main__':
    db = zaloz()
    tab = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")]
    print('tabele:', ', '.join(tab))
    print('demo:', ile_demo(db))
