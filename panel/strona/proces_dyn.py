# -*- coding: utf-8 -*-
"""Interaktywna mapa procesu. Wezly polaczone linia, klikniecie rozwija opis etapu.
Bez JavaScriptu widac wszystkie opisy naraz - tresc jest w HTML, wiec Google ja czyta."""
from b import ZIE, ZIED, KREM, INK, MUT, LIN, SZA
from proces import FAZY, _awaryjne


def css():
    return f"""
.mp{{margin:34px 0 0}}
.mp-fazy{{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:22px}}
.mp-fazy span{{font-size:13px;color:{MUT};display:inline-flex;align-items:center;gap:8px;
 border:1px solid {LIN};background:#fff;border-radius:999px;padding:6px 14px}}
.mp-fazy u{{width:10px;height:10px;border-radius:3px;display:inline-block;text-decoration:none}}
.mp-tor{{display:grid;grid-template-columns:repeat(4,1fr);gap:0 10px;position:relative}}
.mp-w{{position:relative;display:flex;flex-direction:column;align-items:center;gap:10px;
 padding:26px 6px 22px;background:none;border:0;cursor:pointer;font:inherit;color:{INK};
 text-align:center;border-radius:14px;transition:background .18s}}
.mp-w:hover{{background:rgba(31,92,74,.05)}}
.mp-w::before{{content:"";position:absolute;top:50px;left:-50%;width:100%;height:2px;
 background:{LIN};z-index:0}}
.mp-w:first-child::before,.mp-w.pierwszy-w-rzedzie::before{{display:none}}
.mp-w.zrobiony::before{{background:{ZIE}}}
.mp-k{{width:52px;height:52px;border-radius:50%;background:#fff;border:2px solid {LIN};
 color:{MUT};display:inline-flex;align-items:center;justify-content:center;position:relative;
 z-index:1;transition:background .2s,border-color .2s,color .2s,transform .2s}}
.mp-w:hover .mp-k{{border-color:{ZIE};color:{ZIE}}}
.mp-w[aria-selected="true"] .mp-k{{background:{ZIE};border-color:{ZIE};color:{KREM};
 transform:scale(1.12);box-shadow:0 8px 22px rgba(31,92,74,.26)}}
.mp-w.po[aria-selected="true"] .mp-k{{background:{ZIED};border-color:{ZIED}}}
.mp-n{{position:absolute;top:22px;right:calc(50% - 34px);width:21px;height:21px;border-radius:50%;
 background:{SZA};border:1px solid {LIN};font-size:11px;color:{MUT};z-index:2;
 display:inline-flex;align-items:center;justify-content:center;font-variant-numeric:tabular-nums}}
.mp-w[aria-selected="true"] .mp-n{{background:{KREM};border-color:{ZIE};color:{ZIED}}}
.mp-t{{font-size:13.5px;line-height:1.35;max-width:15ch}}
.mp-w[aria-selected="true"] .mp-t{{color:{ZIED};font-weight:500}}
.mp-panele{{margin-top:8px}}
.mp-p{{border:1px solid {LIN};border-radius:18px;background:#fff;padding:26px 28px;
 margin-top:14px}}
.mp-p h4{{font-size:19px;margin:0 0 4px}}
.mp-p .pod{{color:{ZIE};font-size:14.5px;margin:0 0 12px}}
.mp-p p.o{{margin:0;color:{MUT};max-width:62ch}}
.mp-p .meta{{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}}
.mp-p .meta span{{font-size:13px;border:1px solid {LIN};border-radius:999px;padding:5px 13px;
 color:{MUT};background:{SZA}}}
.mp-p .meta span b{{color:{INK};font-weight:500}}
.mp-p .skok{{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px}}
.mp-p .skok button{{font:inherit;font-size:13.5px;padding:8px 16px;border-radius:999px;
 cursor:pointer;border:1px solid {LIN};background:{SZA};color:{INK}}}
.mp-p .skok button:hover{{border-color:{ZIE};color:{ZIED}}}
.mp.gra .mp-p{{display:none}}
.mp.gra .mp-p.akt{{display:block;animation:mp-wej .3s ease-out}}
@keyframes mp-wej{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
.mp.gra .mp-w{{opacity:0;transform:translateY(10px)}}
.mp.gra.widac .mp-w{{opacity:1;transform:none;transition:opacity .4s ease-out,transform .4s ease-out}}
@media(prefers-reduced-motion:reduce){{
 .mp.gra .mp-w{{opacity:1;transform:none}}
 .mp.gra .mp-p.akt{{animation:none}}
}}
@media(max-width:860px){{
 .mp-tor{{grid-template-columns:repeat(2,1fr)}}
 .mp-t{{max-width:18ch}}
}}
@media(max-width:460px){{
 .mp-tor{{grid-template-columns:1fr;gap:0}}
 .mp-w{{flex-direction:row;gap:14px;text-align:left;padding:12px 10px;justify-content:flex-start}}
 .mp-w::before{{top:-8px;left:35px;width:2px;height:16px}}
 .mp-n{{position:static;flex:none}}
 .mp-t{{max-width:none;font-size:15px}}
 .mp-p{{padding:20px}}
}}
"""


SKRYPT = """<script>
(function(){
 var mp=document.querySelector('.mp'); if(!mp) return;
 mp.classList.add('gra');
 var wz=[].slice.call(mp.querySelectorAll('.mp-w')),
     pn=[].slice.call(mp.querySelectorAll('.mp-p'));
 var kol=function(){
  var sz=mp.querySelector('.mp-tor'), n=getComputedStyle(sz).gridTemplateColumns.split(' ').length;
  wz.forEach(function(w,i){ w.classList.toggle('pierwszy-w-rzedzie', i%n===0); });
 };
 var pokaz=function(i){
  wz.forEach(function(w,j){
   w.setAttribute('aria-selected', j===i?'true':'false');
   w.setAttribute('tabindex', j===i?'0':'-1');
   w.classList.toggle('zrobiony', j<=i);
  });
  pn.forEach(function(p,j){ p.classList.toggle('akt', j===i); });
 };
 wz.forEach(function(w,i){
  w.addEventListener('click', function(){ pokaz(i); });
  w.addEventListener('keydown', function(e){
   var k=e.key, c=null;
   if(k==='ArrowRight'||k==='ArrowDown') c=(i+1)%wz.length;
   else if(k==='ArrowLeft'||k==='ArrowUp') c=(i-1+wz.length)%wz.length;
   else if(k==='Home') c=0; else if(k==='End') c=wz.length-1;
   if(c!==null){ e.preventDefault(); pokaz(c); wz[c].focus(); }
  });
 });
 mp.addEventListener('click', function(e){
  var b=e.target.closest('[data-idz]'); if(!b) return;
  var c=parseInt(b.getAttribute('data-idz'),10);
  if(c>=0&&c<wz.length){ pokaz(c); wz[c].focus({preventScroll:true}); }
 });
 kol(); window.addEventListener('resize', kol); pokaz(0);
 if('IntersectionObserver' in window){
  var io=new IntersectionObserver(function(w){
   w.forEach(function(x){ if(x.isIntersecting){ mp.classList.add('widac'); io.disconnect(); } });
  },{threshold:.15});
  io.observe(mp);
  wz.forEach(function(w,i){ w.style.transitionDelay=(i*60)+'ms'; });
 } else { mp.classList.add('widac'); }
})();
</script>"""


def mapa(etapy=None, ikona=None):
    et = [e for e in (etapy or _awaryjne()) if e.get('widoczny', 1)]
    if len(et) < 2:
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

    wezly, panele = '', ''
    ile = len(upor)
    for i, e in enumerate(upor):
        po = ' po' if (e.get('faza') or 'realizacja') != 'przygotowanie' else ''
        wezly += (f'<button type="button" class="mp-w{po}" role="tab" aria-selected="false" '
                  f'aria-controls="mp-p{i}" id="mp-w{i}">'
                  f'<span class="mp-n">{i+1:02d}</span>'
                  f'<span class="mp-k">{ikona(e.get("ikona") or "dom", 24)}</span>'
                  f'<span class="mp-t">{e["tytul"]}</span></button>')
        meta = ''
        if e.get('czas'):
            meta += f'<span><b>Czas:</b> {e["czas"]}</span>'
        if e.get('kto'):
            meta += f'<span><b>Wy:</b> {e["kto"]}</span>'
        skok = ''
        if i > 0:
            skok += f'<button type="button" data-idz="{i-1}">&larr; {upor[i-1]["tytul"]}</button>'
        if i < ile - 1:
            skok += f'<button type="button" data-idz="{i+1}">{upor[i+1]["tytul"]} &rarr;</button>'
        pod = f'<p class="pod">{e["podtytul"]}</p>' if e.get('podtytul') else ''
        panele += (f'<div class="mp-p" id="mp-p{i}" role="tabpanel" aria-labelledby="mp-w{i}">'
                   f'<h4>{e["tytul"]}</h4>{pod}<p class="o">{e.get("opis","")}</p>'
                   + (f'<div class="meta">{meta}</div>' if meta else '')
                   + (f'<div class="skok">{skok}</div>' if skok else '')
                   + '</div>')

    leg = (f'<div class="mp-fazy"><span><u style="background:{ZIE}"></u>Przed umową</span>'
           f'<span><u style="background:{ZIED}"></u>Po umowie</span></div>')
    return (f'<div class="mp">{leg}<div class="mp-tor" role="tablist" '
            f'aria-label="Etapy procesu">{wezly}</div>'
            f'<div class="mp-panele">{panele}</div></div>' + SKRYPT)
