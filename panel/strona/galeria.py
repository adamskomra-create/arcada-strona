# -*- coding: utf-8 -*-
"""Galeria obiektu: zdjecia, rysunki i dokumenty w jednym miejscu, z filtrem
i powiekszeniem. Bez JavaScriptu widac wszystko naraz - filtr tylko zawezza."""
from b import ZIE, ZIED, KREM, INK, MUT, LIN, SZA

# rola w bazie -> etykieta filtra, proporcja kafelka
ROLE = [
    ('przed',    'Przed remontem'),
    ('po',       'Po remoncie'),
    ('detal',    'Detale'),
    ('rysunek',  'Rysunki'),
    ('dokument', 'Dokumenty'),
]
# Jedna proporcja dla wszystkich kafelkow - siatka ma rowny rytm, mimo ze
# zdjecia z budowy sa poziome, a detale pionowe. Punkt kadru ustawia panel.
PROPORCJA = '4 / 3'
PROP = {k: PROPORCJA for k, _ in ROLE}
NAZWY = {k: n for k, n in ROLE}


def css():
    return f"""
.gal{{margin-top:28px}}
.gal-f{{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:22px}}
.gal-f button{{font:inherit;font-size:13.5px;padding:8px 16px;border-radius:999px;cursor:pointer;
 border:1px solid {LIN};background:#fff;color:{MUT};transition:all .16s}}
.gal-f button:hover{{border-color:{ZIE};color:{ZIED}}}
.gal-f button[aria-pressed="true"]{{background:{ZIE};border-color:{ZIE};color:{KREM}}}
.gal-f button i{{font-style:normal;opacity:.65;margin-left:6px;font-variant-numeric:tabular-nums}}
.gal-s{{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:16px}}
.gal-k{{margin:0;padding:0;border:0;background:none;cursor:zoom-in;text-align:left;
 border-radius:14px;overflow:hidden;border:1px solid {LIN};align-self:start;
 transition:border-color .16s,transform .16s}}
.gal-k:focus-visible{{outline:2px solid {ZIE};outline-offset:3px}}
.gal-k:hover{{border-color:{ZIE};transform:translateY(-2px)}}
.gal-k>span{{display:block;overflow:hidden;background:{SZA}}}
.gal-k img{{width:100%;height:100%;object-fit:cover;display:block}}
.gal-k[data-rola="rysunek"] img,.gal-k[data-rola="dokument"] img{{object-fit:contain;
 background:#fff;padding:8px}}
.gal-k figcaption{{display:block;padding:11px 14px 13px;font-size:13.5px;color:{MUT};
 line-height:1.4;background:#fff;font-family:inherit;letter-spacing:normal;text-transform:none;
 min-height:80px}}
.gal-k figcaption .txt{{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;
 overflow:hidden;min-height:2.8em}}
.gal-k .rola{{display:block;font-size:11px;letter-spacing:.09em;text-transform:uppercase;
 color:{ZIE};margin-bottom:4px}}
.gal-pusto{{color:{MUT};font-size:15px;margin:0}}
.ob-gal{{margin-top:46px}}
.ob-gal>h2{{font-size:24px;margin:0 0 6px}}
.ob-gal>p.cicha{{margin:0}}
.ob-gal .gal{{margin-top:22px}}
.gal-wiecej{{margin-top:18px}}
.gal-wiecej button{{font:inherit;font-size:14px;padding:10px 20px;border-radius:999px;
 cursor:pointer;border:1px solid {LIN};background:#fff;color:{INK}}}
.gal-wiecej button:hover{{border-color:{ZIE};color:{ZIED}}}
.gal-k[hidden]{{display:none}}
.gal-lb{{position:fixed;inset:0;z-index:80;background:rgba(10,14,12,.93);display:none;
 align-items:center;justify-content:center;padding:28px}}
.gal-lb.on{{display:flex}}
.gal-lb img{{max-width:min(1100px,92vw);max-height:76vh;object-fit:contain;border-radius:6px}}
.gal-lb figcaption{{color:{KREM};font-size:15px;margin-top:16px;max-width:62ch;text-align:center;
 font-family:inherit;letter-spacing:normal;text-transform:none}}
.gal-lb .licz{{color:rgba(242,245,243,.6);font-size:13px;margin-top:8px;text-align:center}}
.gal-lb figure{{margin:0;display:flex;flex-direction:column;align-items:center}}
.gal-lb button{{position:absolute;background:rgba(242,245,243,.14);border:0;color:{KREM};
 width:46px;height:46px;border-radius:50%;cursor:pointer;font-size:20px;line-height:1;
 display:inline-flex;align-items:center;justify-content:center}}
.gal-lb button:hover{{background:rgba(242,245,243,.26)}}
.gal-lb .zam{{top:22px;right:22px;font-size:17px}}
.gal-lb .poprz{{left:22px;top:50%;transform:translateY(-50%)}}
.gal-lb .nast{{right:22px;top:50%;transform:translateY(-50%)}}
@media(max-width:620px){{
 .gal-s{{grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}}
 .gal-lb{{padding:14px}}
 .gal-lb .poprz{{left:8px}} .gal-lb .nast{{right:8px}}
 .gal-lb img{{max-height:66vh}}
}}
"""


SKRYPT = """<script>
(function(){
 var g=document.querySelector('.gal'); if(!g) return;
 var kafle=[].slice.call(g.querySelectorAll('.gal-k')),
     filtry=[].slice.call(g.querySelectorAll('.gal-f button')),
     pusto=g.querySelector('.gal-pusto'),
     lb=document.querySelector('.gal-lb');
 var widoczne=kafle.slice(), biez=0, rola='*', rozwin=false;
 var wiecej=g.querySelector('.gal-wiecej'), PROG=8;
 var filtruj=function(r){
  if(r) rola=r;
  filtry.forEach(function(b){ b.setAttribute('aria-pressed', b.dataset.rola===rola?'true':'false'); });
  var pas=[];
  kafle.forEach(function(k){ if(rola==='*'||k.dataset.rola===rola) pas.push(k); });
  widoczne=[];
  kafle.forEach(function(k){ k.hidden=true; });
  pas.forEach(function(k,i){
   var ok = rozwin || i<PROG;
   k.hidden=!ok; if(ok) widoczne.push(k);
  });
  if(pusto) pusto.hidden = pas.length>0;
  if(wiecej){
   var ukryte = pas.length - widoczne.length;
   wiecej.hidden = ukryte<=0;
   if(ukryte>0) wiecej.querySelector('button').textContent='Pokaż wszystkie ('+pas.length+')';
  }
 };
 if(wiecej) wiecej.querySelector('button').addEventListener('click', function(){
  rozwin=true; filtruj(null);
 });
 filtry.forEach(function(b){ b.addEventListener('click', function(){ rozwin=false; filtruj(b.dataset.rola); }); });
 filtruj('*');
 if(!lb) return;
 var obraz=lb.querySelector('img'), podpis=lb.querySelector('figcaption'),
     licz=lb.querySelector('.licz');
 var pokaz=function(i){
  if(!widoczne.length) return;
  biez=(i+widoczne.length)%widoczne.length;
  var k=widoczne[biez], im=k.querySelector('img');
  obraz.src=im.getAttribute('data-duze')||im.src;
  obraz.alt=im.alt;
  podpis.textContent=k.getAttribute('data-podpis')||'';
  licz.textContent=(biez+1)+' z '+widoczne.length;
 };
 var otworz=function(k){ pokaz(widoczne.indexOf(k)); lb.classList.add('on');
  document.body.style.overflow='hidden'; lb.querySelector('.zam').focus(); };
 var zamknij=function(){ lb.classList.remove('on'); obraz.src=''; document.body.style.overflow=''; };
 kafle.forEach(function(k){
  k.addEventListener('click', function(){ otworz(k); });
  k.addEventListener('keydown', function(e){
   if(e.key==='Enter'||e.key===' '){ e.preventDefault(); otworz(k); }
  });
 });
 lb.querySelector('.zam').addEventListener('click', zamknij);
 lb.querySelector('.poprz').addEventListener('click', function(){ pokaz(biez-1); });
 lb.querySelector('.nast').addEventListener('click', function(){ pokaz(biez+1); });
 lb.addEventListener('click', function(e){ if(e.target===lb) zamknij(); });
 document.addEventListener('keydown', function(e){
  if(!lb.classList.contains('on')) return;
  if(e.key==='Escape') zamknij();
  else if(e.key==='ArrowRight') pokaz(biez+1);
  else if(e.key==='ArrowLeft') pokaz(biez-1);
 });
})();
</script>"""


def sekcja(obiekt, tytul='Zdjęcia, rysunki i dokumenty', osadzona=True,
           podtytul='Przed i po, detale, rysunki i dokumenty z tej realizacji.'):
    """Wszystkie materialy obiektu w jednej siatce, z filtrem po rodzaju.
    Zwraca (tresc, lightbox+skrypt) - lightbox doklejamy na koncu strony,
    zeby position:fixed nie wpadl w przeksztalcony kontener."""
    z = [x for x in obiekt.get('zdjecia', []) if x['rola'] in PROP]
    if len(z) < 2:
        return '', ''
    z = sorted(z, key=lambda x: ([k for k, _ in ROLE].index(x['rola']),
                                 x.get('kolejnosc', 0), x['id']))
    ile = {}
    for x in z:
        ile[x['rola']] = ile.get(x['rola'], 0) + 1

    f = [f'<button type="button" data-rola="*" aria-pressed="true">Wszystko'
         f'<i>{len(z)}</i></button>']
    for k, n in ROLE:
        if ile.get(k):
            f.append(f'<button type="button" data-rola="{k}" aria-pressed="false">{n}'
                     f'<i>{ile[k]}</i></button>')
    filtry = f'<div class="gal-f">{"".join(f)}</div>' if len(f) > 2 else ''

    kafle = ''
    for x in z:
        podpis = x['podpis'] or x['alt'] or NAZWY.get(x['rola'], '')
        kafle += (f'<figure class="gal-k" data-rola="{x["rola"]}" data-podpis="{podpis}" '
                  f'tabindex="0" role="button" aria-label="Powiększ: {podpis}">'
                  f'<span style="aspect-ratio:{PROP[x["rola"]]}">'
                  f'<img src="img/{x["plik"]}" alt="{x["alt"]}" loading="lazy" '
                  f'style="object-position:{x["kadr"]}"></span>'
                  f'<figcaption><span class="rola">{NAZWY.get(x["rola"], "")}</span>'
                  f'<span class="txt">{podpis}</span></figcaption></figure>')

    lb = ('<div class="gal-lb" role="dialog" aria-modal="true" aria-label="Powiększone zdjęcie">'
          '<button type="button" class="zam" aria-label="Zamknij">&#10005;</button>'
          '<button type="button" class="poprz" aria-label="Poprzednie">&#8592;</button>'
          '<button type="button" class="nast" aria-label="Następne">&#8594;</button>'
          '<figure><img src="" alt=""><figcaption></figcaption>'
          '<p class="licz"></p></figure></div>')

    wiecej = ('<div class="gal-wiecej" hidden><button type="button">Pokaż wszystkie</button></div>'
              if len(z) > 8 else '')
    srodek = (f'<div class="gal">{filtry}<div class="gal-s">{kafle}</div>'
              f'<p class="gal-pusto" hidden>Brak materiałów w tej kategorii.</p>{wiecej}</div>')
    if osadzona:
        tresc = (f'<section class="ob-gal" id="materialy"><h2>{tytul}</h2>'
                 f'<p class="cicha">{podtytul}</p>{srodek}</section>')
    else:
        tresc = (f'<section class="szara"><div class="w">'
                 f'<div class="nag"><span class="m">Materiały</span><h2>{tytul}</h2>'
                 f'<p class="lead">{podtytul}</p></div>{srodek}</div></section>')
    return tresc, lb + SKRYPT
