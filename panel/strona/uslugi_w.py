# -*- coding: utf-8 -*-
"""Trzy propozycje podstrony Uslugi. Te same osiem pozycji z dane.USL,
rozne podanie. Ikony rysowane od zera, linia 1.5, ten sam zestaw w kazdym wariancie."""
from b import ZIE, ZIED, KREM, INK, MUT, LIN, SZA, blok
from dane import USL, KROKI

WARIANTY = [('a', 'Kafle'), ('b', 'Ścieżka'), ('c', 'Od czego zaczynasz')]

# ---- ikony: viewBox 24, bez wypelnienia, linia dziedziczy kolor tekstu ----
IKONY = {
 'lupa':    '<path d="M3 10.5 12 3l9 7.5"/><path d="M5.5 12.5V20H11"/>'
            '<circle cx="15.8" cy="15.8" r="3.3"/><path d="m18.2 18.2 2.8 2.8"/>',
 'pomiar':  '<rect x="3.5" y="6.5" width="11" height="13.5" rx="1.2"/>'
            '<path d="M6.5 10h2M6.5 14h2M11 10h1M11 14h1M6.5 18h5"/>'
            '<path d="M19 6.5v13.5M17.4 8.1 19 6.5l1.6 1.6M17.4 18.4 19 20l1.6-1.6"/>',
 'pieczec': '<path d="M7 3h7l4 4v12a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z"/>'
            '<path d="M14 3v4h4"/><circle cx="11.5" cy="13" r="2.6"/>'
            '<path d="M10.2 15.3 9.6 18.5l1.9-1 1.9 1-.6-3.2"/>',
 'moneta':  '<circle cx="12" cy="8.5" r="4"/><path d="M12 6.6v3.8M10.6 7.6h2.8"/>'
            '<path d="M3.5 16.2c2.2-1.3 4.4-1.3 6.6 0l2.4 1.3h4.3a1.6 1.6 0 0 1 0 3.2H9.2l-5.7-2.7z"/>',
 'rysunek': '<rect x="3" y="4.5" width="18" height="15" rx="1.4"/><path d="M3 9h18M8.5 9v10.5"/>'
            '<path d="M12 12.5h5.5M12 12.5l1.3-1.3M12 12.5l1.3 1.3"/><path d="M12 16h3.5"/>',
 'mur':     '<path d="M3 7.5h18M3 12h18M3 16.5h18"/><path d="M3 7.5v9M21 7.5v9"/>'
            '<path d="M9 7.5V12M15 12v4.5M9 16.5V12"/>',
 'teczka':  '<rect x="4.5" y="4" width="15" height="17" rx="2"/>'
            '<path d="M9 4h6v2.6H9z"/>'
            '<path d="m8.6 11.6 1.5 1.5 3.2-3.2M8.6 17l1.5 1.5 3.2-3.2"/>',
 'oko':     '<path d="M2.8 12.2S6.1 7 12 7s9.2 5.2 9.2 5.2S17.9 17.4 12 17.4 2.8 12.2 2.8 12.2z"/>'
            '<circle cx="12" cy="12.2" r="2.3"/>',
 'klucz':   '<circle cx="8" cy="12" r="3.4"/><path d="M11.4 12H21M18 12v3M15 12v2.2"/>',
 'dom':     '<path d="M3.5 11 12 4l8.5 7"/><path d="M6 12.5V20h12v-7.5"/><path d="M10 20v-4.5h4V20"/>',
 'zegar':   '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5.3l3.2 2"/>',
 'strzalka':'<path d="M5 12h13M13.5 7.5 18.5 12l-5 4.5"/>',
}

# przypisanie ikony do pozycji z USL
IK = {
 'Ekspertyza techniczna przed zakupem zabytku': 'lupa',
 'Inwentaryzacja architektoniczna i skanowanie 3D': 'pomiar',
 'Pozwolenie konserwatorskie i uzgodnienia': 'pieczec',
 'Wnioski o dofinansowanie remontu zabytku': 'moneta',
 'Projekt budowlany i wykonawczy zabytku': 'rysunek',
 'Roboty budowlane i renowacja zabytku': 'mur',
 'Obsługa inwestorska i prowadzenie budowy': 'teczka',
 'Nadzór autorski i odbiór z konserwatorem': 'oko',
}
IK_GRUP = {'Przed zakupem zabytku': 'lupa', 'Dokumentacja, pozwolenia i dotacje': 'pieczec', 'Remont i nadzór': 'mur'}

# jedno zdanie korzysci pod kazda pozycja - co klient z tego ma
ZYSK = {
 'Ekspertyza techniczna przed zakupem zabytku': 'Wiecie, ile realnie kosztuje ten budynek, zanim podpiszecie akt.',
 'Inwentaryzacja architektoniczna i skanowanie 3D': 'Każdy wymiar zmierzony, żaden zgadnięty. Podkład pod projekt i kosztorys.',
 'Pozwolenie konserwatorskie i uzgodnienia': 'Nie piszecie ani jednego pisma do urzędu.',
 'Wnioski o dofinansowanie remontu zabytku': 'Sprawdzamy wszystkie ścieżki i pilnujemy terminów naborów.',
 'Projekt budowlany i wykonawczy zabytku': 'Projekt na tyle szczegółowy, że konserwator nie wzywa do uzupełnień.',
 'Roboty budowlane i renowacja zabytku': 'Jeden wykonawca od muru po żeliwo, bez zrzucania się na podwykonawców.',
 'Obsługa inwestorska i prowadzenie budowy': 'Jeden telefon zamiast pięciu. Ktoś to spina za Was.',
 'Nadzór autorski i odbiór z konserwatorem': 'Dotacja rozliczona, odbiór podpisany, dokumentacja komplet.',
}


def ikona(k, rozm=24, grubosc=2.1):
    d = IKONY.get(k, IKONY['dom'])
    return (f'<svg viewBox="0 0 24 24" width="{rozm}" height="{rozm}" fill="none" '
            f'stroke="currentColor" stroke-width="{grubosc}" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{d}</svg>')


def pasek(akt, wzor='uslugi-{}.html'):
    l = ''.join(f'<a href="{wzor.format(k)}"{" class=\"akt\"" if k == akt else ""}>{n}</a>'
                for k, n in WARIANTY)
    return f'<div class="wyb">{l}</div>'


def css():
    import proces as _p
    return f"""<style>{_p.css()}
.wyb{{position:fixed;left:50%;transform:translateX(-50%);bottom:18px;z-index:60;
 display:flex;gap:4px;background:{ZIED};padding:5px;border-radius:999px;
 box-shadow:0 8px 28px rgba(0,0,0,.22)}}
.wyb a{{color:rgba(242,245,243,.72);font-size:13.5px;padding:8px 16px;border-radius:999px;
 text-decoration:none;white-space:nowrap}}
.wyb a.akt{{background:{KREM};color:{ZIED};font-weight:500}}
main > section:first-of-type{{padding-top:48px}}
.ik{{display:inline-flex;align-items:center;justify-content:center;flex:none;
 border-radius:50%;transition:background .18s,color .18s,transform .18s}}

/* ---------- A: kafle ---------- */
.kaf-gr{{margin-top:54px}}
.kaf-gr:first-child{{margin-top:0}}
.kaf-nag{{display:flex;align-items:center;gap:12px;padding-bottom:14px;border-bottom:1px solid {LIN}}}
.kaf-nag .ik{{width:38px;height:38px;background:#E2EDE7;color:{ZIED}}}
.kaf-nag h2{{font-size:19px;letter-spacing:.01em}}
.kaf-siat{{display:grid;grid-template-columns:repeat(auto-fit,minmax(286px,1fr));gap:16px;margin-top:20px}}
.kaf{{background:#fff;border:1px solid {LIN};border-radius:14px;padding:24px 24px 22px;
 display:flex;flex-direction:column;transition:transform .18s,border-color .18s,box-shadow .18s}}
.kaf:hover{{transform:translateY(-3px);border-color:{ZIE};box-shadow:0 10px 26px rgba(18,22,21,.07)}}
.kaf .ik{{width:54px;height:54px;background:{ZIE};color:{KREM};margin-bottom:16px;box-shadow:0 6px 16px rgba(31,92,74,.22)}}
.kaf:hover .ik{{background:{ZIED};color:#fff;transform:scale(1.06)}}
.kaf h3{{font-size:17.5px;line-height:1.3}}
.kaf p{{color:{MUT};font-size:14.5px;line-height:1.55;margin-top:8px}}
.kaf .zysk{{margin-top:auto;padding-top:14px;color:{ZIE};font-size:13.5px;line-height:1.45;
 display:flex;gap:8px;align-items:flex-start}}
.kaf .zysk svg{{flex:none;margin-top:2px}}

/* ---------- B: sciezka ---------- */
.sc{{margin-top:6px;position:relative;padding-left:62px}}
.sc::before{{content:'';position:absolute;left:21px;top:10px;bottom:10px;width:2px;background:{LIN}}}
.sc-et{{position:relative;margin-bottom:46px}}
.sc-et .nr{{position:absolute;left:-62px;top:4px;width:44px;height:44px;display:flex;
 align-items:center;justify-content:center;background:{ZIE};border-radius:50%;
 color:{KREM};font-family:'PM';font-size:13px;transition:transform .2s}}
.sc-et:hover .nr{{transform:scale(1.08)}}
.sc-et > h2{{font-size:22px;padding-top:9px}}
.sc-et > p{{color:{MUT};margin-top:5px;max-width:48em}}
.sc-poz{{display:grid;grid-template-columns:48px minmax(0,1fr);gap:18px;align-items:start;
 padding:20px 20px 20px 16px;margin-top:14px;border-radius:12px;
 border:1px solid transparent;transition:background .18s,border-color .18s}}
.sc-poz:hover{{background:#fff;border-color:{LIN}}}
.sc-poz .ik{{width:52px;height:52px;background:{ZIE};color:{KREM};box-shadow:0 6px 16px rgba(31,92,74,.22)}}
.sc-poz:hover .ik{{background:{ZIED};color:#fff}}
.sc-poz h3{{font-size:17px}}
.sc-poz p{{color:{MUT};font-size:14.5px;line-height:1.55;margin-top:6px;max-width:46em}}
.sc-poz .zysk{{color:{ZIE};font-size:13.5px;margin-top:9px;max-height:0;opacity:0;overflow:hidden;
 transition:max-height .22s ease,opacity .22s ease}}
.sc-poz:hover .zysk{{max-height:60px;opacity:1}}

/* ---------- C: od czego zaczynasz ---------- */
.we-siat{{display:grid;grid-template-columns:repeat(auto-fit,minmax(248px,1fr));gap:14px;margin-top:8px}}
.we{{display:block;text-decoration:none;color:inherit;background:{ZIED};border-radius:16px;
 padding:26px 24px 22px;position:relative;overflow:hidden;
 transition:transform .18s,box-shadow .18s}}
.we:hover{{transform:translateY(-4px);box-shadow:0 14px 34px rgba(18,22,21,.2)}}
.we .ik{{width:54px;height:54px;background:{KREM};color:{ZIED};margin-bottom:18px}}
.we:hover .ik{{background:#fff;color:{ZIED};transform:scale(1.06)}}
.we h2{{color:{KREM};font-size:18px;line-height:1.28;letter-spacing:0}}
.we p{{color:rgba(242,245,243,.72);font-size:14px;line-height:1.5;margin-top:8px}}
.we .idz{{display:flex;align-items:center;gap:7px;color:{KREM};font-size:13.5px;margin-top:16px;
 opacity:.8;transition:gap .18s,opacity .18s}}
.we:hover .idz{{gap:12px;opacity:1}}
.us-row{{display:grid;grid-template-columns:44px minmax(0,1fr) auto;gap:18px;align-items:center;
 padding:19px 0;border-top:1px solid {LIN};transition:padding-left .18s}}
.us-row:hover{{padding-left:8px}}
.us-row .ik{{width:46px;height:46px;background:{ZIE};color:{KREM}}}
.us-row:hover .ik{{background:{ZIED};color:#fff}}
.us-row h3{{font-size:16.5px}}
.us-row p{{color:{MUT};font-size:14px;line-height:1.5;margin-top:4px}}
.us-row .zysk{{color:{ZIE};font-size:13px;text-align:right;max-width:19em;line-height:1.4}}
@media(max-width:760px){{.us-row{{grid-template-columns:40px minmax(0,1fr)}}
 .us-row .zysk{{grid-column:2;text-align:left;max-width:none;margin-top:6px}}
 .sc{{padding-left:0}}.sc::before{{display:none}}
 .sc-et .nr{{position:static;margin-bottom:12px;display:inline-flex}}}}
/* wejscie elementow */
.wej{{opacity:0;transform:translateY(10px);transition:opacity .5s ease,transform .5s ease}}
.wej.jest{{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){{.wej{{opacity:1;transform:none;transition:none}}
 .kaf,.we,.us-row,.ik{{transition:none}}}}
</style>"""


SKRYPT = """<script>
(()=>{const el=[...document.querySelectorAll('.wej')];
if(!('IntersectionObserver' in window)){el.forEach(e=>e.classList.add('jest'));return;}
const o=new IntersectionObserver((w)=>{w.forEach(x=>{if(x.isIntersecting){
 x.target.classList.add('jest');o.unobserve(x.target);}})},{rootMargin:'0px 0px -40px 0px'});
el.forEach((e,i)=>{e.style.transitionDelay=(i%4)*60+'ms';o.observe(e);});})();
</script>"""


ETAPY_Z_BAZY = None   # ustawiane przez gen.py; None = awaryjna lista z dane.KROKI


def _kroki():
    """Zajawka procesu. Pelna mapa zyje na proces.html, zeby nie dublowac tresci."""
    import proces as _p
    kafle = _p.mapka(ETAPY_Z_BAZY, ikona)
    if not kafle:
        return ''
    return (f'<section class="szara"><div class="w"><div class="nag"><span class="m">Jak pracujemy</span>'
            f'<h2>Od zgłoszenia do rozliczonej dotacji</h2>'
            f'<p class="lead">Osiem etapów, zawsze w tej samej kolejności. Przy każdym wiecie, '
            f'ile trwa i co w tym czasie robicie Wy.</p></div>{kafle}'
            f'<p style="margin-top:30px"><a class="btn" href="proces.html">'
            f'Zobaczcie, jak pracujemy</a></p></div></section>')


def _cta():
    return (f'<section><div class="w" style="text-align:center">'
            f'<h2 style="max-width:17em;margin:0 auto">Nie wiecie, od czego zacząć?</h2>'
            f'<p class="lead" style="max-width:42em;margin:12px auto 0">Napiszcie, co to za budynek '
            f'i co chcecie zrobić. Odpowiadamy w ciągu dwóch dni roboczych, a pierwsza rozmowa '
            f'nic nie kosztuje.</p>'
            f'<p style="margin-top:26px"><a class="btn" href="kontakt.html">Opiszcie obiekt</a></p>'
            f'</div></section>')


# =================== WARIANT A: kafle ===================
def tresc_a():
    gr = ''
    for g, items in USL:
        kafle = ''
        for t, d in items:
            kafle += (f'<article class="kaf wej"><span class="ik">{ikona(IK[t], 28)}</span>'
                      f'<h3>{t}</h3><p>{d}</p>'
                      f'<p class="zysk">{ikona("strzalka", 17)}<span>{ZYSK[t]}</span></p></article>')
        gr += (f'<div class="kaf-gr"><div class="kaf-nag"><span class="ik">{ikona(IK_GRUP[g], 22)}</span>'
               f'<h2>{g}</h2></div><div class="kaf-siat">{kafle}</div></div>')
    return f'<section><div class="w">{gr}</div></section>'


def wariant_a():
    return (blok('Zakres', 'Remont zabytku - osiem usług w jednym miejscu',
                 'Ekspertyza, inwentaryzacja, pozwolenie konserwatorskie, dotacje, projekt '
                 'i wykonawstwo. Możecie wziąć całość albo jeden element.', cta=False, maly=True),
            css() + tresc_a() + _cta() + _kroki() + pasek('a') + SKRYPT)


# =================== WARIANT B: sciezka ===================
ETAPY = [
 ('Zanim kupicie albo zanim ruszycie',
  'Dwie rzeczy, które decydują o wszystkim dalej: czy ten budynek jest wart tych pieniędzy '
  'i jak dokładnie wygląda naprawdę.'),
 ('Papiery, bez których nie ma budowy',
  'Urząd, pozwolenia i pieniądze. Ten etap trwa najdłużej i tu najłatwiej stracić rok.'),
 ('Roboty i odbiór',
  'Od pierwszego rusztowania do podpisanego protokołu i rozliczonej dotacji.'),
]


def tresc_b():
    sek = ''
    for i, (g, items) in enumerate(USL):
        tyt, opis = ETAPY[i]
        poz = ''
        for t, d in items:
            poz += (f'<div class="sc-poz wej"><span class="ik">{ikona(IK[t], 26)}</span>'
                    f'<div><h3>{t}</h3><p>{d}</p>'
                    f'<p class="zysk">{ZYSK[t]}</p></div></div>')
        sek += (f'<div class="sc-et"><span class="nr">{i+1:02d}</span>'
                f'<h2>{tyt}</h2><p>{opis}</p>{poz}</div>')
    return f'<section><div class="w"><div class="sc">{sek}</div></div></section>'


def wariant_b():
    return (blok('Zakres', 'Remont zabytku krok po kroku: od oględzin do rozliczonej dotacji',
                 'Trzy etapy, osiem usług - od ekspertyzy przed zakupem, przez pozwolenie '
                 'konserwatorskie i dofinansowanie, po odbiór. Wchodzimy na każdym z nich '
                 'albo prowadzimy całość.', cta=False, maly=True),
            css() + tresc_b() + _cta() + _kroki() + pasek('b') + SKRYPT)


# =================== WARIANT C: od czego zaczynasz ===================
WEJSCIA = [
 ('klucz', 'Oglądam obiekt do kupienia',
  'Chcecie wiedzieć, ile naprawdę kosztuje doprowadzenie go do używalności.',
  'Zaczynamy od ekspertyzy', '#przed-zakupem'),
 ('dom', 'Mam zabytek i nie wiem, co dalej',
  'Jest wpis do rejestru, jest budynek i jest pytanie, od czego zacząć.',
  'Zaczynamy od pomiaru', '#przed-zakupem'),
 ('zegar', 'Zbliża się nabór na dotację',
  'Termin jest sztywny, a wniosek wymaga dokumentacji, której jeszcze nie ma.',
  'Zaczynamy od papierów', '#papiery-i-pieniadze'),
 ('mur', 'Mam projekt, szukam wykonawcy',
  'Dokumentacja gotowa, potrzebna ekipa, która umie pracować przy zabytku.',
  'Zaczynamy od budowy', '#budowa'),
]


def _kotwica(g):
    return (g.lower().replace(' ', '-').replace('ą', 'a').replace('ę', 'e')
            .replace('ó', 'o').replace('ł', 'l').replace('ż', 'z').replace('ź', 'z')
            .replace('ć', 'c').replace('ś', 's').replace('ń', 'n'))


def tresc_c():
    we = ''.join(
        f'<a class="we wej" href="{cel}"><span class="ik">{ikona(ik, 27)}</span>'
        f'<h2>{tyt}</h2><p>{op}</p>'
        f'<span class="idz">{akcja} {ikona("strzalka", 16)}</span></a>'
        for ik, tyt, op, akcja, cel in WEJSCIA)
    gr = ''
    for g, items in USL:
        poz = ''.join(
            f'<div class="us-row wej"><span class="ik">{ikona(IK[t], 24)}</span>'
            f'<div><h3>{t}</h3><p>{d}</p></div>'
            f'<p class="zysk">{ZYSK[t]}</p></div>' for t, d in items)
        gr += (f'<div id="{_kotwica(g)}" style="margin-top:50px;scroll-margin-top:90px">'
               f'<div class="kaf-nag"><span class="ik">{ikona(IK_GRUP[g], 22)}</span>'
               f'<h2>{g}</h2></div>{poz}'
               f'<div style="border-top:1px solid {LIN}"></div></div>')
    return (f'<section><div class="w"><div class="we-siat" style="margin-top:0">{we}</div></div></section>'
            + f'<section class="szara"><div class="w"><div class="nag"><h2>Pełny zakres</h2></div>'
            f'{gr}</div></section>')


def wariant_c():
    return (blok('Zakres', 'Remont zabytku - od czego zacząć',
                 'Cztery sytuacje, w których się do nas zgłaszacie, i pierwszy krok dla każdej. '
                 'Niżej pełny zakres: ekspertyza, inwentaryzacja, pozwolenie konserwatorskie, '
                 'dotacje, projekt i wykonawstwo.', cta=False, maly=True),
            css() + tresc_c() + _cta() + _kroki() + pasek('c') + SKRYPT)


RENDER = {'a': wariant_a, 'b': wariant_b, 'c': wariant_c}
SEKCJA = {'a': tresc_a, 'b': tresc_b, 'c': tresc_c}
