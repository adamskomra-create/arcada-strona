# -*- coding: utf-8 -*-
"""Strona do wyboru wariantow: uklady podstrony obiektu i propozycje podstrony Uslugi.
Narzedzie robocze - noindex, nie linkowane z serwisu. Podglady to zywe iframe'y,
wiec zawsze pokazuja aktualny stan plikow na serwerze."""
from b import ZIE, ZIED, KREM, INK, MUT, LIN, SZA

# ('plik', 'etykieta', 'nazwa', 'opis')
def _grupy():
    g = []
    try:
        from uklady import WARIANTY as WU
        g.append(('Układ podstrony obiektu',
                  'Ten sam obiekt i te same dane w czterech rozmieszczeniach. '
                  'Wybrany wariant wdrażam na wszystkie obiekty, reszta leci z serwera.',
                  'd',
                  [(f'uklad-{k}.html', k.upper(), n, o) for k, n, o in WU]))
    except Exception:
        pass
    try:
        from uslugi_w import WARIANTY as WS
        OPISY = {
            'a': 'Osiem usług jako kafle z ikonami, pogrupowane w trzy etapy. '
                 'Najbardziej zwarty, wszystko widać od razu.',
            'b': 'Usługi ułożone w ścieżkę od ekspertyzy do odbioru. '
                 'Pokazuje kolejność, w jakiej się po nie sięga.',
            'c': 'Zaczyna od czterech sytuacji klienta, dopiero pod nimi pełny zakres. '
                 'Klient znajduje siebie, zanim pozna nazwy usług.',
        }
        g.append(('Podstrona Usługi',
                  'Te same osiem usług i ten sam zestaw ikon. Różni się podanie.',
                  'c',
                  [(f'uslugi-{k}.html', k.upper(), n, OPISY.get(k, '')) for k, n in WS]))
    except Exception:
        pass
    return g


def zbuduj():
    sekcje = ''
    for tytul, wstep, typ, poz in _grupy():
        karty = ''
        for plik, etyk, nazwa, opis in poz:
            mój = ' moj' if etyk.lower() == typ else ''
            odznaka = '<span class="plakietka">mój typ</span>' if etyk.lower() == typ else ''
            karty += f"""
<article class="karta{mój}" data-plik="{plik}">
  <header>
    <h3><b>{etyk}</b> {nazwa}{odznaka}</h3>
    <p>{opis}</p>
  </header>
  <div class="ramka"><iframe src="{plik}" loading="lazy" title="{nazwa}"></iframe>
    <a class="plaszcz" href="{plik}" target="_blank" rel="noopener"></a></div>
  <footer>
    <a class="btn" href="{plik}" target="_blank" rel="noopener">Otwórz osobno</a>
    <button type="button" class="btn duzy" data-pelny="{plik}">Na cały ekran</button>
    <button type="button" class="btn wybierz" data-wybor="{etyk}" data-grupa="{tytul}">Wybieram ten</button>
  </footer>
</article>"""
        sekcje += f"""
<section class="grupa" data-grupa="{tytul}">
  <div class="naglowek"><h2>{tytul}</h2><p>{wstep}</p></div>
  <div class="siatka{" szerokie" if len(poz)==4 else ""}">{karty}</div>
</section>"""

    return f"""<!doctype html><html lang="pl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Wybór wariantów - Arcada Concept</title>
<style>
*{{box-sizing:border-box}}
body{{margin:0;background:{SZA};color:{INK};
 font:16px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif}}
a{{color:{ZIE}}}
.pas{{position:sticky;top:0;z-index:20;background:{INK};color:{KREM};
 padding:14px 24px;display:flex;align-items:center;gap:20px;flex-wrap:wrap}}
.pas h1{{font-size:17px;font-weight:600;margin:0;letter-spacing:.01em}}
.pas .info{{font-size:13px;color:#9fb3ab;margin-right:auto}}
.tryby{{display:flex;gap:6px}}
.tryby button{{font:inherit;font-size:13px;padding:6px 14px;border-radius:999px;cursor:pointer;
 border:1px solid #3c4a45;background:transparent;color:{KREM}}}
.tryby button.akt{{background:{KREM};color:{INK};border-color:{KREM}}}
main{{max-width:1280px;margin:0 auto;padding:36px 24px 80px}}
.grupa{{margin-bottom:64px}}
.naglowek{{max-width:640px;margin-bottom:26px}}
.naglowek h2{{font-size:24px;margin:0 0 8px;letter-spacing:-.01em}}
.naglowek p{{margin:0;color:{MUT};font-size:15px}}
.siatka{{display:grid;grid-template-columns:repeat(auto-fit,minmax(330px,1fr));gap:24px}}
.siatka.szerokie{{grid-template-columns:repeat(auto-fit,minmax(460px,1fr))}}
.siatka.szerokie .ramka{{height:380px}}
.karta{{background:#fff;border:1px solid {LIN};border-radius:18px;overflow:hidden;
 display:flex;flex-direction:column}}
.karta.moj{{border-color:{ZIE};box-shadow:0 0 0 1px {ZIE}}}
.karta.wybrany{{border-color:{ZIED};box-shadow:0 0 0 3px {ZIE}}}
.karta header{{padding:18px 20px 14px}}
.karta h3{{margin:0 0 6px;font-size:16px;font-weight:600;display:flex;align-items:center;gap:9px}}
.karta h3 b{{display:inline-flex;align-items:center;justify-content:center;width:26px;height:26px;
 border-radius:8px;background:{ZIE};color:#fff;font-size:13px;flex:0 0 auto}}
.plakietka{{margin-left:auto;font-size:11px;letter-spacing:.08em;text-transform:uppercase;
 color:{ZIE};border:1px solid {ZIE};border-radius:999px;padding:2px 9px;white-space:nowrap}}
.karta.wybrany .plakietka{{opacity:.35}}
.karta header p{{margin:0;font-size:14px;color:{MUT}}}
.ramka{{position:relative;overflow:hidden;background:{KREM};border-top:1px solid {LIN};
 border-bottom:1px solid {LIN};height:300px}}
.ramka iframe{{position:absolute;top:0;left:0;border:0;transform-origin:0 0;
 width:1280px;height:1100px}}
.plaszcz{{position:absolute;inset:0}}
.karta footer{{padding:14px 20px 18px;display:flex;gap:8px;flex-wrap:wrap}}
.btn{{font:inherit;font-size:13px;padding:8px 14px;border-radius:10px;cursor:pointer;
 border:1px solid {LIN};background:{SZA};color:{INK};text-decoration:none;line-height:1.3}}
.btn:hover{{border-color:{MUT}}}
.btn.wybierz{{margin-left:auto;background:{ZIE};border-color:{ZIE};color:#fff}}
.karta.wybrany .btn.wybierz{{background:{ZIED};border-color:{ZIED}}}
.karta.wybrany .btn.wybierz::after{{content:" ✓"}}
#pelny{{position:fixed;inset:0;z-index:50;background:#000;display:none}}
#pelny.on{{display:block}}
#pelny iframe{{width:100%;height:100%;border:0;background:#fff}}
#pelny .zamknij{{position:absolute;top:14px;right:18px;z-index:2;font:inherit;font-size:14px;
 padding:9px 18px;border-radius:999px;border:0;cursor:pointer;background:{KREM};color:{INK}}}
body.tryb-telefon .ramka{{height:600px;background:#2a302e}}
body.tryb-telefon .ramka iframe{{width:390px;height:844px}}
body.tryb-telefon .siatka{{grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}}
@media (max-width:640px){{
 main{{padding:24px 14px 60px}}
 .siatka{{grid-template-columns:1fr}}
 .btn.wybierz{{margin-left:0}}
}}
</style></head><body>
<div class="pas">
  <h1>Wybór wariantów</h1>
  <span class="info" id="stan">Podglądy są żywe - pokazują aktualny stan plików na serwerze.</span>
  <div class="tryby">
    <button type="button" data-tryb="laptop" class="akt">Laptop</button>
    <button type="button" data-tryb="telefon">Telefon</button>
  </div>
</div>
<main>{sekcje}</main>
<div id="pelny"><button type="button" class="zamknij">Zamknij</button><iframe title="Podgląd"></iframe></div>
<script>
(function(){{
  var skaluj=function(){{
    var tel=document.body.classList.contains('tryb-telefon');
    document.querySelectorAll('.ramka').forEach(function(r){{
      var f=r.querySelector('iframe'), w=tel?390:1280, h=tel?844:1100;
      var sz=r.clientWidth, s=Math.min(tel?1:99, sz/w);
      f.style.width=w+'px'; f.style.height=h+'px';
      f.style.transform='scale('+s+')';
      f.style.left=Math.round((sz-w*s)/2)+'px';
      f.style.marginLeft='0';
      r.style.height = tel ? Math.round(h*s)+'px' : '';
    }});
  }};
  window.addEventListener('resize',skaluj);
  document.querySelectorAll('.tryby button').forEach(function(b){{
    b.addEventListener('click',function(){{
      document.querySelectorAll('.tryby button').forEach(function(x){{x.classList.remove('akt')}});
      b.classList.add('akt');
      document.body.classList.toggle('tryb-telefon',b.dataset.tryb==='telefon');
      skaluj();
    }});
  }});
  var pelny=document.getElementById('pelny'), ramka=pelny.querySelector('iframe');
  document.querySelectorAll('[data-pelny]').forEach(function(b){{
    b.addEventListener('click',function(){{ramka.src=b.dataset.pelny;pelny.classList.add('on')}});
  }});
  pelny.querySelector('.zamknij').addEventListener('click',function(){{
    pelny.classList.remove('on');ramka.src='about:blank';
  }});
  document.addEventListener('keydown',function(e){{
    if(e.key==='Escape'&&pelny.classList.contains('on')){{
      pelny.classList.remove('on');ramka.src='about:blank';
    }}
  }});
  var KLUCZ='arcada-wybor';
  var czytaj=function(){{try{{return JSON.parse(localStorage.getItem(KLUCZ)||'{{}}')}}catch(e){{return {{}}}}}};
  var pisz=function(o){{try{{localStorage.setItem(KLUCZ,JSON.stringify(o))}}catch(e){{}}}};
  var odswiez=function(){{
    var w=czytaj(), opis=[];
    document.querySelectorAll('.grupa').forEach(function(g){{
      var nazwa=g.dataset.grupa, wyb=w[nazwa];
      g.querySelectorAll('.karta').forEach(function(k){{
        var e=k.querySelector('[data-wybor]').dataset.wybor;
        k.classList.toggle('wybrany',e===wyb);
      }});
      if(wyb) opis.push(nazwa+': '+wyb);
    }});
    document.getElementById('stan').textContent = opis.length
      ? 'Twój wybór - '+opis.join(' · ')+'. Napisz to Adamowi w rozmowie, zapis jest tylko w tej przeglądarce.'
      : 'Podglądy są żywe - pokazują aktualny stan plików na serwerze.';
  }};
  document.querySelectorAll('[data-wybor]').forEach(function(b){{
    b.addEventListener('click',function(){{
      var w=czytaj(), g=b.dataset.grupa;
      w[g] = (w[g]===b.dataset.wybor) ? null : b.dataset.wybor;
      pisz(w); odswiez();
    }});
  }});
  var start=function(){{skaluj();odswiez();}};
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',start);
  else start();
  setTimeout(skaluj,400);
}})();
</script>
</body></html>"""
