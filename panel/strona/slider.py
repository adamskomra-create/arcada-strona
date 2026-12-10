# -*- coding: utf-8 -*-
"""Slider na stronie glownej. Trzy, cztery plansze z roznych czesci serwisu.
Bez JavaScriptu zostaje przewijana poziomo tasma - tresc jest w HTML, wiec
Google czyta wszystkie plansze, nie tylko pierwsza."""
from b import ZIE, ZIED, KREM, INK, MUT, LIN, SZA


def css():
    return f"""
.sld{{position:relative;background:{ZIED};color:{KREM};overflow:hidden}}
.sld-tor{{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;
 scrollbar-width:none}}
.sld-tor::-webkit-scrollbar{{display:none}}
.sld-p{{flex:0 0 100%;scroll-snap-align:start;min-width:0}}
.sld-w{{max-width:1180px;margin:0 auto;padding:60px 28px 68px;display:grid;
 grid-template-columns:minmax(0,1fr) minmax(0,.86fr);gap:52px;align-items:center}}
.sld-tr>.m{{color:#9dbcb0;display:block;margin-bottom:14px}}
.sld-tr h2{{font-size:clamp(28px,3.4vw,42px);line-height:1.12;letter-spacing:-.015em;margin:0}}
.sld-tr p{{margin:16px 0 0;color:#cbdbd4;font-size:17px;max-width:46ch}}
.sld-tr .btn{{margin-top:28px;background:{KREM};color:{ZIED};border-color:{KREM}}}
.sld-tr .btn:hover{{background:#fff}}
.sld-ob{{display:flex;gap:18px;justify-content:center;align-items:flex-end}}
.sld-ob img{{display:block;max-width:100%;height:auto;border-radius:16px}}
.sld-foto img{{width:100%;aspect-ratio:4/3;object-fit:cover}}
.sld-ludzie{{display:grid;grid-template-columns:1fr 1fr;gap:16px;width:100%}}
.sld-ludzie figure{{margin:0;background:rgba(242,245,243,.07);border-radius:16px;padding:14px 14px 0;
 display:flex;flex-direction:column}}
.sld-ludzie img{{width:100%;height:auto;filter:brightness(0) invert(1);opacity:.93}}
.sld-proces{{width:100%}}
.sld-proces .proc-mapka{{grid-template-columns:repeat(2,1fr);gap:10px;margin:0}}
.sld-proces .proc-kaf{{background:rgba(242,245,243,.07);border-color:rgba(242,245,243,.18);color:{KREM};padding:13px 14px}}
.sld-proces .proc-kaf:hover{{border-color:{KREM};transform:none}}
.sld-proces .proc-kaf .ki,.sld-proces .proc-kaf.po .ki{{background:{KREM};color:{ZIED};width:30px;height:30px;border-radius:9px;box-shadow:none}}
.sld-proces .proc-kaf b{{font-size:13px}}
.sld-proces .proc-kaf i{{color:#9dbcb0}}
.sld-proces .proc-legenda{{display:none}}
.sld-ludzie figcaption{{padding:12px 2px 14px;font-size:14px;color:#cbdbd4;line-height:1.35}}
.sld-ludzie b{{display:block;color:{KREM};font-weight:500;font-size:15px}}
.sld-ster{{position:absolute;left:0;right:0;bottom:22px;display:flex;justify-content:center;
 align-items:center;gap:10px;pointer-events:none}}
.sld-ster>*{{pointer-events:auto}}
.sld-kropki{{display:flex;gap:8px}}
.sld-kropki button{{width:9px;height:9px;padding:0;border-radius:50%;cursor:pointer;
 border:1px solid rgba(242,245,243,.5);background:transparent}}
.sld-kropki button[aria-current="true"]{{background:{KREM};border-color:{KREM};width:26px;
 border-radius:999px}}
.sld-nav{{width:38px;height:38px;border-radius:50%;border:1px solid rgba(242,245,243,.3);
 background:rgba(10,20,16,.25);color:{KREM};cursor:pointer;font-size:15px;line-height:1;
 display:none;align-items:center;justify-content:center}}
.sld-nav:hover{{background:rgba(242,245,243,.18)}}
.sld.gra .sld-nav{{display:inline-flex}}
.sld.gra .sld-tor{{overflow:hidden}}
@media(max-width:900px){{
 .sld-w{{grid-template-columns:1fr;gap:30px;padding:44px 20px 64px}}
 .sld-ob{{order:-1}}
 .sld-tr p{{font-size:16px}}
}}
@media(max-width:480px){{
 .sld-ludzie{{gap:10px}} .sld-ludzie figure{{padding:10px 10px 0}}
 .sld-ludzie figcaption{{font-size:13px;padding:9px 2px 11px}}
}}
"""


SKRYPT = """<script>
(function(){
 var s=document.querySelector('.sld'); if(!s) return;
 var tor=s.querySelector('.sld-tor'), pl=[].slice.call(s.querySelectorAll('.sld-p'));
 if(pl.length<2) return;
 s.classList.add('gra');
 var kr=[].slice.call(s.querySelectorAll('.sld-kropki button')), i=0, stoj=false, t=null;
 var ruch=!window.matchMedia||!window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 var pokaz=function(n,gladko){
  i=(n+pl.length)%pl.length;
  tor.scrollTo({left:tor.clientWidth*i, behavior:(gladko&&ruch)?'smooth':'auto'});
  pl.forEach(function(p,j){ p.setAttribute('aria-hidden', j===i?'false':'true'); });
  kr.forEach(function(b,j){ b.setAttribute('aria-current', j===i?'true':'false'); });
 };
 var start=function(){ if(!ruch||stoj||t) return; t=setInterval(function(){ pokaz(i+1,true); },7000); };
 var stop=function(){ if(t){ clearInterval(t); t=null; } };
 kr.forEach(function(b,j){ b.addEventListener('click',function(){ stop(); pokaz(j,true); start(); }); });
 s.querySelector('.sld-poprz').addEventListener('click',function(){ stop(); pokaz(i-1,true); start(); });
 s.querySelector('.sld-nast').addEventListener('click',function(){ stop(); pokaz(i+1,true); start(); });
 s.addEventListener('mouseenter',function(){ stoj=true; stop(); });
 s.addEventListener('mouseleave',function(){ stoj=false; start(); });
 s.addEventListener('focusin',function(){ stoj=true; stop(); });
 s.addEventListener('focusout',function(){ if(!s.contains(document.activeElement)){ stoj=false; start(); } });
 document.addEventListener('visibilitychange',function(){ document.hidden?stop():start(); });
 window.addEventListener('resize',function(){ pokaz(i,false); });
 pokaz(0,false); start();
})();
</script>"""


def sekcja(slajdy):
    """slajdy: lista slownikow z kluczami oko, tytul, lead, obraz (HTML), cta=(adres, napis)."""
    slajdy = [s for s in slajdy if s]
    if not slajdy:
        return ''
    p = ''
    for n, s in enumerate(slajdy):
        a, nap = s['cta']
        p += (f'<div class="sld-p" role="group" aria-roledescription="plansza" '
              f'aria-label="{n+1} z {len(slajdy)}"><div class="sld-w">'
              f'<div class="sld-tr"><span class="m">{s["oko"]}</span><h2>{s["tytul"]}</h2>'
              f'<p>{s["lead"]}</p><p><a class="btn" href="{a}">{nap}</a></p></div>'
              f'<div class="sld-ob">{s["obraz"]}</div></div></div>')
    if len(slajdy) < 2:
        return f'<section class="sld"><div class="sld-tor">{p}</div></section>'
    kropki = ''.join(f'<button type="button" aria-label="Plansza {n+1}"'
                     f'{" aria-current=\"true\"" if n == 0 else ""}></button>'
                     for n in range(len(slajdy)))
    return (f'<section class="sld" aria-roledescription="karuzela" aria-label="Co robimy">'
            f'<div class="sld-tor">{p}</div>'
            f'<div class="sld-ster"><button type="button" class="sld-nav sld-poprz" '
            f'aria-label="Poprzednia plansza">&#8592;</button>'
            f'<div class="sld-kropki">{kropki}</div>'
            f'<button type="button" class="sld-nav sld-nast" '
            f'aria-label="Następna plansza">&#8594;</button></div></section>' + SKRYPT)
