# -*- coding: utf-8 -*-
"""Mapa procesu: od zgloszenia do odbioru. Etapy pochodza z bazy (tabela `etap`),
wiec Hubert poprawia je w panelu bez dotykania kodu. Gdy bazy nie ma, zostaje
awaryjna lista z dane.KROKI, zeby strona zbudowala sie zawsze."""
from b import ZIE, ZIED, KREM, INK, MUT, LIN, SZA
from dane import KROKI

FAZY = [('przygotowanie', 'Przed umową', 'Do tego miejsca nic nie podpisujecie.'),
        ('realizacja', 'Po umowie', 'Od projektu po odbiór i rozliczenie dotacji.')]


def _awaryjne():
    """Gdy panel nie poda etapow - stare piec krokow, zeby nie bylo pustki."""
    return [{'tytul': t, 'podtytul': '', 'opis': d, 'ikona': 'dom',
             'faza': 'realizacja', 'kto': '', 'czas': ''} for t, d in KROKI]


def css():
    return f"""
.proc{{list-style:none;margin:34px 0 0;padding:0;position:relative}}
.proc-faza{{margin:40px 0 20px;display:flex;align-items:baseline;gap:14px;flex-wrap:wrap}}
.proc-faza:first-child{{margin-top:0}}
.proc-faza h3{{font-size:19px;margin:0}}
.proc-faza p{{margin:0;color:{MUT};font-size:14.5px}}
.proc-et{{display:grid;grid-template-columns:62px 1fr;gap:22px;position:relative;
 padding:0 0 30px}}
.proc-et:last-child{{padding-bottom:0}}
.proc-et::before{{content:"";position:absolute;left:30px;top:62px;bottom:0;width:2px;
 background:{LIN}}}
.proc-et:last-child::before{{display:none}}
.proc-ik{{width:60px;height:60px;border-radius:16px;background:{ZIE};color:{KREM};
 display:inline-flex;align-items:center;justify-content:center;position:relative;z-index:1;
 box-shadow:0 6px 18px rgba(31,92,74,.2)}}
.proc-nr{{position:absolute;top:-7px;right:-7px;width:24px;height:24px;border-radius:50%;
 background:{KREM};color:{ZIED};border:2px solid {ZIE};font-size:12px;font-weight:600;
 display:inline-flex;align-items:center;justify-content:center}}
.proc-tr{{padding-top:3px;min-width:0}}
.proc-tr h4{{font-size:17.5px;margin:0 0 3px}}
.proc-pod{{color:{ZIE};font-size:14px;letter-spacing:.02em;margin:0 0 9px}}
.proc-tr p.o{{margin:0;color:{MUT};max-width:56ch}}
.proc-meta{{display:flex;gap:10px;flex-wrap:wrap;margin-top:13px}}
.proc-meta span{{font-size:13px;border:1px solid {LIN};border-radius:999px;padding:5px 13px;
 color:{MUT};background:{SZA}}}
.proc-meta span b{{color:{INK};font-weight:500}}
.proc-mapka{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:30px 0 8px}}
.proc-kaf{{display:flex;flex-direction:column;gap:10px;padding:16px 16px 18px;border-radius:14px;
 border:1px solid {LIN};background:#fff;text-decoration:none;color:{INK};position:relative;
 min-height:0;transition:border-color .18s,transform .18s}}
.proc-kaf:hover{{border-color:{ZIE};transform:translateY(-2px)}}
.proc-kaf .ki{{width:38px;height:38px;border-radius:11px;background:{ZIE};color:{KREM};
 display:inline-flex;align-items:center;justify-content:center;flex:none}}
.proc-kaf.po .ki{{background:{ZIED}}}
.proc-kaf b{{font-size:14.5px;font-weight:500;line-height:1.3}}
.proc-kaf i{{position:absolute;top:12px;right:14px;font-style:normal;font-size:12px;
 color:{MUT};font-variant-numeric:tabular-nums}}
.proc-legenda{{display:flex;gap:18px;flex-wrap:wrap;margin-top:14px;font-size:13.5px;color:{MUT}}}
.proc-legenda span{{display:inline-flex;align-items:center;gap:8px}}
.proc-legenda u{{width:11px;height:11px;border-radius:4px;display:inline-block;text-decoration:none}}
.proc-et{{scroll-margin-top:90px}}
@media(max-width:760px){{.proc-mapka{{grid-template-columns:repeat(2,1fr);gap:10px}}
 .proc-kaf{{padding:14px}} .proc-kaf .ki{{width:34px;height:34px;border-radius:10px}}
 .proc-kaf b{{font-size:13.5px}}}}
@media(max-width:620px){{
 .proc-et{{grid-template-columns:48px 1fr;gap:16px}}
 .proc-et::before{{left:23px;top:50px}}
 .proc-ik{{width:46px;height:46px;border-radius:13px}}
 .proc-nr{{width:21px;height:21px;font-size:11px;top:-6px;right:-6px}}
 .proc-tr h4{{font-size:16.5px}}
}}
"""


def sekcja(etapy=None, ikona=None):
    """etapy - lista slownikow z panelu. ikona - funkcja rysujaca svg po nazwie."""
    et = [e for e in (etapy or _awaryjne()) if e.get('widoczny', 1)]
    if not et:
        return ''
    if ikona is None:
        try:
            from uslugi_w import ikona as _ik
            ikona = _ik
        except Exception:
            ikona = lambda k, rozm=24, grubosc=2.1: ''

    poz = 0
    w = ''
    for kod, nazwa, wstep in FAZY:
        grupa = [e for e in et if (e.get('faza') or 'realizacja') == kod]
        if not grupa:
            continue
        w += f'<li class="proc-faza"><h3>{nazwa}</h3><p>{wstep}</p></li>'
        for e in grupa:
            poz += 1
            meta = ''
            if e.get('czas'):
                meta += f'<span><b>Czas:</b> {e["czas"]}</span>'
            if e.get('kto'):
                meta += f'<span><b>Wy:</b> {e["kto"]}</span>'
            pod = f'<p class="proc-pod">{e["podtytul"]}</p>' if e.get('podtytul') else ''
            w += (f'<li class="proc-et" id="etap-{poz}"><span class="proc-ik">{ikona(e.get("ikona") or "dom", 28)}'
                  f'<span class="proc-nr">{poz}</span></span>'
                  f'<div class="proc-tr"><h4>{e["tytul"]}</h4>{pod}'
                  f'<p class="o">{e.get("opis","")}</p>'
                  + (f'<div class="proc-meta">{meta}</div>' if meta else '')
                  + '</div></li>')
    # etapy bez znanej fazy - doklejone na koncu, zeby nic nie zniknelo
    reszta = [e for e in et if (e.get('faza') or 'realizacja') not in dict((k, n) for k, n, _ in FAZY)]
    for e in reszta:
        poz += 1
        w += (f'<li class="proc-et"><span class="proc-ik">{ikona(e.get("ikona") or "dom", 28)}'
              f'<span class="proc-nr">{poz}</span></span>'
              f'<div class="proc-tr"><h4>{e["tytul"]}</h4>'
              f'<p class="o">{e.get("opis","")}</p></div></li>')
    return w


def mapka(etapy=None, ikona=None):
    """Skrot calego procesu w kafelkach. Klikniecie skacze do opisu etapu nizej."""
    et = [e for e in (etapy or _awaryjne()) if e.get('widoczny', 1)]
    if len(et) < 3:
        return ''
    if ikona is None:
        try:
            from uslugi_w import ikona as _ik
            ikona = _ik
        except Exception:
            return ''
    znane = [k for k, _, _ in FAZY]
    upor = [e for k, _, _ in FAZY for e in et if (e.get('faza') or 'realizacja') == k]
    upor += [e for e in et if (e.get('faza') or 'realizacja') not in znane]
    kafle = ''
    for i, e in enumerate(upor, 1):
        po = ' po' if (e.get('faza') or 'realizacja') != 'przygotowanie' else ''
        kafle += (f'<a class="proc-kaf{po}" href="#etap-{i}"><i>{i:02d}</i>'
                  f'<span class="ki">{ikona(e.get("ikona") or "dom", 21)}</span>'
                  f'<b>{e["tytul"]}</b></a>')
    leg = (f'<div class="proc-legenda"><span><u style="background:{ZIE}"></u>Przed umową</span>'
           f'<span><u style="background:{ZIED}"></u>Po umowie</span></div>')
    return f'<div class="proc-mapka">{kafle}</div>{leg}'
