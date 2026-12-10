# -*- coding: utf-8 -*-
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from b import *
from mapa import mapka
STAN_DOT='listopad 2026'
OUT=os.environ.get('ARCADA_OUT','/home/claude/panel/wynik')

def lokalizacja(lon,lat,nazwa,adres,dojazd,cel=None,epoka=None):
    from urllib.parse import quote
    pkt=quote(cel) if cel else f'{lat}%2C{lon}'
    pokaz=f'https://www.google.com/maps/search/?api=1&query={pkt}'
    nawig=f'https://www.google.com/maps/dir/?api=1&destination={pkt}'
    return (f'<div class="g2" style="margin-top:26px;grid-template-columns:250px 1fr 250px;gap:24px;align-items:start">'
            f'<a class="mapk" href="{pokaz}" target="_blank" rel="noopener" aria-label="Otwórz mapę: {nazwa}">'
            f'{mapka(lon,lat,nazwa,210)}<span class="m" style="display:block;margin-top:12px">Pokaż na mapie</span></a>'
            f'<div><span class="m">Gdzie to jest</span>'
            f'<p style="font-size:17px;margin-top:8px">{adres}</p>'
            f'<p class="cicha" style="margin-top:10px">{dojazd}</p>'
            f'<p style="margin-top:14px;display:flex;gap:10px;flex-wrap:wrap">'
            f'<a class="btn" style="min-height:44px;padding:0 18px;font-size:14.5px" href="{nawig}" target="_blank" rel="noopener">Nawiguj</a>'
            f'<a class="inl" href="{pokaz}" target="_blank" rel="noopener">Otwórz w mapach</a></p>'
            f'</div>'
            f'<div class="mapa-stara"><div class="ramka"><span class="m">[MAPA Z EPOKI]</span>'
            f'<p class="cicha" style="margin-top:8px;font-size:13px">Wycinek mapy topograficznej z {epoka or "XIX wieku"}, z zaznaczonym tym samym miejscem. '
            f'Wstawimy, gdy ustalimy arkusz i prawa do publikacji skanu.</p></div></div>'
            f'</div>')

def wpis(data,tyt,opis,kl='',tresc=''):
    dl=' dl' if len(data)>8 else ''
    if kl=='ciek':
        srodek=(f'<div class="ciek-k"><span class="et">Ciekawostka</span>'
                f'<h4>{tyt}</h4><p>{opis}</p>{tresc}</div>')
    else:
        srodek=f'<h3>{tyt}</h3><p>{opis}</p>{tresc}'
    return (f'<div class="wpis {kl}"><span class="data{dl}">{data}</span><span class="kr"></span>'
            f'{srodek}</div>')

def fig(f,cap,alt,ratio='3 / 4',pos='50% 50%'):
    return (f'<figure><div style="aspect-ratio:{ratio};overflow:hidden;background:{SZA}">'
            f'<img src="img/{f}" alt="{alt}" loading="lazy" style="object-position:{pos}"></div>'
            f'<figcaption>{cap}</figcaption></figure>')

# ---------------- START ----------------
def _slajdy():
    """Plansze slidera na stronie glownej - z bazy, wiec nie trzeba ich osobno pilnowac."""
    s=[]
    # 1. Architekci
    ZESP,ZINFO,_=_zespol_zrodlo()
    ludzie=[(n,rola) for n,rola,_w,_d,_u,_t in ZESP if (ZINFO.get(n) or {}).get('portret')]
    if len(ludzie)>=2:
        fig=''.join(
            f'<figure><img src="img/{(ZINFO.get(n) or {}).get("portret")}" alt="Szkic portretu - {n}" '
            f'loading="lazy"><figcaption><b>{n}</b>{rola}</figcaption></figure>'
            for n,rola in ludzie[:2])
        s.append({'oko':'Architekci','tytul':'Projekt prowadzi osoba, z którą rozmawiacie',
                  'lead':'Dwóch architektów, obaj współwłaściciele. Nie przekazujemy sprawy dalej '
                         'ani nie podstawiamy kogoś innego na budowie.',
                  'obraz':f'<div class="sld-ludzie">{fig}</div>',
                  'cta':('zespol.html','Poznajcie architektów')})
    # 2. Najnowsza realizacja ze zdjeciem
    for o in (OBIEKTY_Z_BAZY or []):
        if o.get('demo'): continue
        f=_oklad(o)
        if not f: continue
        s.append({'oko':'Realizacja','tytul':o['tytul'],
                  'lead':(o.get('lead') or o.get('podtytul') or ''),
                  'obraz':f'<div class="sld-foto"><img src="img/{f}" alt="{o["tytul"]}" loading="lazy"></div>',
                  'cta':(_plik_obiektu(o),'Zobaczcie tę realizację')})
        break
    # 3. Proces
    import proces as _p
    from uslugi_w import ikona as _ik
    kafle=_p.mapka(ETAPY_Z_BAZY,_ik)
    if kafle:
        s.append({'oko':'Jak pracujemy','tytul':'Od zgłoszenia do rozliczonej dotacji',
                  'lead':'Osiem etapów, zawsze w tej samej kolejności. Przy każdym wiecie, '
                         'ile trwa i co w tym czasie robicie Wy.',
                  'obraz':f'<div class="sld-proces">{kafle}</div>',
                  'cta':('proces.html','Zobaczcie, jak pracujemy')})
    return s

def _slider():
    try:
        import slider
        return slider.sekcja(_slajdy())
    except Exception as e:
        print('slider pominiety:',e)
        return ''

def _sekcja_uslug(w='a'):
    """Sekcja uslug w wybranym wariancie - ta sama tresc co na podstronie Uslugi."""
    from uslugi_w import SEKCJA, css as _css
    return (_css()
            + '<style>.usl-blok>section:first-of-type{padding-top:0}'
              '.usl-nag{padding-bottom:8px}</style>'
            + '<section class="usl-nag"><div class="w"><div class="nag"><span class="m">Zakres</span>'
              '<h2>Osiem usług przy remoncie zabytku</h2>'
              '<p class="lead">Od ekspertyzy przed zakupem po rozliczenie dotacji. '
              'Możecie wziąć całość albo jeden element.</p></div></div></section>'
            + '<div class="usl-blok">' + SEKCJA.get(w, SEKCJA['a'])() + '</div>')


def _sekcja_pytan():
    return ('<section><div class="w"><div class="nag"><span class="m">Pytania</span>'
            '<h2>O co pytacie najczęściej</h2></div>'
            '<div style="margin-top:30px;max-width:62em">'
            + ''.join(f'<details><summary>{q}</summary><p>{o}</p></details>' for q, o in USL_FAQ)
            + '</div></div></section>')


def _pasek_wariantow(w='a'):
    """Plywajacy przelacznik wariantow sekcji uslug. Narzedzie robocze - po wyborze znika."""
    from uslugi_w import pasek, SKRYPT
    return pasek(w, wzor='index-{}.html').replace('index-a.html', 'index.html') + SKRYPT


def p_start(w='a'):
    kar=''.join(f'<a class="kar" href="{h if h.startswith("uslugi") else "kontakt.html"}"><span class="nr">{i+1:02d}</span><h3>{t}</h3><p>{d}</p><p>{s}</p><span class="wiec">{c}</span></a>'
                for i,(t,d,s,h,c) in enumerate(PERS))
    return (blok('Remonty obiektów zabytkowych · cała Polska','Remontujemy tylko zabytki. Nic innego.',
                 'Kościoły, kaplice, dwory, pałace i kamienice pod ochroną konserwatora. Pomiar, dokumentacja, pozwolenia i roboty w jednej firmie.'),
_slider() + f'''<section><div class="w">
<div class="nag"><span class="m">Z czym do nas przychodzą</span><h2>Trzy sytuacje, od których zaczynamy</h2>
<p class="lead">Każda prowadzi do innego pierwszego kroku.</p></div>
<div class="g3">{kar}</div></div></section>

<section class="szara"><div class="w">
<div class="nag"><span class="m">Realizacja</span><h2>Kaplica cmentarna z kryptą w Kościelcu</h2>
<p class="lead">Prace pod nadzorem Wielkopolskiego Wojewódzkiego Konserwatora Zabytków, odebrane w terminie umownym.</p></div>
<div class="g2">
<div><div class="ba" id="ba">
<img src="img/kaplica-koscielec-krypta-przed-kadr-938.webp" alt="Kaplica od strony krypty przed remontem" loading="lazy">
<img class="po" src="img/kaplica-koscielec-krypta-po-kadr-938.webp" alt="Ten sam widok po remoncie" loading="lazy">
<span class="et" style="left:10px">PRZED</span><span class="et" style="right:10px">PO</span><span class="ln"></span>
<span class="gl" aria-hidden="true">&#8596;</span>
<input type="range" min="0" max="100" value="50" aria-label="Porównanie przed i po, przesuń suwak"></div>
<p class="cicha" style="margin-top:12px">Przesuń suwak, żeby porównać</p></div>
<div><dl style="display:grid;gap:18px">
<div><dt class="m">Inwestor</dt><dd style="font-size:17px;margin-top:5px">Gmina Kościelec</dd></div>
<div><dt class="m">Tryb</dt><dd style="font-size:17px;margin-top:5px">Przetarg publiczny, 2024/BZP 00090607</dd></div>
<div><dt class="m">Wartość kontraktu</dt><dd style="font-size:17px;margin-top:5px">1 017 210 zł</dd></div></dl>
<p style="margin-top:26px"><a class="inl" href="realizacje.html">Zobaczcie całe portfolio</a></p></div></div>
</div></section>

<section><div class="w">
<div class="nag"><span class="m">Pomiar</span><h2>Każdy wymiar jest zmierzony, żaden nie jest zgadnięty</h2>
<p class="lead">Elewacje, dach i teren mierzymy dronem DJI Matrice 4E. Wnętrza, krypty i sklepienia skanerem FARO Focus 70. Z obu źródeł powstaje jeden model obiektu, na którym opieramy projekt i kosztorys.</p></div>
</div></section>

''' + _sekcja_uslug(w) + _proces_zajawka() + _sekcja_pytan() + f'''

<section><div class="w">
<div class="nag"><span class="m">Poradnik</span><h2>Zanim ruszy remont</h2></div>
<div class="g3" style="margin-top:30px">
<div class="boks"><h3 style="font-size:19px;line-height:1.3"><a class="inl" href="poradnik-ile-kosztuje-remont-zabytku.html">Ile kosztuje remont zabytku</a></h3>
<p class="cicha" style="margin-top:9px">Dlaczego nie ma ceny za metr i które pozycje giną w tanich ofertach.</p></div>
<div class="boks"><h3 style="font-size:19px;line-height:1.3"><a class="inl" href="poradnik-co-wolno-zmienic-w-zabytku.html">Co wolno zmienić w zabytku</a></h3>
<p class="cicha" style="margin-top:9px">Rejestr, gminna ewidencja i strefa ochrony - trzy różne procedury.</p></div>
<div class="boks"><h3 style="font-size:19px;line-height:1.3"><a class="inl" href="poradnik-kupno-domu-w-rejestrze-zabytkow.html">Kupujecie obiekt z rejestru?</a></h3>
<p class="cicha" style="margin-top:9px">Co sprawdzić przed podpisaniem i które obowiązki przechodzą na nowego właściciela.</p></div>
</div>
<p style="margin-top:28px"><a class="inl" href="poradnik.html">Wszystkie teksty w Poradniku</a></p>
</div></section>

<section class="szara"><div class="w" style="text-align:center">
<h2 style="max-width:18em;margin:0 auto">Macie obiekt pod ochroną konserwatora?</h2>
<p class="lead" style="margin:14px auto 0">Napiszcie, co to za budynek i co chcecie zrobić. Odpowiadamy w ciągu dwóch dni roboczych.</p>
<p style="margin-top:28px"><a class="btn" href="kontakt.html">Opiszcie obiekt</a></p>
</div></section>''' + _pasek_wariantow(w))

# ---------------- PORTFOLIO ----------------
OBIEKTY_Z_BAZY=None   # ustawiane przez budowa.py; None = stara, wpisana na sztywno zawartosc
ETAPY_Z_BAZY=None     # ustawiane przez budowa.py; None = awaryjna lista z dane.KROKI
OSOBY_Z_BAZY=None     # ustawiane przez budowa.py; None = stala lista z dane.ZESPOL

def p_realizacje():
    if OBIEKTY_Z_BAZY is not None:
        return p_realizacje_z_bazy(OBIEKTY_Z_BAZY)
    return _p_realizacje_wbudowane()

def _p_realizacje_wbudowane():
    det=''.join(fig(f,c,a,'4 / 5',p) for f,c,a,p in [
      ('kolatka-mosiadz-1280.webp','Kołatka · rekonstrukcja mosiądzu','Mosiężna kołatka po rekonstrukcji','50% 42%'),
      ('luk-portalu-cegla-1280.webp','Łuk portalu · uzupełnienia muru','Ceglany łuk portalu po uzupełnieniach','55% 50%'),
      ('drzwi-krypty-1280.webp','Drzwi krypty · renowacja z okuciami','Drewniane drzwi krypty po renowacji','50% 50%')]) 
    porown = f'''<div class="g2" style="margin-top:26px">
<div><div class="ba" id="ba">
<img src="img/kaplica-koscielec-krypta-przed-kadr-938.webp" alt="Kaplica od strony krypty przed remontem" loading="lazy">
<img class="po" src="img/kaplica-koscielec-krypta-po-kadr-938.webp" alt="Ten sam widok po remoncie" loading="lazy">
<span class="et" style="left:10px">PRZED</span><span class="et" style="right:10px">PO</span><span class="ln"></span>
<span class="gl" aria-hidden="true">&#8596;</span>
<input type="range" min="0" max="100" value="50" aria-label="Porównanie przed i po, przesuń suwak"></div>
<p class="cicha" style="margin-top:12px">Przesuń suwak, żeby porównać</p></div>
<div class="boks"><div style="aspect-ratio:3/4"><img src="img/elewacja-a04-rysunek-1280.webp" alt="Rysunek elewacji, arkusz A-04" loading="lazy" style="object-fit:contain"></div>
<p class="m" style="margin-top:12px">Elewacja · arkusz A-04</p></div></div>
<div class="g3" style="margin-top:20px">{det}</div>'''
    tabela = f'''<table style="margin-top:26px"><caption class="sr">Dane realizacji w Kościelcu</caption><tbody>
<tr><td>Inwestor</td><td class="c">Gmina Kościelec</td></tr>
<tr><td>Tryb</td><td class="c">Przetarg publiczny, 2024/BZP 00090607</td></tr>
<tr><td>Wartość kontraktu</td><td class="c">1 017 210 zł</td></tr>
<tr><td>Nadzór</td><td class="c">Wielkopolski Wojewódzki Konserwator Zabytków</td></tr></tbody></table>
<div class="boks" style="margin-top:22px;max-width:320px"><div><img src="img/poswiadczenie-gmina-koscielec-600.webp" alt="Poświadczenie realizacji wystawione przez Gminę Kościelec" loading="lazy" style="object-fit:contain;max-height:380px"></div>
<p class="m" style="margin-top:12px">Poświadczenie odbioru</p></div>'''
    os1 = (wpis('XIX w.','Obiekt powstaje','Kaplica cmentarna w Kościelcu figuruje w Gminnej Ewidencji Zabytków jako obiekt z XIX wieku. Dokładną datę i materiał uzupełnimy z karty ewidencyjnej.','')
         + wpis('[rok]','Wpis do rejestru zabytków','Numer i data decyzji. Od tego momentu każda zmiana wymaga zgody konserwatora.','pusty')
         + wpis('2024','Przetarg i umowa','Postępowanie 2024/BZP 00090607. Inwestorem jest Gmina Kościelec, nadzór sprawuje Wielkopolski Wojewódzki Konserwator Zabytków.','my',
                 lokalizacja(18.57,52.17444,'Kościelec, powiat kolski',
                   'Cmentarz parafialny, ul. Długa<br>Kościelec, gm. Kościelec<br>pow. kolski, woj. wielkopolskie',
                   'Około 6 km na południowy zachód od Koła, 116 km na wschód od Poznania. Kaplica stoi na cmentarzu parafialnym - można podejść i obejrzeć z zewnątrz o każdej porze.'))
         + wpis('2024','Prace','Osuszenie i odsolenie muru, uzupełnienia cegłą dobraną pod wymiar i wypał, tynki wapienne, renowacja stolarki i okuć, uporządkowanie otoczenia.','my',porown)
         + wpis('12.06','Odbiór','Odebrane w terminie umownym, z poświadczeniem wystawionym przez inwestora.','my',tabela)
         + wpis('Dalej','Obiekt ma przetrwać kolejne sto lat','Dokumentacja powykonawcza, zalecenia do przeglądów, kontakt na wypadek, gdyby coś zaczęło się dziać.',''))
    tab2 = '''<table style="margin-top:26px"><caption class="sr">Dane realizacji w Dębnie</caption><tbody>
<tr><td>Inwestor</td><td class="c">Parafia św. Michała Archanioła w Dębnie Królewskim</td></tr>
<tr><td>Rejestr zabytków</td><td class="c">nr 107/692/A</td></tr>
<tr><td>Pozwolenie konserwatorskie</td><td class="c">WWKZ Delegatura w Koninie, nr 171/2024/A</td></tr>
<tr><td>Finansowanie</td><td class="c">Rządowy Program Odbudowy Zabytków</td></tr></tbody></table>'''
    os2 = (wpis('1766','Kościół powstaje','Drewniany kościół parafialny pod wezwaniem świętego Michała Archanioła. Konstrukcja zrębowa, szalowana deskami, dach kryty gontem.','')
         + wpis('ok. 1906','Rozbudowa','Kościół zostaje powiększony. To z tego etapu pochodzi znaczna część dzisiejszej bryły.','')
         + wpis('[rok]','Wpis do rejestru zabytków','Numer decyzji to 107/692/A. Datę wpisu uzupełnimy z karty ewidencyjnej.','pusty')
         + wpis('08.2024','Umowa z parafią','Inwestorem jest parafia, prace finansowane z Rządowego Programu Odbudowy Zabytków. Umowa podpisana 2 sierpnia 2024.','my',
                 lokalizacja(18.675278,52.303889,'Dębno, gmina Babiak',
                   'Kościół św. Michała Archanioła<br>Dębno Poproboszczowskie, gm. Babiak<br>pow. kolski, woj. wielkopolskie',
                   'Około 5 km na południe od Babiaka, 12 km na północ od Koła i 120 km na wschód od Poznania. Parafia nosi nazwę „w Dębnie Królewskim”, ale sam kościół stoi w sąsiednim Dębnie Poproboszczowskim, tuż przy zachodniej granicy wsi.',
                   cel='Kościół św. Michała Archanioła, Dębno Poproboszczowskie, gmina Babiak',
                   epoka='przełomu XIX i XX wieku'))
         + wpis('2024','Prace przy drewnie','Dezynfekcja, usunięcie starych powłok, wymiana uszkodzonych elementów szalowania i impregnacja. Nowe pokrycie dachu gontem.','my',tab2)
         + wpis('30.10.2024','Odbiór pierwszego etapu','Pierwszy etap odebrany w terminie.','my')
         + wpis('04.2025','Sygnaturka i zakończenie','Nowe miedziane pokrycie sygnaturki. Umowny termin zakończenia całości to 1 kwietnia 2025 - potwierdzimy odbiór końcowy.','my')
         + wpis('Dalej','Drewno wymaga nadzoru','Gont i szalowanie trzeba oglądać regularnie. Zostaje zestaw zaleceń i kontakt.',''))

    return (blok('Portfolio','Każdy obiekt opisujemy jego własną osią czasu',
                 'Remont to jeden datowany punkt w życiu budynku. Pokazujemy, co było przed nim i co zostaje po nim - z inwestorem, trybem i wartością kontraktu, bez zaokrągleń.',
                 cta=False,maly=True),
f'''<section><div class="w">
<div class="nag"><span class="m">01 · Odebrana</span><h2>Kaplica cmentarna z kryptą w Kościelcu</h2>
<p class="lead">Remont kaplicy wraz z kryptą, prowadzony w całości przez nas.</p></div>
<div class="os">{os1}</div>
<p class="cicha" style="margin-top:10px">Pola w nawiasach uzupełnimy po otrzymaniu karty ewidencyjnej obiektu.</p>
</div></section>

<section class="szara"><div class="w">
<div class="nag"><span class="m">02 · W toku</span><h2>Drewniany kościół św. Michała Archanioła w Dębnie</h2>
<p class="lead">Szalowanie ścian, gontowe pokrycie dachu i miedziana sygnaturka. Obiekt z 1766 roku.</p></div>
<div class="os">''' + os2 + '''</div>
<p class="cicha" style="margin-top:10px">Zdjęcia z tej realizacji uzupełnimy po przekazaniu materiałów.</p>
</div></section>

<section><div class="w">
<div class="nag"><span class="m">W przygotowaniu</span><h2>Kolejne obiekty</h2>
<p class="lead">Każdy dostanie taką samą oś: powstanie, wpis do rejestru, nasze wejście, odbiór i to, co zostaje po nas.</p></div>
<div class="os">'''
+ wpis('[rok]','Miejsce na kolejną realizację','Nazwa obiektu, zakres prac, inwestor, tryb, zdjęcia przed i po.','pusty')
+ '''</div>
<p style="margin-top:34px"><a class="btn" href="kontakt.html">Opiszcie swój obiekt</a></p>
</div></section>''')

# ---------------- USLUGI ----------------
def _proces_zajawka():
    """Skrot procesu na innych podstronach - pelna mapa zyje na proces.html,
    zeby ta sama tresc nie powtarzala sie pod trzema adresami."""
    import proces as _p
    from uslugi_w import ikona as _ik
    kafle=_p.mapka(ETAPY_Z_BAZY,_ik)
    if not kafle: return ''
    return (f'<section class="szara"><div class="w"><div class="nag"><span class="m">Jak pracujemy</span>'
            f'<h2>Od zgłoszenia do rozliczonej dotacji</h2>'
            f'<p class="lead">Osiem etapów, zawsze w tej samej kolejności. Przy każdym wiecie, '
            f'ile trwa i co w tym czasie robicie Wy.</p></div>{kafle}'
            f'<p style="margin-top:30px"><a class="btn" href="proces.html">'
            f'Zobaczcie, jak pracujemy</a></p></div></section>')

def p_proces():
    """Osobna podstrona z pelna, interaktywna mapa procesu."""
    import proces_dyn as _pd
    from uslugi_w import ikona as _ik
    return (blok('Jak pracujemy','Remont zabytku krok po kroku',
                 'Osiem etapów od pierwszego maila do rozliczonej dotacji. Przy każdym piszemy, '
                 'co robimy my, co robicie Wy i ile to trwa.',cta=False,maly=True),
f'''<section><div class="w">
<div class="nag" style="margin-bottom:10px"><h2>Cała droga na jednym ekranie</h2>
<p class="lead">Kliknijcie dowolny etap, żeby zobaczyć, co się na nim dzieje. '''
f'''Kolejność nie jest dowolna: wyceny nie da się zrobić rzetelnie przed pomiarem, a wniosku '''
f'''o dotację nie da się złożyć przed dokumentacją.</p></div>'''
f'{_pd.mapa(ETAPY_Z_BAZY, _ik)}'
'''</div></section>

<section class="szara"><div class="w">
<div class="nag"><h2>Możecie wejść na dowolnym etapie</h2>
<p class="lead">Nie trzeba oddawać nam całości. Czasem mamy tylko zrobić pomiar, czasem tylko
dokumentację do wniosku, a czasem wchodzimy jako wykonawca do gotowego projektu.</p></div>
<p style="margin-top:28px"><a class="inl" href="uslugi.html">Pełny zakres usług</a></p>
</div></section>

<section><div class="w" style="text-align:center">
<h2 style="max-width:18em;margin:0 auto">Nie wiecie, na którym etapie jesteście?</h2>
<p class="lead" style="max-width:42em;margin:14px auto 0">Napiszcie, co to za budynek i co chcecie
zrobić. Odpowiadamy w ciągu dwóch dni roboczych, a pierwsza rozmowa nic nie kosztuje.</p>
<p style="margin-top:28px"><a class="btn" href="kontakt.html">Opiszcie obiekt</a></p>
</div></section>''')


def p_uslugi():
    gr=''
    for g,items in USL:
        def _poz(t,d):
            lk=USL_LINKI.get(t)
            dop=(f' <a class="inl" href="{lk[0]}">{lk[1]}</a>' if lk else '')
            return (f'<div style="border-top:1px solid {LIN};padding:22px 0"><h3>{t}</h3>'
                    f'<p class="cicha" style="margin-top:6px;max-width:46em">{d}{dop}</p></div>')
        poz=''.join(_poz(t,d) for t,d in items)
        gr+=f'<div style="margin-top:46px"><span class="m">{g}</span>{poz}<div style="border-top:1px solid {LIN}"></div></div>'
    return (blok('Zakres','Remont zabytku: od oględzin przed zakupem po rozliczenie dotacji',
                 'Ekspertyza, inwentaryzacja, pozwolenie konserwatorskie, dofinansowanie, projekt '
                 'i wykonawstwo. Możemy poprowadzić całość albo wejść tylko na wybranym etapie.',
                 cta=False,maly=True),
f'''<section><div class="w"><div class="nag" style="margin-bottom:24px"><h2>Zakres usług przy remoncie zabytku</h2></div>{gr}
<p class="cicha" style="margin-top:34px;max-width:62ch">Jak wyglądają poszczególne etapy od strony formalnej, opisaliśmy w
<a class="inl" href="poradnik-pozwolenie-konserwatorskie.html">tekście o pozwoleniu konserwatorskim</a> i w
<a class="inl" href="poradnik-material-w-zabytku.html">tekście o doborze materiałów</a>.</p>
<p style="margin-top:28px"><a class="btn" href="kontakt.html">Opiszcie obiekt</a></p></div></section>'''
+_proces_zajawka()
+'<section><div class="w"><div class="nag"><span class="m">Pytania</span>'
 '<h2>O co pytacie najczęściej</h2></div><div style="margin-top:30px;max-width:62em">'
+''.join(f'<details><summary>{q}</summary><p>{o}</p></details>' for q,o in USL_FAQ)
+'</div></div></section>')

# ---------------- DOFINANSOWANIA ----------------
DOT_FAQ=[
 ('Czy osoba prywatna może dostać dotację na remont zabytku?',
  'Tak, jeśli obiekt jest wpisany do rejestru zabytków. W programie ministra kultury „Ochrona zabytków” wnioski mogą składać osoby fizyczne, jednostki samorządu terytorialnego i inne jednostki organizacyjne będące właścicielem lub posiadaczem zabytku z rejestru albo mające go w trwałym zarządzie. Dotacje wojewódzkiego konserwatora działają na podobnej zasadzie.'),
 ('Czy dostanę dotację na budynek z gminnej ewidencji, bez wpisu do rejestru?',
  'Nie z programu ministra ani z dotacji wojewódzkiego konserwatora - te dotyczą obiektów wpisanych do rejestru. Część gmin prowadzi natomiast własne programy, które obejmują również obiekty z gminnej ewidencji zabytków. To trzeba sprawdzić w konkretnej gminie.'),
 ('Ile wynosi dofinansowanie?',
  'W programie ministra dotacja pokrywa co do zasady do 50 procent nakładów, a w przypadkach uzasadnionych szczególną wartością zabytku albo jego złym stanem zachowania może być wyższa. Wysokość dotacji wojewódzkiego konserwatora i dotacji gminnych zależy od regulaminu i budżetu danego naboru.'),
 ('Czy można dostać pieniądze na prace już wykonane?',
  'Tak, w trybie refundacji. Program ministra prowadzi osobny nabór na refundację nakładów poniesionych w latach poprzedzających rok złożenia wniosku. Warunkiem jest, żeby prace były prowadzone legalnie, czyli na podstawie pozwolenia konserwatorskiego.'),
 ('Kiedy składa się wnioski?',
  'Wnioski na prace planowane w kolejnym roku składa się jesienią roku poprzedzającego - u ministra zwykle w październiku i na początku listopada, u wojewódzkich konserwatorów najczęściej do końca listopada. Nabory na refundacje przypadają na pierwszą połowę roku. Dokładne terminy ogłaszają urzędy i trzeba je sprawdzać na bieżąco.'),
 ('Czy gwarantujecie przyznanie dotacji?',
  'Nie. Decyzję podejmuje urząd i w każdym naborze wnioski konkurują ze sobą. Odpowiadamy za kompletność dokumentacji, zgodność z regulaminem i terminowość złożenia - czyli za to, co da się kontrolować.'),
]

def p_dot():
    rows=''.join(f'<tr><td>{a}</td><td class="c">{b}</td><td class="c">{c}</td></tr>' for a,b,c in DOT)
    faq=''.join(f'<details><summary>{q}</summary><p>{o}</p></details>' for q,o in DOT_FAQ)
    return (blok('Dofinansowania','Remont zabytku rzadko płaci się z własnej kieszeni',
                 'Cztery ścieżki finansowania i jeden mechanizm podatkowy. Sprawdzamy wszystkie '
                 'i mówimy, która w Waszym przypadku ma sens.',cta=False,maly=True),
f"""<section><div class="w">
<table><thead><tr><th scope="col">Źródło</th><th scope="col">Kto składa wniosek</th><th scope="col">Kiedy</th></tr></thead><tbody>{rows}</tbody></table>
<div class="ob-ukl" style="margin-top:46px">
<div class="ob-tresc art">
<h2 id="minister">Program ministra kultury „Ochrona zabytków”</h2>
<p>Największy krajowy program dla obiektów wpisanych do rejestru zabytków. Finansuje prace
konserwatorskie, restauratorskie i roboty budowlane. Wnioski mogą składać osoby fizyczne,
jednostki samorządu terytorialnego oraz inne jednostki organizacyjne będące właścicielem
lub posiadaczem zabytku z rejestru albo mające go w trwałym zarządzie.</p>
<p>Program prowadzi dwa nabory w roku: na prace planowane - ogłaszany jesienią roku
poprzedzającego - i na refundację nakładów już poniesionych, w pierwszej połowie roku.
W edycji na 2026 rok budżet programu wyniósł ponad 200 mln zł
(<a class="inl" href="https://www.gov.pl/web/kultura/ochrona-zabytkow-2026" rel="noopener" target="_blank">gov.pl</a>).</p>
<p>Dotacja pokrywa co do zasady do 50 procent nakładów. W przypadkach uzasadnionych szczególną
wartością zabytku albo jego złym stanem zachowania może być wyższa.</p>

<h2 id="wkz">Dotacja wojewódzkiego konserwatora zabytków</h2>
<p>Każde województwo ma własny budżet, własny regulamin i własny nabór. Dotyczy wyłącznie
obiektów wpisanych do rejestru zabytków - wpis do gminnej ewidencji nie wystarcza. Terminy
są zbliżone w całym kraju: nabór na prace planowane w kolejnym roku prowadzi się zwykle
w październiku i listopadzie, z terminem na koniec listopada, a nabór na refundacje
w pierwszej połowie roku.</p>
<p>Dla obiektów w Wielkopolsce właściwy jest
<a class="inl" href="https://poznan.wuoz.gov.pl/dotacje/dotacje-2027" rel="noopener" target="_blank">Wielkopolski Wojewódzki Konserwator Zabytków</a>.
Pracujemy w całej Polsce, więc wniosek przygotowujemy pod regulamin właściwego województwa.</p>

<h2 id="gmina">Dotacja gminy albo miasta</h2>
<p>Gminy mogą udzielać dotacji na podstawie uchwały rady gminy. To ścieżka najczęściej pomijana,
a często najłatwiejsza: budżety są mniejsze, ale konkurencja też, a część gmin obejmuje
dotacją również obiekty z gminnej ewidencji zabytków, nie tylko z rejestru. Nabory ogłaszane
są zwykle jesienią, na rok następny, a regulaminy wymagają zakończenia i odbioru prac
w roku, na który przyznano środki.</p>

<h2 id="rpoz">Rządowy Program Odbudowy Zabytków</h2>
<p>Program obsługiwany przez Bank Gospodarstwa Krajowego, w którym wnioski składają jednostki
samorządu terytorialnego - także na obiekty należące do innych właścicieli, w trybie dotacji
udzielanej przez gminę. Dofinansowanie sięgało 98 procent wartości inwestycji. Przeprowadzono
dwa nabory w 2023 roku; na {STAN_DOT} nowy nabór nie został ogłoszony, a środki z poprzednich
edycji są nadal rozliczane
(<a class="inl" href="https://www.bgk.pl/programy-i-fundusze/programy/rzadowy-program-odbudowy-zabytkow/" rel="noopener" target="_blank">BGK</a>).</p>
<p>Jeśli Wasz obiekt należy do parafii albo osoby prywatnej, droga wiedzie przez gminę -
i trzeba zacząć rozmowę z gminą wcześnie, bo to ona składa wniosek.</p>

<h2 id="ulga">Ulga podatkowa w PIT</h2>
<p>Osobno od dotacji działa odliczenie w podatku dochodowym wydatków na prace przy zabytku
wpisanym do rejestru. Zasady i limity zmieniały się od wprowadzenia ulgi, a warunkiem jest
między innymi posiadanie pozwolenia i zaświadczenia konserwatora zabytków. Aktualne brzmienie
przepisów znajdziecie na
<a class="inl" href="https://podatki.gov.pl/ulgi-i-odliczenia/ulga-na-zabytki-pit" rel="noopener" target="_blank">podatki.gov.pl</a>.
Nie doradzamy podatkowo - przy planowaniu wydatków pod ulgę warto rozmawiać z doradcą.</p>

<h2 id="warunki">Czego dotacja nie obejmie</h2>
<ul>
<li>Prac wykonanych bez wymaganego pozwolenia konserwatorskiego. To wyklucza także refundację.</li>
<li>Obiektów bez wpisu do rejestru - w programie ministra i u konserwatora wojewódzkiego.</li>
<li>Prac, które nie mieszczą się w definicji prac konserwatorskich, restauratorskich
i robót budowlanych przy zabytku. Wyposażenie i aranżacja wnętrz zwykle nie przechodzą.</li>
<li>Kosztów poniesionych przed podpisaniem umowy dotacyjnej, jeśli regulamin tego nie dopuszcza.</li>
</ul>
<p>Pozwolenie konserwatorskie jest więc warunkiem nie tylko prac, ale i pieniędzy. Procedurę
opisaliśmy krok po kroku w <a class="inl" href="poradnik-pozwolenie-konserwatorskie.html">osobnym tekście</a>,
a to, co decyduje o kosztach, w <a class="inl" href="poradnik-ile-kosztuje-remont-zabytku.html">tekście o cenie remontu</a>.</p>

<h2 id="rytm">Rytm roku</h2>
<table><thead><tr><th scope="col">Okres</th><th scope="col">Co się dzieje</th></tr></thead><tbody>
<tr><td>Wiosna i lato</td><td class="c">badania, projekt, pozwolenie konserwatorskie, kosztorys</td></tr>
<tr><td>Jesień</td><td class="c">wnioski o dotacje na prace planowane w kolejnym roku</td></tr>
<tr><td>Zima</td><td class="c">rozstrzygnięcia naborów, umowy dotacyjne</td></tr>
<tr><td>Kolejny rok</td><td class="c">realizacja prac, odbiór i rozliczenie w terminie z regulaminu</td></tr>
</tbody></table>
<p>Wniosek składa się na prace, które mają już projekt i pozwolenie. Dlatego praktyczny moment
na start to wiosna roku poprzedzającego, nie jesień.</p>

<div class="art-faq"><h2 id="faq">Pytania o dofinansowania</h2>{faq}</div>

<div class="art-zrodla"><span class="m">Źródła</span><ul>
<li><a class="inl" href="https://www.gov.pl/web/kultura/ochrona-zabytkow-2026" rel="noopener" target="_blank">Program „Ochrona zabytków” - Ministerstwo Kultury i Dziedzictwa Narodowego</a></li>
<li><a class="inl" href="https://poznan.wuoz.gov.pl/dotacje/dotacje-2027" rel="noopener" target="_blank">Dotacje Wielkopolskiego Wojewódzkiego Konserwatora Zabytków</a></li>
<li><a class="inl" href="https://www.bgk.pl/programy-i-fundusze/programy/rzadowy-program-odbudowy-zabytkow/" rel="noopener" target="_blank">Rządowy Program Odbudowy Zabytków - BGK</a></li>
<li><a class="inl" href="https://podatki.gov.pl/ulgi-i-odliczenia/ulga-na-zabytki-pit" rel="noopener" target="_blank">Ulga na zabytki w PIT - podatki.gov.pl</a></li>
</ul></div>
</div>
<aside class="ob-dane">
<span class="m">Co robimy my</span>
<ul style="margin:10px 0 0;padding-left:18px;display:flex;flex-direction:column;gap:8px;font-size:14.5px;line-height:1.45">
<li>Sprawdzamy status ochrony i kwalifikowalność obiektu</li>
<li>Kompletujemy dokumentację techniczną do wniosku</li>
<li>Pilnujemy terminów naborów</li>
<li>Przygotowujemy dokumenty do rozliczenia</li></ul>
<div style="margin-top:22px;border-top:1px solid {LIN};padding-top:18px">
<span class="m">Czego potrzebujemy od Was</span>
<ul style="margin:10px 0 0;padding-left:18px;display:flex;flex-direction:column;gap:8px;font-size:14.5px;line-height:1.45">
<li>Decyzję o wpisie do rejestru</li>
<li>Dokument własności obiektu</li>
<li>Zgodę na kontakt z urzędem w Waszym imieniu</li>
<li>Czas: start wiosną roku poprzedzającego</li></ul></div>
<div style="margin-top:22px;border-top:1px solid {LIN};padding-top:18px">
<p class="cicha" style="font-size:14.5px;line-height:1.5">Nie obiecujemy przyznania dotacji. Decyzję podejmuje urząd, my odpowiadamy za kompletność i terminowość dokumentów.</p>
<p style="margin-top:14px"><a class="btn" href="kontakt.html">Sprawdźmy Wasz obiekt</a></p></div>
<p class="m" style="margin-top:20px">Stan na {STAN_DOT}</p>
</aside>
</div></div></section>""")

# ---------------- ZESPOL ----------------
def _zespol_zrodlo():
    """Zespol z panelu, a gdy bazy nie ma - stala lista z dane.py.
    Zwraca (lista krotek jak ZESPOL, slownik info, zbior imion z danych demo)."""
    if not OSOBY_Z_BAZY:
        return ZESPOL, ZESPOL_INFO, set()
    lista, info, demo = [], {}, set()
    for o in OSOBY_Z_BAZY:
        n=o['imie']
        lista.append((n, o.get('rola') or 'Architekt',
                      o.get('wyksztalcenie') or '[WYKSZTAŁCENIE]',
                      o.get('doswiadczenie') or '[DOŚWIADCZENIE: lata pracy, rodzaje obiektów]',
                      o.get('uprawnienia') or '[UPRAWNIENIA: numer i izba]',
                      o.get('telefon') or ''))
        stary=ZESPOL_INFO.get(n,{})
        info[n]={'zaint':o.get('zainteresowania') or stary.get('zaint',''),
                 'foto':None,'podpis':'',
                 'prace':o.get('prace') or stary.get('prace',''),
                 'ciek':o.get('ciekawostka') or '',
                 'portret':o.get('portret') or ''}
        if o.get('demo'): demo.add(n)
    return lista, info, demo

def p_zespol():
    import json
    ZESP, ZINFO, DEMO = _zespol_zrodlo()
    def _kadr(n,i=0):
        pl=(ZINFO.get(n) or {}).get('portret')
        if pl:
            return (f'<div class="portret szkic-rys">'
                    f'<img src="img/{pl}" alt="Szkic portretu - {n}" loading="lazy"></div>')
        """Szkic postaci zamiast zdjecia - ten sam jezyk graficzny co logo.
        Dwa warianty, zeby karty nie byly identyczne."""
        if i % 2:
            biust=('<path d="M14 240 C14 182 52 142 100 142 C148 142 186 182 186 240"/>'
                   '<path d="M44 240 C44 200 70 172 100 172 C130 172 156 200 156 240"/>'
                   '<path d="M74 240 C74 216 86 202 100 202 C114 202 126 216 126 240"/>')
            glowa=('<circle cx="100" cy="104" r="44"/><circle cx="100" cy="104" r="30"/>'
                   '<circle cx="100" cy="104" r="16"/>')
        else:
            biust=('<path d="M12 240 C12 180 50 138 100 138 C150 138 188 180 188 240"/>'
                   '<path d="M38 240 C38 194 66 162 100 162 C134 162 162 194 162 240"/>'
                   '<path d="M64 240 C64 208 80 186 100 186 C120 186 136 208 136 240"/>'
                   '<path d="M86 240 C86 224 92 214 100 214 C108 214 114 224 114 240"/>')
            glowa=('<circle cx="100" cy="100" r="42"/><circle cx="100" cy="100" r="24"/>')
        return (f'<div class="portret szkic-post"><svg viewBox="-14 -14 228 268" '
                f'role="img" aria-label="Szkic postaci - {n}" preserveAspectRatio="xMidYMid meet">'
                f'<g fill="none" stroke="{ZIE}" stroke-width="3" stroke-linecap="round">'
                f'{biust}{glowa}</g></svg></div>')
    kar=''
    dane=[]
    for i,(n,rola,w,d,u,tel) in enumerate(ZESP):
        inf=ZINFO.get(n,{})
        plak=''
        kar+=(f'<button class="arch" type="button" data-k="{i}" aria-expanded="false" aria-controls="zinfo">'
              f'{_kadr(n,i)}<div class="arch-tr"><h2 class="arch-h">{n}</h2><p class="m">{rola}</p>{plak}'
              f'<dl class="arch-dl"><dt>Wykształcenie</dt><dd>{w}</dd>'
              f'<dt>Doświadczenie</dt><dd>{d}</dd><dt>Uprawnienia</dt><dd>{u}</dd></dl>'
              f'<span class="inl arch-wiecej">Zobacz więcej</span></div></button>')
        dane.append({'imie':n,'rola':rola,'wyk':w,'dosw':d,'upr':u,'tel':tel,
                     'zaint':inf.get('zaint',''),'foto':inf.get('foto'),
                     'podpis':inf.get('podpis',''),'prace':inf.get('prace',''),
                     'ciek':inf.get('ciek','')})
    faq=''.join(f'<div style="border-top:1px solid {LIN};padding:22px 0"><h3>{q}</h3>'
                f'<p class="cicha" style="margin-top:7px;max-width:46em">{a}</p></div>' for q,a in FAQ)
    return (blok('Architekci','Projekt prowadzi osoba, z którą rozmawiacie',
                 'Dwóch architektów, obaj współwłaściciele. Nie przekazujemy sprawy dalej.',cta=False,maly=True),
f"""<section><div class="w">
<div class="zesp" id="zesp"><div class="zesp-karty">{kar}</div>
<div class="zesp-info" id="zinfo" hidden></div></div>
<p class="cicha" style="margin-top:20px">{'Treść wizytówek jest przykładowa - podmieniacie ją w panelu. Numery uprawnień wpiszcie własne.' if DEMO else 'Pola w nawiasach uzupełniamy po otrzymaniu danych od Was.'}</p>
<script type="application/json" id="zdane">{json.dumps(dane,ensure_ascii=False)}</script>
</div></section>
<section class="szara"><div class="w">
<div class="nag"><span class="m">Pytania</span><h2>O co pytają najczęściej</h2></div>
<div style="margin-top:30px">{faq}<div style="border-top:1px solid {LIN}"></div></div></div></section>""")

# ---------------- POLITYKA PRYWATNOSCI ----------------
def p_prywatnosc():
    return (blok('Dokumenty','Polityka prywatności',
                 'Kto przetwarza Wasze dane, w jakim celu, jak długo i jakie macie prawa. '
                 'Krótko, bo zbieramy niewiele.',cta=False,maly=True),
f"""<section class="art-sekcja"><div class="w">
<div class="ob-ukl">
<div class="ob-tresc art">
<p class="lead">Ta strona nie używa plików cookies, nie prowadzi analityki i nie przekazuje danych
żadnym serwisom zewnętrznym. Jedyne dane osobowe, jakie możemy od Was otrzymać, to te,
które sami podacie w formularzu kontaktowym, w mailu albo w rozmowie telefonicznej.</p>

<h2 id="administrator">Administrator danych</h2>
<p>Administratorem danych osobowych jest <strong>Arcada Concept sp. z o.o.</strong>,
ul. Wrzosowa 3, 62-571 Żychlin, NIP 665 305 91 60, KRS 0001051640.</p>
<p>Kontakt w sprawach dotyczących danych:
<a class="inl" href="mailto:arcada.concept@gmail.com">arcada.concept@gmail.com</a>,
telefon <a class="inl" href="tel:+48693429479">+48 693 429 479</a>.</p>

<h2 id="jakie-dane">Jakie dane zbieramy</h2>
<ul>
<li><strong>Z formularza kontaktowego:</strong> imię i nazwisko, adres e-mail, numer telefonu
(opcjonalnie), rodzaj obiektu i treść opisu, który wpiszecie.</li>
<li><strong>Z korespondencji i rozmów:</strong> dane, które sami podacie, w tym informacje
o obiekcie i jego lokalizacji.</li>
<li><strong>Z logów serwera:</strong> adres IP, data i godzina zapytania, typ przeglądarki.
Te dane zapisuje serwer hostingowy i służą wyłącznie do zapewnienia bezpieczeństwa
oraz diagnostyki awarii.</li>
</ul>
<div class="uwaga"><p>Formularz kontaktowy zacznie wysyłać wiadomości po uruchomieniu skrzynki
w domenie arcadaconcept.pl. Do tego czasu nie zbieramy przez niego żadnych danych.</p></div>

<h2 id="cel">W jakim celu i na jakiej podstawie</h2>
<table><thead><tr><th scope="col">Cel</th><th scope="col">Podstawa prawna</th></tr></thead><tbody>
<tr><td>Odpowiedź na zapytanie i przedstawienie oferty</td><td class="c">art. 6 ust. 1 lit. b RODO - działania przed zawarciem umowy</td></tr>
<tr><td>Wykonanie umowy i prowadzenie dokumentacji prac</td><td class="c">art. 6 ust. 1 lit. b RODO</td></tr>
<tr><td>Rozliczenia podatkowe i księgowe</td><td class="c">art. 6 ust. 1 lit. c RODO - obowiązek prawny</td></tr>
<tr><td>Bezpieczeństwo serwisu, dochodzenie roszczeń</td><td class="c">art. 6 ust. 1 lit. f RODO - uzasadniony interes</td></tr>
</tbody></table>
<p>Podanie danych jest dobrowolne, ale bez adresu e-mail albo numeru telefonu nie możemy
odpowiedzieć na wiadomość.</p>

<h2 id="jak-dlugo">Jak długo przechowujemy</h2>
<ul>
<li>Korespondencja, która nie doprowadziła do współpracy: do dwóch lat od ostatniego kontaktu.</li>
<li>Dane klientów i dokumentacja prac: przez okres wykonywania umowy, a następnie przez czas
wymagany przepisami podatkowymi i okresem przedawnienia roszczeń.</li>
<li>Logi serwera: zgodnie z polityką dostawcy hostingu, zwykle kilka miesięcy.</li>
</ul>

<h2 id="komu">Komu przekazujemy dane</h2>
<p>Nie sprzedajemy i nie udostępniamy danych w celach marketingowych. Dane mogą trafić wyłącznie do:</p>
<ul>
<li>dostawcy hostingu i poczty, na którego serwerach działa strona i skrzynka e-mail,</li>
<li>biura rachunkowego, w zakresie niezbędnym do rozliczeń,</li>
<li>urzędów i organów, gdy prowadzimy sprawę w Waszym imieniu - wyłącznie na podstawie
Waszego upoważnienia i w zakresie, który z niego wynika,</li>
<li>organów publicznych, gdy wynika to z przepisów prawa.</li>
</ul>
<p>Nie przekazujemy danych poza Europejski Obszar Gospodarczy.</p>

<h2 id="cookies">Pliki cookies i narzędzia zewnętrzne</h2>
<p>Serwis nie zapisuje plików cookies, nie korzysta z narzędzi analitycznych ani z wtyczek
serwisów społecznościowych. Czcionki i obrazy pobierane są z tego samego serwera, na którym
stoi strona - przeglądarka nie wysyła zapytań do firm trzecich. Dlatego nie wyświetlamy
banera zgody na cookies: nie ma na co się zgadzać.</p>
<p>Jeśli w przyszłości dodamy narzędzie analityczne, ta strona zostanie zaktualizowana przed
jego uruchomieniem.</p>

<h2 id="prawa">Wasze prawa</h2>
<p>W odniesieniu do swoich danych macie prawo do:</p>
<ul>
<li>dostępu do danych i otrzymania ich kopii,</li>
<li>sprostowania danych nieprawidłowych,</li>
<li>usunięcia danych, jeśli nie mamy podstawy do dalszego przetwarzania,</li>
<li>ograniczenia przetwarzania,</li>
<li>wniesienia sprzeciwu wobec przetwarzania opartego na uzasadnionym interesie,</li>
<li>przenoszenia danych,</li>
<li>wniesienia skargi do Prezesa Urzędu Ochrony Danych Osobowych.</li>
</ul>
<p>Żądanie wystarczy przesłać na adres e-mail podany wyżej. Odpowiadamy w terminie
wynikającym z RODO, czyli zwykle w ciągu miesiąca.</p>

<h2 id="profilowanie">Profilowanie i decyzje automatyczne</h2>
<p>Nie profilujemy i nie podejmujemy wobec Was decyzji w sposób automatyczny.</p>

<h2 id="zmiany">Zmiany polityki</h2>
<p>Jeśli zmienimy zakres zbieranych danych albo narzędzia używane na stronie, zaktualizujemy
ten dokument. Data ostatniej aktualizacji jest podana na dole strony, w numerze wersji.</p>
</div>
<aside class="ob-dane">
<span class="m">W skrócie</span>
<ul style="margin:10px 0 0;padding-left:18px;display:flex;flex-direction:column;gap:8px;font-size:14.5px;line-height:1.45">
<li>Brak cookies i analityki</li>
<li>Brak skryptów firm trzecich</li>
<li>Dane tylko z formularza, maila i rozmowy</li>
<li>Bez przekazywania poza EOG</li></ul>
<div style="margin-top:22px;border-top:1px solid {LIN};padding-top:18px">
<span class="m">W tekście</span><nav class="spis" aria-label="Spis treści">
<a href="#administrator">Administrator danych</a>
<a href="#jakie-dane">Jakie dane zbieramy</a>
<a href="#cel">Cel i podstawa prawna</a>
<a href="#jak-dlugo">Okres przechowywania</a>
<a href="#komu">Odbiorcy danych</a>
<a href="#cookies">Cookies i narzędzia</a>
<a href="#prawa">Wasze prawa</a>
<a href="#profilowanie">Profilowanie</a>
<a href="#zmiany">Zmiany polityki</a></nav></div>
<p class="m" style="margin-top:20px">Stan na listopad 2026</p>
</aside>
</div></div></section>""")

# ---------------- PORADNIK ----------------
def p_poradnik():
    import poradnik as _por
    return _por.indeks()

# ---------------- KONTAKT ----------------
def p_kontakt():
    return (blok('Kontakt','Macie obiekt pod ochroną konserwatora?',
                 'Napiszcie, co to za budynek i co chcecie zrobić. Odpowiadamy w ciągu dwóch dni roboczych.',cta=False,maly=True),
f'''<section><div class="w"><div class="g2" style="margin-top:0;max-width:980px">
<form id="kf" novalidate>
<label for="f1">Imię i nazwisko<input id="f1" name="imie" autocomplete="name" required></label>
<label for="f2">E-mail<input id="f2" name="email" type="email" autocomplete="email" required></label>
<label for="f4">Telefon<input id="f4" name="tel" type="tel" autocomplete="tel"></label>
<label for="f5">Rodzaj obiektu<select id="f5" name="rodzaj"><option>Kościół albo kaplica</option><option>Dwór albo pałac</option><option>Kamienica</option><option>Inny obiekt zabytkowy</option></select></label>
<label for="f3">Opis obiektu i prac<textarea id="f3" name="opis" placeholder="Gdzie jest budynek, czy jest wpisany do rejestru, co chcecie zrobić" required></textarea></label>
<p id="ke" hidden class="blad" role="alert" aria-live="polite"></p>
<button class="btn" type="submit">Wyślij opis obiektu</button>
<p class="cicha" style="font-size:13px">Dane z formularza służą tylko do odpowiedzi na wiadomość.</p>
</form>
<div id="kok" hidden tabindex="-1" class="boks"><h2>Wiadomość przygotowana</h2>
<p class="cicha" style="margin-top:9px">Formularz zacznie wysyłać wiadomości po uruchomieniu skrzynki w domenie. Na razie napiszcie na arcada.concept@gmail.com albo zadzwońcie.</p></div>
<div class="boks">
<span class="m">Adres</span><p style="margin-top:6px">Arcada Concept sp. z o.o.<br>ul. Wrzosowa 3, 62-571 Żychlin</p>
<span class="m" style="display:block;margin-top:22px">E-mail</span><p style="margin-top:2px"><a class="inl" href="mailto:arcada.concept@gmail.com">arcada.concept@gmail.com</a></p>
<span class="m" style="display:block;margin-top:14px">Telefon</span><p style="margin-top:2px"><a class="inl" href="tel:+48693429479">+48 693 429 479</a></p>
<span class="m" style="display:block;margin-top:22px">Odpowiadamy</span><p class="cicha" style="margin-top:6px">W ciągu dwóch dni roboczych.</p>
<span class="m" style="display:block;margin-top:22px">Obszar</span><p class="cicha" style="margin-top:6px">Cała Polska. Dojeżdżamy na wizję lokalną.</p>
</div></div></div></section>
<section class="szara"><div class="w">
<div class="ob-ukl">
<div class="ob-tresc art">
<h2 id="co-napisac">Co warto napisać w pierwszej wiadomości</h2>
<p>Im więcej z tych rzeczy podacie od razu, tym konkretniejsza będzie odpowiedź. Nie musicie mieć wszystkiego - piszcie to, co wiecie.</p>
<ul>
<li><strong>Gdzie jest budynek.</strong> Miejscowość i gmina wystarczą. Numer działki przyspiesza sprawdzenie statusu ochrony.</li>
<li><strong>Jaka forma ochrony.</strong> Wpis do rejestru zabytków, gminna ewidencja, strefa ochrony w planie, albo „nie wiem” - to też jest odpowiedź i potrafimy ją sprawdzić.</li>
<li><strong>Co chcecie zrobić.</strong> Zabezpieczyć dach, przystosować do nowej funkcji, przygotować wniosek o dotację, wykonać inwentaryzację.</li>
<li><strong>Na kiedy.</strong> Jeśli celujecie w konkretny nabór dotacyjny, podajcie który - terminy decydują o kolejności prac.</li>
<li><strong>Co już jest.</strong> Projekt, ekspertyza, decyzja o wpisie, wcześniejsze pozwolenia, dokumentacja z poprzednich remontów.</li>
<li><strong>Zdjęcia.</strong> Elewacje z czterech stron i miejsca, które Was niepokoją. Zwykłe zdjęcia telefonem są w porządku.</li>
</ul>
<h2 id="jak-to-idzie">Jak wygląda pierwszy kontakt</h2>
<ol>
<li><strong>Odpowiedź na maila, do dwóch dni roboczych.</strong> Piszemy, czego brakuje, żeby ocenić sprawę, i czy to obiekt, przy którym możemy pomóc.</li>
<li><strong>Rozmowa.</strong> Dwadzieścia minut telefonu zwykle wystarcza, żeby ustalić zakres i kolejność.</li>
<li><strong>Wizja lokalna.</strong> Oględziny na miejscu, z pomiarem, jeśli od razu ma sens. Dojeżdżamy w całej Polsce.</li>
<li><strong>Zakres i wycena.</strong> Pisemnie, z podziałem na etapy i z informacją, co jest obowiązkowe, a co można odłożyć.</li>
</ol>
<div class="uwaga"><p>Nie wyceniamy remontu zabytku przez telefon i nie podajemy ceny za metr. Powody opisaliśmy w tekście <a class="inl" href="poradnik-ile-kosztuje-remont-zabytku.html">Ile kosztuje remont zabytku</a>.</p></div>
<h2 id="kiedy-pisac">Kiedy warto napisać wcześniej niż później</h2>
<ul>
<li>Przed zakupem obiektu - ekspertyza przed podpisaniem jest najtańszą pozycją w całym procesie</li>
<li>Jesienią, jeśli planujecie wnioskować o dotację na prace w kolejnym roku</li>
<li>Gdy pojawią się zacieki, pęknięcia albo ugięcia - prace zabezpieczające mają własny, krótszy tryb</li>
<li>Gdy urząd wezwał Was do uzupełnienia wniosku i nie wiecie, czego dokładnie oczekuje</li>
</ul>
</div>
<aside class="ob-dane">
<span class="m">Siedziba</span>
<p style="margin-top:6px;font-size:15.5px;line-height:1.5">Arcada Concept sp. z o.o.<br>ul. Wrzosowa 3<br>62-571 Żychlin</p>
<div style="margin-top:20px;border-top:1px solid #DDE5E0;padding-top:16px">
<span class="m">Telefony</span>
<p style="margin-top:6px;font-size:15.5px;line-height:1.6">
<a class="inl" href="tel:+48693429479">693 429 479</a><br>
<a class="inl" href="tel:+48609103397">609 103 397</a></p></div>
<div style="margin-top:20px;border-top:1px solid #DDE5E0;padding-top:16px">
<span class="m">Dane rejestrowe</span>
<p class="cicha" style="margin-top:6px;font-size:14.5px;line-height:1.5">NIP 665 305 91 60<br>KRS 0001051640</p></div>
<div style="margin-top:20px;border-top:1px solid #DDE5E0;padding-top:16px">
<span class="m">Dane z formularza</span>
<p class="cicha" style="margin-top:6px;font-size:14.5px;line-height:1.5">Używamy ich tylko do odpowiedzi na wiadomość. Szczegóły w <a class="inl" href="polityka-prywatnosci.html">polityce prywatności</a>.</p></div>
</aside>
</div></div></section>''')

def zbuduj_pliki(out=None):
  out=out or OUT
  os.makedirs(out,exist_ok=True)
  PG=[('index.html','Remonty zabytków w całej Polsce · Arcada Concept','Remontujemy tylko zabytki. Pomiar, dokumentacja, pozwolenia konserwatorskie, dofinansowania i roboty budowlane. Cała Polska.',p_start),
      ('realizacje.html','Realizacje - remonty zabytków · Arcada Concept','Portfolio: kaplica cmentarna z kryptą w Kościelcu, zakres prac, inwestor, wartość kontraktu i poświadczenie odbioru.',p_realizacje),
      ('proces.html','Remont zabytku krok po kroku - jak pracujemy · Arcada Concept','Osiem etapów od zgłoszenia do rozliczonej dotacji: wizja lokalna, pomiar, wycena, pozwolenie konserwatorskie, dotacje, roboty i odbiór.',p_proces),
      ('uslugi.html','Remont zabytków: ekspertyza, pozwolenia, roboty · Arcada','Ekspertyza przed zakupem zabytku, inwentaryzacja 3D, pozwolenie konserwatorskie, wnioski o dotacje, projekt i wykonawstwo. Remont zabytków w całej Polsce.',p_uslugi),
      ('dofinansowania.html','Dofinansowania na remont zabytku · Arcada Concept','Program ministra, dotacja wojewódzkiego konserwatora, środki gminy. Co robimy my, czego potrzebujemy od Was.',p_dot),
      ('zespol.html','Architekci konserwatorscy · Arcada Concept','Dwóch architektów, obaj współwłaściciele. Projekt prowadzi osoba, z którą rozmawiacie - nie przekazujemy sprawy dalej. Remonty zabytków w całej Polsce.',p_zespol),
      ('poradnik.html','Poradnik: remonty zabytków · Arcada Concept','Sześć tekstów o kosztach, formalnościach i materiałach w remoncie zabytku. Co decyduje o cenie i o tym, czy urząd wyda zgodę.',p_poradnik),
      ('kontakt.html','Kontakt - wycena remontu zabytku · Arcada Concept','Napiszcie, co to za budynek i co chcecie zrobić. Odpowiadamy w ciągu dwóch dni roboczych.',p_kontakt),
      ('polityka-prywatnosci.html','Polityka prywatności · Arcada Concept','Kto przetwarza dane z formularza, w jakim celu i jak długo. Serwis nie używa cookies ani narzędzi analitycznych.',p_prywatnosc)]
  import shutil
  n=0
  import json as _json
  FIRMA={"@context":"https://schema.org","@type":"ProfessionalService",
    "name":"Arcada Concept sp. z o.o.",
    "description":"Remonty i konserwacja obiektów zabytkowych w całej Polsce: pomiar, "
                  "dokumentacja, pozwolenia konserwatorskie, dofinansowania i roboty budowlane.",
    "url":DOMENA,"telephone":"+48693429479","email":"arcada.concept@gmail.com",
    "address":{"@type":"PostalAddress","streetAddress":"ul. Wrzosowa 3",
               "postalCode":"62-571","addressLocality":"Żychlin","addressCountry":"PL"},
    "areaServed":{"@type":"Country","name":"Polska"},
    "knowsAbout":["konserwacja zabytków","remont zabytku","inwentaryzacja architektoniczna",
                  "pozwolenie konserwatorskie","dofinansowanie na zabytki","skanowanie laserowe"]}
  for fn,t,d,f in PG:
    zb,tr=f()
    dd=''
    if fn=='index.html':
      dd='<script type="application/ld+json">'+_json.dumps(FIRMA,ensure_ascii=False)+'</script>'
    elif fn=='zespol.html' and FAQ:
      faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
            {"@type":"Question","name":q,
             "acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
      dd='<script type="application/ld+json">'+_json.dumps(faq,ensure_ascii=False)+'</script>'
    elif fn=='uslugi.html':
      usl=[]
      for grupa,items in USL:
        for _nazwa,_opis in items:
          usl.append({"@type":"Service","name":_nazwa,"description":_opis,
                      "serviceType":grupa,
                      "provider":{"@type":"Organization","name":"Arcada Concept sp. z o.o."},
                      "areaServed":{"@type":"Country","name":"Polska"}})
      lista={"@context":"https://schema.org","@type":"ItemList",
             "name":"Usługi Arcada Concept","numberOfItems":len(usl),
             "itemListElement":[{"@type":"ListItem","position":k+1,"item":u}
                                for k,u in enumerate(usl)]}
      fq={"@context":"https://schema.org","@type":"FAQPage",
          "mainEntity":[{"@type":"Question","name":q,
            "acceptedAnswer":{"@type":"Answer","text":o}} for q,o in USL_FAQ]}
      dd=('<script type="application/ld+json">'+_json.dumps(lista,ensure_ascii=False)+'</script>'
          '<script type="application/ld+json">'+_json.dumps(fq,ensure_ascii=False)+'</script>')
    elif fn=='dofinansowania.html':
      faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
            {"@type":"Question","name":q,
             "acceptedAnswer":{"@type":"Answer","text":o}} for q,o in DOT_FAQ]}
      dd='<script type="application/ld+json">'+_json.dumps(faq,ensure_ascii=False)+'</script>'
    elif fn=='kontakt.html':
      kon={"@context":"https://schema.org","@type":"ContactPage",
           "name":"Kontakt - Arcada Concept","url":DOMENA+"kontakt.html",
           "inLanguage":"pl-PL",
           "mainEntity":{"@type":"Organization","name":"Arcada Concept sp. z o.o.",
             "url":DOMENA,"email":"arcada.concept@gmail.com",
             "address":{"@type":"PostalAddress","streetAddress":"ul. Wrzosowa 3",
                        "postalCode":"62-571","addressLocality":"Żychlin","addressCountry":"PL"},
             "contactPoint":[{"@type":"ContactPoint","telephone":"+48693429479",
                              "contactType":"obsługa klienta","areaServed":"PL",
                              "availableLanguage":"Polish"},
                             {"@type":"ContactPoint","telephone":"+48609103397",
                              "contactType":"obsługa klienta","areaServed":"PL",
                              "availableLanguage":"Polish"}]}}
      dd='<script type="application/ld+json">'+_json.dumps(kon,ensure_ascii=False)+'</script>'
    elif fn=='poradnik.html':
      try:
        import poradnik as _por
        dd=_por.dane_indeksu(DOMENA)
      except Exception as e:
        print('jsonld poradnika pominiety:',e)
    elif fn=='realizacje.html' and OBIEKTY_Z_BAZY:
      lista={"@context":"https://schema.org","@type":"ItemList",
             "name":"Realizacje Arcada Concept","numberOfItems":len(OBIEKTY_Z_BAZY),
             "itemListElement":[{"@type":"ListItem","position":k+1,"name":o['tytul'],
                                 "url":DOMENA+_plik_obiektu(o)}
                                for k,o in enumerate(OBIEKTY_Z_BAZY)]}
      dd='<script type="application/ld+json">'+_json.dumps(lista,ensure_ascii=False)+'</script>'
    open(f'{out}/{fn}','w',encoding='utf-8').write(strona(fn,t,d,zb,tr,plik=fn,dane=dd))
    n+=1
  # osobna strona dla kazdego obiektu z bazy
  if OBIEKTY_Z_BAZY:
    ile=len(OBIEKTY_Z_BAZY)
    for i,o in enumerate(OBIEKTY_Z_BAZY):
      zb,tr=p_obiekt(o,i,ile)
      pl=_plik_obiektu(o)
      tyt=o['tytul']
      if len(tyt)>44: tyt=f"{tyt[:41].rsplit(' ',1)[0]}… · Arcada"
      elif len(tyt)>26: tyt=f"{tyt} · Arcada Concept"
      else: tyt=f"{tyt} - remont zabytku · Arcada Concept"
      op=_opis_obiektu(o)
      open(f"{out}/{pl}",'w',encoding='utf-8').write(
          strona('realizacje.html',tyt,op,zb,tr,plik=pl,dane=_dane_obiektu(o,pl)))
      n+=1
  # warianty strony glownej - narzedzie do wyboru, kasowane po decyzji
  try:
    import uslugi_w as _uw0
    for k, nazwa in _uw0.WARIANTY:
      if k == 'a':
        continue
      pl = f'index-{k}.html'
      zb, tr = p_start(k)
      open(f'{out}/{pl}','w',encoding='utf-8').write(
          strona('index.html', f'Strona główna, wariant {k.upper()}: {nazwa} - Arcada Concept',
                 'Propozycja układu strony głównej. Wersja robocza do wyboru.', zb, tr))
      n+=1
  except Exception as e:
    print('warianty glownej pominiete:', e)
  # propozycje podstrony uslug
  try:
    import uslugi_w as _uw
    for k,nazwa in _uw.WARIANTY:
      zb,tr=_uw.RENDER[k]()
      pl=f'uslugi-{k}.html'
      open(f'{out}/{pl}','w',encoding='utf-8').write(
          strona('uslugi.html',f'Usługi, wariant {k.upper()}: {nazwa} - Arcada Concept',
                 'Propozycja układu podstrony Usługi. Wersja robocza do wyboru.',
                 zb,tr,plik=pl))
      n+=1
  except Exception as e:
    print('warianty uslug pominiete:',e)
  # strony artykulow poradnika
  try:
    import poradnik as _por
    for i,a in enumerate(_por.ART):
      zb,tr=_por.artykul(a,i)
      pl=_por._plik(a)
      open(f'{out}/{pl}','w',encoding='utf-8').write(
          strona('poradnik.html',a['tyt'],a['opis'],zb,tr,plik=pl,
                 dane=_por.dane_artykulu(a,DOMENA)))
      n+=1
  except Exception as e:
    print('poradnik pominiety:',e)
  # narzedzie robocze: podglad na telefonie i tablecie
  try:
    from podglad import zbuduj as _podglad
    open(f'{out}/podglad.html','w',encoding='utf-8').write(_podglad(OBIEKTY_Z_BAZY))
    n+=1
  except Exception as e:
    print('podglad pominiety:',e)
  # narzedzie robocze: wybor wariantow
  try:
    from wybor import zbuduj as _wybor
    open(f'{out}/wybor.html','w',encoding='utf-8').write(_wybor())
    n+=1
  except Exception as e:
    print('wybor pominiety:',e)
  # cztery uklady strony obiektu do wyboru
  if OBIEKTY_Z_BAZY:
    try:
      from uklady import WARIANTY, pasek, css_wariantow
      wz=[x for x in OBIEKTY_Z_BAZY if x['slug']=='dwor-lipowiec'] or OBIEKTY_Z_BAZY
      ob=wz[0]; poz=OBIEKTY_Z_BAZY.index(ob); ile=len(OBIEKTY_Z_BAZY)
      for k,nazwa,opisw in WARIANTY:
        zb,tr=p_obiekt_wariant(ob,poz,ile,k)
        html=strona('realizacje.html',f'Układ {k.upper()}: {nazwa} - Arcada Concept',
                    opisw,zb,tr+pasek(k),plik=f'uklad-{k}.html')
        html=html.replace('<style>','<style>'+css_wariantow(),1)
        html=html.replace('<body>',f'<body class="w-{k}">',1)
        open(f'{out}/uklad-{k}.html','w',encoding='utf-8').write(html); n+=1
    except Exception as e:
      print('uklady pominiete:',e)
  # mapa witryny
  import datetime as _dt
  dzis=_dt.date.today().isoformat()
  def _waga(fn):
    if fn=='index.html': return '1.0'
    if fn=='polityka-prywatnosci.html': return '0.2'
    return '0.8'
  adresy=[(DOMENA+fn,_waga(fn)) for fn,_,_,_ in PG]
  if OBIEKTY_Z_BAZY:
    adresy+= [(DOMENA+_plik_obiektu(o),'0.7') for o in OBIEKTY_Z_BAZY]
  try:
    import poradnik as _por
    adresy+= [(DOMENA+_por._plik(a),'0.7') for a in _por.ART]
  except Exception:
    pass
  mapa=('<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'  <url><loc>{u}</loc><lastmod>{dzis}</lastmod>'
                  f'<changefreq>monthly</changefreq><priority>{p}</priority></url>\n'
                  for u,p in adresy)
        + '</urlset>\n')
  open(f'{out}/sitemap.xml','w',encoding='utf-8').write(mapa); n+=1
  here=os.path.dirname(os.path.abspath(__file__))
  # kopiowanie plik po pliku: dawniej calosc szla tylko gdy katalogu nie bylo,
  # wiec nowy obrazek nigdy nie trafial na serwer po pierwszej budowie
  for k in ('img','fonts'):
    zrodlo=os.path.join(here,k)
    if not os.path.isdir(zrodlo): continue
    cel=os.path.join(out,k); os.makedirs(cel,exist_ok=True)
    for nazwa in os.listdir(zrodlo):
      z=os.path.join(zrodlo,nazwa); c=os.path.join(cel,nazwa)
      if not os.path.isfile(z): continue
      if (not os.path.exists(c)) or os.path.getmtime(z)>os.path.getmtime(c)+1:
        shutil.copy2(z,c)
  return n

if __name__=='__main__':
    print('zbudowano',zbuduj_pliki(),'plikow w',OUT)


# ================= portfolio budowane z bazy =================
def _tabela(o):
    w=[]
    for et,kl in (('Inwestor','inwestor'),('Tryb','tryb'),('Rejestr zabytków','rejestr'),
                  ('Pozwolenie konserwatorskie','pozwolenie'),('Nadzór','nadzor'),
                  ('Finansowanie','finansowanie')):
        if o.get(kl): w.append(f'<tr><td>{et}</td><td class="c">{o[kl]}</td></tr>')
    if o.get('wartosc') and o.get('pokaz_wartosc'):
        w.append(f'<tr><td>Wartość kontraktu</td><td class="c">{o["wartosc"]}</td></tr>')
    if not w: return ''
    return (f'<table style="margin-top:26px"><caption class="sr">Dane realizacji: {o["tytul"]}</caption>'
            f'<tbody>{"".join(w)}</tbody></table>')

def _galeria(o,wid=None,scisle=False):
    """Zdjęcia przypięte do wpisu. scisle=True - bez podmiany na nieprzypisane detale,
    żeby ciekawostka nie pokazywała cudzych zdjęć, gdy jeszcze nie ma własnych."""
    z=[x for x in o['zdjecia'] if x['wpis_id']==wid and x['rola'] in ('detal','rysunek','dokument')]
    if not z and not scisle:
        z=[x for x in o['zdjecia'] if x['wpis_id'] is None and x['rola'] in ('detal','rysunek','dokument')]
    if not z: return ''
    def _ar(x): return '4 / 3' if x['rola'] in ('rysunek','dokument') else '4 / 5'
    k=''.join(f'<figure><div style="aspect-ratio:{_ar(x)};overflow:hidden;background:{SZA}">'
              f'<img src="img/{x["plik"]}" alt="{x["alt"]}" loading="lazy" '
              f'style="object-position:{x["kadr"]}"></div>'
              f'<figcaption>{x["podpis"]}</figcaption></figure>' for x in z[:6])
    return f'<div class="g3{" ciek-g" if scisle else ""}" style="margin-top:20px">{k}</div>'

def _porownanie(o):
    p=[x for x in o['zdjecia'] if x['rola']=='przed']
    q=[x for x in o['zdjecia'] if x['rola']=='po']
    if not (p and q): return ''
    pion = 'aspect-ratio:3/4' if True else ''
    return (f'<div class="g2" style="margin-top:26px"><div><div class="ba">'
            f'<img src="img/{p[0]["plik"]}" alt="{p[0]["alt"] or "Stan przed remontem"}" loading="lazy">'
            f'<img class="po" src="img/{q[0]["plik"]}" alt="{q[0]["alt"] or "Stan po remoncie"}" loading="lazy">'
            f'<span class="et" style="left:10px">PRZED</span><span class="et" style="right:10px">PO</span>'
            f'<span class="ln"></span><span class="gl" aria-hidden="true">&#8596;</span>'
            f'<input type="range" min="0" max="100" value="50" aria-label="Porównanie przed i po, przesuń suwak">'
            f'</div><p class="cicha" style="margin-top:12px">Przesuń suwak, żeby porównać</p></div></div>')

def _zakres(ws):
    a,b=ws[0]['data'],ws[-1]['data']
    return a if a==b else f'{a} - {b}'

def _os(o):
    s=''
    bufor=[]                      # ciagly blok wpisow wlasnych -> jedna ramka
    def domknij():
        nonlocal s,bufor
        if not bufor: return
        tr=''.join(bufor)
        s+=(f'<div class="nasze"><span class="nasze-tag">Nasz remont · {_zakres(_bufdane)}</span>'
            f'{tr}</div>')
        bufor=[]
    _bufdane=[]
    for w in o['wpisy']:
        kl={'my':'my','pusty':'pusty','ciekawostka':'ciek'}.get(w['rodzaj'],'')
        opis=w['opis']
        dod=f'<span class="rece">{w["rece"]}</span>' if w['rece'] else ''
        if w['blok']=='lokalizacja' and o.get('adres'):
            dod=lokalizacja(o.get('lon'),o.get('lat'),o['tytul'],o['adres'],o.get('dojazd',''),
                            cel=o.get('cel_mapy') or None, epoka=o.get('epoka_mapy') or None)
        elif w['blok']=='tabela':  dod=_tabela(o)
        elif w['blok']=='porownanie': dod=_porownanie(o)+_galeria(o)
        elif w['blok']=='galeria': dod=_galeria(o,w['id'],scisle=(kl=='ciek'))
        kawalek=wpis(w['data'],w['tytul'],opis,kl,dod)
        if kl=='my':
            bufor.append(kawalek); _bufdane.append(w)
        elif kl=='ciek' and bufor:
            bufor.append(kawalek)          # ciekawostka nie rozbija ramki remontu
        else:
            domknij(); _bufdane=[]; s+=kawalek
    domknij()
    return s

ETYKIETY={'odebrana':'Odebrana','w toku':'W toku','w przygotowaniu':'W przygotowaniu'}

def _oklad(o):
    """Zdjecie na karte: najpierw 'po', potem cokolwiek."""
    z=o.get('zdjecia') or []
    for rola in ('po','detal','przed','rysunek'):
        for x in z:
            if x.get('rola')==rola: return x['plik']
    return z[0]['plik'] if z else None

def _plik_obiektu(o): return f"obiekt-{o['slug']}.html"

def _miejsce(o):
    a=(o.get('adres') or '').replace('<br>',', ')
    return a

def p_realizacje_z_bazy(obiekty):
    from mapa import mapka_zbiorcza
    pkt=[(float(o['lon']),float(o['lat']),o['tytul'],_plik_obiektu(o))
         for o in obiekty if o.get('lon') and o.get('lat')]
    mapa=(f'<section><div class="w"><div class="mapa-wszystko">'
          f'<div>{mapka_zbiorcza(pkt,560)}</div>'
          f'<div><span class="m">Gdzie pracujemy</span>'
          f'<p class="lead" style="margin-top:10px">Każdy punkt to jeden obiekt. '
          f'Kliknij, żeby przejść do jego historii.</p>'
          f'<ol class="spis">' +
          ''.join(f'<li><a href="{_plik_obiektu(o)}"><span class="nr">{i+1:02d}</span>'
                  f'<span><strong>{o["tytul"]}</strong>'
                  f'<span class="cicha">{_miejsce(o)}</span></span></a></li>'
                  for i,o in enumerate(obiekty))
          + f'</ol></div></div></div></section>') if pkt else ''

    def _nasz_zakres(o):
        w=[x for x in (o.get('wpisy') or []) if x.get('rodzaj')=='my']
        if not w: return ''
        p,k=w[0]['data'],w[-1]['data']
        return p if p==k else f'{p} - {k}'
    kar=''
    for i,o in enumerate(obiekty):
        f=_oklad(o)
        obraz=(f'<div class="poz-foto"><img src="img/{f}" alt="{o["tytul"]}" loading="lazy"></div>'
               if f else '<div class="poz-foto pusta"><span class="m">zdjęcia w przygotowaniu</span></div>')
        plak=('<span class="plakietka-demo">obiekt fikcyjny</span>' if o.get('demo') else '')
        lead=o.get('lead') or ''
        if len(lead)>190: lead=lead[:187].rsplit(' ',1)[0]+'…'
        mat=f'<p class="poz-mat">{o["material"]}</p>' if o.get('material') else ''
        zak=_nasz_zakres(o)
        kar+=(f'<a class="poz-ob" href="{_plik_obiektu(o)}">{obraz}'
              f'<div class="poz-tr"><h3>{o["tytul"]}</h3>'
              f'<p class="cicha">{lead}</p>{mat}{plak}'
              f'<span class="inl">Zobacz obiekt</span></div>'
              f'<div class="poz-meta"><span class="nr">{i+1:02d}</span>'
              f'<span class="st st-{o["status"].replace(" ","-")}">'
              f'{ETYKIETY.get(o["status"],o["status"])}</span>'
              + (f'<span class="zak">{zak}</span>' if zak else '')
              + '</div></a>')
    siatka=(f'<section class="szara"><div class="w"><div class="nag" style="margin-bottom:26px">'
            f'<h2>Obiekty</h2></div><div class="lista-ob">{kar}</div></div></section>'
            if kar else
            '<section><div class="w"><div class="nag"><h2>Portfolio w budowie</h2>'
            '<p class="lead">Obiekty pojawią się tu, gdy tylko zostaną wprowadzone.</p></div></div></section>')

    return (blok('Portfolio','Każdy obiekt opisujemy jego własną osią czasu',
                 'Budynek stoi dłużej niż my. Remont to jeden datowany punkt w jego życiu - '
                 'pokazujemy, co było przed nim, co zrobiliśmy i co zostaje po nas.',
                 cta=False,maly=True), mapa+siatka)

def _wpisow(n):
    if n==1: return '1 wpis'
    r=n%10; rr=n%100
    return f'{n} wpisy' if (2<=r<=4 and not 12<=rr<=14) else f'{n} wpisów'

def _rysunek(o):
    """Rysunek techniczny obiektu, jesli jest."""
    for x in (o.get('zdjecia') or []):
        if x.get('rola')=='rysunek': return x['plik'], (x.get('podpis') or 'Rysunek inwentaryzacyjny')
    return None,''

def _dokumenty(o):
    z=[x for x in (o.get('zdjecia') or []) if x.get('rola')=='dokument']
    if not z: return ''
    k=''.join(f'<figure><img src="img/{x["plik"]}" alt="{x["alt"]}" loading="lazy">'
              f'<figcaption>{x["podpis"]}</figcaption></figure>' for x in z[:4])
    return (f'<section class="ob-dok" id="dokumentacja"><h2>Dokumentacja</h2>'
            f'<p class="cicha">Co zostaje po odbiorze i czym można się posłużyć przy rozliczeniu.</p>'
            f'<div class="dok-siatka">{k}</div></section>')

def _nawiguj(o):
    if not (o.get('adres') and (o.get('cel_mapy') or (o.get('lat') and o.get('lon')))): return ''
    from urllib.parse import quote
    cel=o.get('cel_mapy')
    pkt=quote(cel) if cel else f'{o["lat"]}%2C{o["lon"]}'
    return (f'<a class="btn" style="min-height:42px;padding:0 16px;font-size:14px;margin-top:4px" '
            f'href="https://www.google.com/maps/dir/?api=1&destination={pkt}" '
            f'target="_blank" rel="noopener">Nawiguj</a>')

def _nasz_okres(o):
    w=[x for x in (o.get('wpisy') or []) if x.get('rodzaj')=='my']
    if not w: return ''
    p,k=w[0]['data'],w[-1]['data']
    return p if p==k else f'{p} - {k}'

def _galeria_obiektu(o):
    """Materialy obiektu tuz pod wstepem - dowod przed opowiescia.
    Zwraca (tresc do kolumny, lightbox na koniec strony)."""
    try:
        import galeria
        return galeria.sekcja(o)
    except Exception as e:
        print('galeria pominieta:', e)
        return '', ''

def p_obiekt(o,i,ile):
    rys,podp=_rysunek(o)
    f=_oklad(o)
    rysunek=(f'<figure class="ob-foto"><img src="img/{rys}" alt="{podp or o["tytul"]}">'
             f'<figcaption>{podp}</figcaption></figure>' if rys else '')
    pola=[('Status',ETYKIETY.get(o['status'],o['status'])),
          ('Okres prac',_nasz_okres(o)),
          ('Zakres',o.get('material') or ''),
          ('Gdzie',_miejsce(o)),
          ('Inwestor',o.get('inwestor') or ''),
          ('Tryb',o.get('tryb') or ''),
          ('Nadzór',o.get('nadzor') or ''),
          ('Rejestr zabytków',o.get('rejestr') or ''),
          ('Pozwolenie',o.get('pozwolenie') or ''),
          ('Finansowanie',o.get('finansowanie') or '')]
    if o.get('wartosc') and o.get('pokaz_wartosc'):
        pola.append(('Wartość kontraktu',o['wartosc']))
    fakty=''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in pola if v)
    plak=('<p class="plakietka-demo">wizualizacja poglądowa · obiekt fikcyjny</p>'
          if o.get('demo') else '')
    lead=f'<p class="lead">{o["lead"]}</p>' if o.get('lead') else ''
    n=len(o.get('wpisy') or [])
    hist=(f'<section class="ob-hist"><h2>Historia obiektu</h2>'
          f'<p class="cicha">Budynek stoi dłużej niż my. Nasz remont to jeden z datowanych '
          f'wpisów w jego życiorysie - {_wpisow(n)} od {o["wpisy"][0]["data"]}.</p>'
          f'<div class="os">{_os(o)}</div></section>') if n else ''
    gal,lb=_galeria_obiektu(o)
    dok='' if gal else _dokumenty(o)
    sek=(f'<section class="ob-sek"><div class="w">'
         f'<nav class="ob-okruchy" aria-label="Ścieżka">'
         f'<a class="inl" href="index.html">Start</a><span>/</span>'
         f'<a class="inl" href="realizacje.html">Realizacje</a><span>/</span>'
         f'<span class="m">{o["tytul"]}</span></nav>'
         f'<div class="ob-ukl">'
         f'<div class="ob-tresc">{lead}{plak}{rysunek}{gal}{hist}{dok}</div>'
         f'<aside class="ob-dane" aria-label="Dane realizacji">'
         f'<h2 class="dane-tyt">Dane realizacji</h2>'
         f'<dl>{fakty}</dl>{_nawiguj(o)}'
         f'<p class="dane-nr">{i+1:02d} z {ile:02d}</p></aside>'
         f'</div></div></section>')
    return (blok('Realizacja',o['tytul'],o.get('podtytul') or '',cta=False,maly=True,
                 obraz=f,podpis=''), sek+lb)

def p_obiekt_wariant(o,i,ile,w):
    """Ten sam obiekt w czterech układach - do wyboru."""
    rys,podp=_rysunek(o)
    f=_oklad(o)
    rysunek=(f'<figure class="ob-foto"><img src="img/{rys}" alt="{podp or o["tytul"]}">'
             f'<figcaption>{podp}</figcaption></figure>' if rys else '')
    pola=[('Status',ETYKIETY.get(o['status'],o['status'])),
          ('Okres prac',_nasz_okres(o)),('Zakres',o.get('material') or ''),
          ('Gdzie',_miejsce(o)),('Inwestor',o.get('inwestor') or ''),
          ('Tryb',o.get('tryb') or ''),('Nadzór',o.get('nadzor') or ''),
          ('Rejestr zabytków',o.get('rejestr') or ''),('Pozwolenie',o.get('pozwolenie') or ''),
          ('Finansowanie',o.get('finansowanie') or '')]
    fakty=''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in pola if v)
    plak=('<p class="plakietka-demo">wizualizacja poglądowa · obiekt fikcyjny</p>'
          if o.get('demo') else '')
    lead=f'<p class="lead">{o["lead"]}</p>' if o.get('lead') else ''
    n=len(o.get('wpisy') or [])
    hist=(f'<section class="ob-hist" id="historia"><h2>Historia obiektu</h2>'
          f'<p class="cicha">Budynek stoi dłużej niż my. Nasz remont to jeden z datowanych '
          f'wpisów w jego życiorysie - {_wpisow(n)} od {o["wpisy"][0]["data"]}.</p>'
          f'<div class="os">{_os(o)}</div></section>') if n else ''
    gal,lb=_galeria_obiektu(o)
    dok='' if gal else _dokumenty(o)
    okruchy=(f'<nav class="ob-okruchy" aria-label="Ścieżka">'
             f'<a class="inl" href="index.html">Start</a><span>/</span>'
             f'<a class="inl" href="realizacje.html">Realizacje</a><span>/</span>'
             f'<span class="m">{o["tytul"]}</span></nav>')
    dane=(f'<aside class="ob-dane" aria-label="Dane realizacji">'
          f'<h2 class="dane-tyt">Dane realizacji</h2><dl>{fakty}</dl>'
          f'{_nawiguj(o)}<p class="dane-nr">{i+1:02d} z {ile:02d}</p></aside>')

    if w=='b':
        sek=(f'<section class="ob-sek"><div class="w">{okruchy}'
             f'<div class="ob-ukl">{dane}'
             f'<div class="ob-tresc">{lead}{plak}{rysunek}{gal}{hist}{dok}</div>'
             f'</div></div></section>')
    elif w=='c':
        okl=(f'<figure class="okladka"><img src="img/{f}" alt="{o["tytul"]}"></figure>'
             if f else '')
        spis=('<nav class="ob-spis" aria-label="Na tej stronie">'
              '<a href="#historia">Historia obiektu</a>'
              + ('<a href="#dokumentacja">Dokumentacja</a>' if dok else '')
              + '<a href="realizacje.html">Wszystkie realizacje</a></nav>')
        sek=(f'<section class="ob-sek"><div class="w">{okruchy}{okl}'
             f'<div class="ob-ukl">{spis}'
             f'<div class="ob-tresc">{dane}{lead}{plak}{rysunek}{gal}{hist}{dok}</div>'
             f'</div></div></section>')
    elif w=='d':
        metr=(f'<div class="metryczka"><div class="mt-gl">Karta realizacji · '
              f'{i+1:02d} z {ile:02d}</div><dl>{fakty}</dl></div>')
        sek=(f'<section class="ob-sek"><div class="w">{okruchy}{metr}'
             f'<div class="ob-ukl"><div class="ob-tresc">{lead}{plak}{rysunek}{gal}{hist}{dok}'
             f'</div></div></div></section>')
    else:
        sek=(f'<section class="ob-sek"><div class="w">{okruchy}'
             f'<div class="ob-ukl"><div class="ob-tresc">{lead}{plak}{rysunek}{gal}{hist}{dok}</div>'
             f'{dane}</div></div></section>')
    return (blok('Realizacja',o['tytul'],o.get('podtytul') or '',cta=False,maly=True,
                 obraz=(None if w=='c' else f),podpis=''), sek+lb)

def _opis_obiektu(o):
    """Opis pod wyniki wyszukiwania: co, gdzie, w jakim zakresie - 110-158 znakow."""
    czesci=[]
    lead=(o.get('lead') or '').strip()
    if lead: czesci.append(lead.rstrip('.'))
    mat=o.get('material') or ''
    if mat: czesci.append(f'Zakres: {mat}')
    adres=(o.get('adres') or '').replace('<br>',', ')
    woj=''
    for cz in adres.split(','):
        if 'woj.' in cz: woj=cz.strip()
    if woj: czesci.append(woj)
    t='. '.join(czesci)+'.'
    t=t.replace('..','.')
    if len(t)>158:
        t=t[:155].rsplit(' ',1)[0]+'...'
    elif len(t)<110:
        t=(t+' Remont obiektu zabytkowego - Arcada Concept.')[:158]
    return t

def _dane_obiektu(o,plik):
    """JSON-LD: okruszki i sam obiekt - pod wyniki rozszerzone w Google."""
    import json
    adres=(o.get('adres') or '').replace('<br>',', ')
    miejsce={"@type":"Place","name":o['tytul'],
             "address":{"@type":"PostalAddress","addressLocality":adres,"addressCountry":"PL"}}
    if o.get('lat') and o.get('lon'):
        miejsce["geo"]={"@type":"GeoCoordinates","latitude":o['lat'],"longitude":o['lon']}
    proj={"@context":"https://schema.org","@type":"CreativeWork",
          "name":o['tytul'],"description":(o.get('lead') or '')[:300],
          "url":DOMENA+plik,
          "creator":{"@type":"Organization","name":"Arcada Concept sp. z o.o.",
                     "url":DOMENA,"areaServed":"PL"},
          "contentLocation":miejsce}
    if o.get('material'): proj["keywords"]=o['material']
    okr={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
         {"@type":"ListItem","position":1,"name":"Start","item":DOMENA+"index.html"},
         {"@type":"ListItem","position":2,"name":"Realizacje","item":DOMENA+"realizacje.html"},
         {"@type":"ListItem","position":3,"name":o['tytul'],"item":DOMENA+plik}]}
    return ('<script type="application/ld+json">'+json.dumps(proj,ensure_ascii=False)+'</script>'
            '<script type="application/ld+json">'+json.dumps(okr,ensure_ascii=False)+'</script>')
