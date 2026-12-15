# -*- coding: utf-8 -*-
import os
from dane import *
ZIE='#1F5C4A';ZIED='#17493A';ZIEG='#143F33';KREM='#F2F5F3';INK='#15181A';MUT='#60666A';LIN='#E6E9E7';SZA='#F6F8F7'
DAS=[400,"62 7 300","30 6 90 6 300","120 7 300","48 6 70 6 300"]
def mark(c,w=4.6,style='',cls=''):
    p=''.join(f'<path d="M{60-r},112 V62 A{r},{r} 0 0 1 {60+r},62 V112" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="{DAS[i]}"/>' for i,r in enumerate((10,19,28,37,46)))
    return f'<svg class="{cls}" viewBox="11 13 98 102" aria-hidden="true" style="{style}">{p}</svg>'
def logo(h=30,c=ZIE,sub='#3F7A66'):
    return ('<span style="display:inline-flex;align-items:center;gap:10px">'
      +mark(c,4.8,f'height:{h}px;width:auto;flex:none')
      +'<span style="display:flex;flex-direction:column;line-height:1;gap:3px">'
      +f'<span style="font-size:{round(h*.54)}px;font-weight:500;letter-spacing:.2em;color:{c}">ARCADA</span>'
      +f'<span style="font-size:{round(h*.29)}px;letter-spacing:.33em;color:{sub}">CONCEPT</span></span></span>')
def face(fam,pkg,w):
    return (f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:swap;src:url('fonts/{pkg}-latin-ext-{w}-normal.woff2') format('woff2')}}"
            f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:swap;src:url('fonts/{pkg}-latin-{w}-normal.woff2') format('woff2');unicode-range:U+0000-00FF}}")
F=''.join([face('AR','archivo',w) for w in (400,500,700)]+[face('PM','ibm-plex-mono',w) for w in (400,500)])

STRONY=[('Start','index.html'),('Realizacje','realizacje.html'),('Usługi','uslugi.html'),
        ('Jak pracujemy','proces.html'),
        ('Dofinansowania','dofinansowania.html'),('Poradnik','poradnik.html'),
        ('Architekci','zespol.html'),('Kontakt','kontakt.html')]

CSS=F+f"""
@view-transition{{navigation:auto}}
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth}}
body{{margin:0;background:#fff;color:{INK};font-family:'AR',system-ui,sans-serif;font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased}}
img{{display:block;width:100%;height:100%;object-fit:cover}}
h1,h2,h3,p,ul,ol,dl,dd,figure{{margin:0}}ul,ol{{padding:0;list-style:none}}
a{{color:inherit;text-decoration:none}}button,input,select,textarea{{font:inherit;color:inherit}}
.sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}
.skip{{position:absolute;left:-9999px;top:0;background:{ZIE};color:#fff;padding:12px 18px;z-index:100}}
.skip:focus{{left:0}}
.w{{max-width:1240px;margin:0 auto;padding:0 40px}}
.m{{font-family:'PM';font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:{MUT}}}

/* --- menu --- */
header{{position:sticky;top:0;z-index:40;background:#fff;border-bottom:1px solid {LIN}}}
.hin{{display:flex;align-items:center;justify-content:space-between;gap:26px;padding:15px 0}}
nav.gl{{display:flex;gap:2px}}
nav.gl a{{font-size:14.5px;color:{MUT};min-height:44px;display:inline-flex;align-items:center;padding:0 13px;position:relative}}
nav.gl a:hover{{color:{ZIE}}}
nav.gl a[aria-current]{{color:{ZIE};font-weight:500}}
nav.gl a[aria-current]::after{{content:'';position:absolute;left:13px;right:13px;bottom:8px;height:2px;background:{ZIE}}}
.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 22px;background:{ZIE};color:#fff;font-size:15px;font-weight:500}}
.btn:hover{{background:{ZIED}}}
.btn.jasny{{background:{KREM};color:{ZIEG}}}
.btn.obr{{background:transparent;color:{KREM};border:1px solid rgba(242,245,243,.45)}}
.btn.obr:hover{{background:rgba(242,245,243,.1)}}
.burger{{display:none;align-items:center;justify-content:center;width:46px;height:46px;border:1px solid {LIN};background:#fff;cursor:pointer}}
#mn{{display:none}}#mn.open{{display:block;padding-bottom:12px}}
#mn a{{display:flex;align-items:center;min-height:50px;border-top:1px solid {LIN};font-size:16px}}
#mn a[aria-current]{{color:{ZIE};font-weight:500}}
a:focus-visible,button:focus-visible,input:focus-visible,textarea:focus-visible,select:focus-visible,summary:focus-visible{{outline:2px solid {ZIE};outline-offset:3px}}

/* --- zielony blok pod menu --- */
.zb{{background:{ZIEG};color:{KREM};position:relative;overflow:hidden;view-transition-name:zb}}
.zb .w{{position:relative;z-index:1}}
.zb .in{{padding:92px 0 104px;max-width:30em}}
.zb.maly{{min-height:324px;display:flex;align-items:center}}
.zb.maly > .w{{width:100%}}
.zb.maly .in{{padding:52px 0 56px;max-width:34em}}
.zb .m{{color:rgba(242,245,243,.72)}}
.zb h1{{font-size:clamp(36px,5vw,66px);font-weight:400;letter-spacing:-.035em;line-height:1.04;margin-top:18px}}
.zb.maly h1{{font-size:clamp(28px,3.4vw,42px)}}
.zb p{{font-size:17px;color:rgba(242,245,243,.84);margin-top:20px;max-width:34em}}
.zb .cta{{display:flex;gap:12px;flex-wrap:wrap;margin-top:32px}}
.zb .znak{{position:absolute;right:-90px;top:-60px;width:560px;height:auto;pointer-events:none;z-index:0}}

/* --- biel i szarosci --- */
main section{{padding:84px 0}}
main section+section{{border-top:1px solid {LIN}}}
section.szara{{background:{SZA}}}
h2{{font-size:clamp(23px,2.5vw,31px);font-weight:400;letter-spacing:-.025em;line-height:1.2}}
h3{{font-size:17px;font-weight:500}}
.lead{{font-size:17px;color:{MUT};max-width:36em;margin-top:12px}}
.nag{{display:flex;flex-direction:column;gap:8px;max-width:38em}}
.g3{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:38px}}
.g2{{display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:38px;align-items:start}}
.kar{{border:1px solid {LIN};background:#fff;padding:26px;display:flex;flex-direction:column;gap:8px;min-height:100%}}
a.kar:hover{{border-color:{ZIE}}}
.kar .nr{{font-family:'PM';font-size:11px;letter-spacing:.16em;color:{ZIE}}}
.kar p{{font-size:14.5px;color:{MUT};line-height:1.55}}
.kar .wiec{{margin-top:auto;padding-top:14px;font-size:14.5px;color:{ZIE};text-decoration:underline;text-underline-offset:4px}}
.cicha{{color:{MUT};font-size:14.5px}}
table{{width:100%;border-collapse:collapse;font-size:14.5px;margin-top:30px}}
th{{text-align:left;font-family:'PM';font-size:11px;letter-spacing:.13em;text-transform:uppercase;font-weight:400;color:{MUT};padding:0 14px 12px 0}}
td{{border-top:1px solid {LIN};padding:16px 14px 16px 0;vertical-align:top}}
td:first-child{{font-weight:500;width:32%}}
td.c{{color:{MUT}}}
.boks{{background:#fff;border:1px solid {LIN};padding:26px}}
.boks ul{{display:grid;gap:10px;margin-top:14px;font-size:14.5px;color:{MUT}}}
.boks li::before{{content:'';display:inline-block;width:13px;height:1px;background:{ZIE};vertical-align:middle;margin-right:10px}}
figure figcaption{{font-family:'PM';font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;color:{MUT};margin-top:10px}}
.ba{{position:relative;aspect-ratio:3/4;overflow:hidden;background:{SZA}}}
.ba img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.ba .po{{clip-path:inset(0 0 0 var(--p,50%))}}
.ba .ln{{position:absolute;top:0;bottom:0;left:var(--p,50%);width:2px;margin-left:-1px;background:#fff;box-shadow:0 0 0 1px rgba(0,0,0,.22);pointer-events:none}}
.ba .gl{{position:absolute;top:50%;left:var(--p,50%);width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;pointer-events:none;box-shadow:0 1px 6px rgba(0,0,0,.28);color:{INK}}}
.ba input{{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:ew-resize}}
.ba .et{{position:absolute;top:10px;background:rgba(21,24,26,.76);color:#fff;font-family:'PM';font-size:10px;letter-spacing:.1em;padding:5px 9px}}
form{{display:grid;gap:16px;max-width:30em}}
label{{display:flex;flex-direction:column;gap:7px;font-size:13px;color:{MUT}}}
input,textarea,select{{font-size:15px;padding:13px 14px;min-height:46px;border:1px solid {LIN};background:#fff}}
textarea{{min-height:120px;resize:vertical}}
.zle{{outline:2px solid #B4342A;outline-offset:1px}}
.blad{{color:#B4342A;font-size:14px}}
a.inl{{display:inline-flex;align-items:center;min-height:44px;color:{ZIE};text-decoration:underline;text-underline-offset:3px}}
.rece{{display:block;margin-top:10px;font-family:'PM';font-size:11px;letter-spacing:.13em;
 text-transform:uppercase;color:{MUT}}}
.wpis.my .rece{{color:{ZIE}}}
/* --- info o nowej wersji strony --- */
.nowa-wersja{{position:fixed;left:18px;bottom:18px;z-index:75;background:{ZIED};color:{KREM};
 border-radius:12px;padding:12px 18px;font-size:13.5px;box-shadow:0 8px 24px rgba(18,22,21,.22);
 display:none}}
.nowa-wersja.jest{{display:block}}
/* --- podglad urzadzen: przycisk i okno, narzedzie robocze --- */
.pg-start{{position:fixed;right:18px;bottom:18px;z-index:70;display:flex;align-items:center;gap:9px;
 background:{ZIED};color:{KREM};border:0;border-radius:999px;padding:11px 18px;cursor:pointer;
 font:inherit;font-size:13.5px;box-shadow:0 8px 24px rgba(18,22,21,.22)}}
.pg-start:hover{{background:{ZIE}}}
.pg-start svg{{display:block}}
.pg-okno{{position:fixed;inset:0;z-index:80;background:rgba(18,22,21,.62);
 display:none;flex-direction:column;backdrop-filter:blur(2px)}}
.pg-okno[open],.pg-okno.widok{{display:flex}}
.pg-pas{{flex:0 0 auto;background:{ZIED};color:{KREM};display:flex;align-items:center;gap:14px;
 padding:10px 18px;flex-wrap:wrap}}
.pg-pas .et{{font-family:'PM';font-size:11px;letter-spacing:.14em;text-transform:uppercase;opacity:.7}}
.pg-pas .gr{{display:flex;gap:4px;background:rgba(242,245,243,.09);padding:3px;border-radius:10px}}
.pg-pas .gr button{{font:inherit;font-size:13px;padding:6px 13px;border:0;border-radius:7px;
 cursor:pointer;background:transparent;color:rgba(242,245,243,.85)}}
.pg-pas .gr button:hover{{color:{KREM}}}
.pg-pas .gr button.akt{{background:{KREM};color:{ZIED};font-weight:500}}
.pg-pas .pom{{font:inherit;font-size:12.5px;padding:7px 13px;border-radius:8px;cursor:pointer;
 border:1px solid rgba(242,245,243,.3);background:transparent;color:{KREM}}}
.pg-pas .pom[disabled]{{opacity:.35;cursor:default}}
.pg-pas .miara{{font-size:12.5px;opacity:.75;font-variant-numeric:tabular-nums}}
.pg-pas .zamk{{margin-left:auto;font:inherit;font-size:20px;line-height:1;padding:4px 11px 7px;
 border-radius:8px;border:0;background:transparent;color:{KREM};cursor:pointer}}
.pg-pas .zamk:hover{{background:rgba(242,245,243,.14)}}
.pg-scena{{flex:1 1 auto;overflow:auto;display:flex;align-items:flex-start;justify-content:center;padding:24px}}
.pg-ramka{{background:#fff;border-radius:20px;overflow:hidden;flex:0 0 auto;
 box-shadow:0 20px 56px rgba(0,0,0,.4)}}
.pg-ramka iframe{{display:block;border:0;width:100%;height:100%;background:#fff}}
body.pg-stop{{overflow:hidden}}
body.bez-podgladu .pg-start{{display:none}}
@media print{{.pg-start,.pg-okno{{display:none!important}}}}
/* --- portret: rysunek przenika zdjęcie tylko pod kursorem --- */
@property --ps{{syntax:'<number>';inherits:true;initial-value:0}}
.szkic-rys{{background:{SZA};display:flex;align-items:flex-end;justify-content:center}}
.szkic-rys img{{width:100%;height:100%;object-fit:contain;object-position:50% 100%;padding:6% 8% 0}}
.szkic-post{{display:flex;align-items:flex-end;justify-content:center;background:{SZA}}}
.szkic-post svg{{width:100%;height:100%;display:block}}
.ciek-d h4::after{{content:" ·";opacity:.4}}
.portret{{position:relative;aspect-ratio:4/5;overflow:hidden;background:{SZA};
 --px:50%;--py:50%;--ps:0;cursor:crosshair}}
.portret img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 18%}}
.portret .szkic{{mix-blend-mode:multiply;
 -webkit-mask-image:radial-gradient(circle at var(--px) var(--py),
   rgba(0,0,0,var(--ps)) 0 4mm, rgba(0,0,0,calc(var(--ps)*.5)) 7mm, rgba(0,0,0,0) 11mm);
 mask-image:radial-gradient(circle at var(--px) var(--py),
   rgba(0,0,0,var(--ps)) 0 4mm, rgba(0,0,0,calc(var(--ps)*.5)) 7mm, rgba(0,0,0,0) 11mm);
 transition:--ps .22s linear}}
.portret.swieci{{--ps:.82}}
@media (hover:none){{.portret{{cursor:default}} .portret.swieci{{--ps:0}}}}
.plakietka-demo{{display:inline-block;margin-top:14px;font-family:'PM';font-size:11.5px;
 letter-spacing:.14em;text-transform:uppercase;color:#6B4310;background:#FDF6EC;
 border:1px solid #EBD5B3;border-radius:3px;padding:5px 10px}}
/* --- mapka obiektu --- */
.mapk{{display:block;border:1px solid {LIN};background:#fff;padding:18px;transition:border-color .2s}}
.mapk:hover{{border-color:{ZIE}}}
.mapk .m{{color:{ZIE}}}
.mapa-stara .ramka{{border:1px dashed #C6CFCA;background:{SZA};padding:18px;min-height:190px;display:flex;flex-direction:column;justify-content:center}}
@media(max-width:980px){{
 .wpis .g2{{grid-template-columns:1fr!important}}
}}
/* --- os czasu obiektu --- */
.os{{position:relative;margin-top:40px;padding-left:52px;padding-right:150px}}
.os::before{{content:'';position:absolute;left:5px;top:6px;bottom:6px;width:1px;background:{LIN}}}
.wpis{{position:relative;padding:26px 0 30px;border-top:1px solid {LIN}}}
.wpis:first-child{{border-top:0;padding-top:4px}}
.wpis .data{{position:absolute;left:auto;right:-150px;top:27px;width:134px;text-align:left;font-family:'PM';font-size:16px;line-height:1.25;color:{MUT};white-space:nowrap}}
.wpis .data.dl{{font-size:14px;top:29px}}
.wpis:first-child .data{{top:4px}}
.wpis .kr{{position:absolute;left:-52px;top:32px;width:11px;height:11px;border-radius:50%;background:#fff;border:2px solid #C6CFCA}}
.wpis:first-child .kr{{top:10px}}
.wpis.my .kr{{background:{ZIE};border-color:{ZIE};box-shadow:0 0 0 5px #E4EEE9}}
.wpis.my .data{{color:{ZIE};font-weight:500}}
.wpis.pusty .data,.wpis.pusty h3{{color:{MUT}}}
/* --- architekci: klikniecie rozwija panel z informacjami --- */
.zesp{{display:grid;grid-template-columns:1fr;gap:34px;align-items:start;transition:grid-template-columns .3s}}
.zesp-karty{{display:grid;grid-template-columns:1fr 1fr;gap:28px;max-width:840px}}
.arch{{display:flex;flex-direction:column;align-items:stretch;justify-content:flex-start;width:100%;text-align:left;padding:0;background:#fff;color:{INK};
 border:1px solid {LIN};border-radius:18px;overflow:hidden;cursor:pointer;font:inherit;
 transition:border-color .18s,box-shadow .18s}}
.arch:hover{{border-color:#BFD2C8;box-shadow:0 10px 28px rgba(18,22,21,.07)}}
.arch.akt{{border-color:{ZIE};order:-1}}
.arch-tr{{padding:22px 24px 24px;flex:1 1 auto;display:flex;flex-direction:column}}
.arch .portret{{flex:0 0 auto}}
.arch-wiecej{{margin-top:auto;padding-top:14px}}
.arch-tr h2.arch-h{{font-size:20px;letter-spacing:-.01em}}
.arch-tr .m{{margin-top:6px}}
.arch-dl{{margin-top:18px;font-size:14.5px;display:grid;grid-template-columns:112px 1fr;gap:9px 14px}}
.arch-dl dt{{color:{MUT}}}
.arch-wiecej{{display:none;margin-top:16px;font-size:14.5px}}
.portret.pusty{{aspect-ratio:4/5;background:{SZA};display:flex;align-items:flex-end;padding:16px}}
.zesp.otw{{grid-template-columns:330px 1fr;gap:40px}}
.zesp.otw .zesp-karty{{grid-template-columns:1fr;max-width:none;gap:16px}}
.zesp.otw .arch:not(.akt){{display:grid;grid-template-columns:78px 1fr;gap:14px;align-items:center;padding:12px}}
.zesp.otw .arch:not(.akt) .portret,.zesp.otw .arch:not(.akt) .portret.pusty{{aspect-ratio:1;border-radius:12px;cursor:pointer}}
.zesp.otw .arch:not(.akt) .arch-tr{{padding:0}}
.zesp.otw .arch:not(.akt) .portret.pusty span{{display:none}}
.zesp.otw .arch:not(.akt) .arch-tr h2.arch-h{{font-size:16px}}
.zesp.otw .arch:not(.akt) .arch-dl{{display:none}}
.zesp.otw .arch:not(.akt) .arch-wiecej{{display:block;margin-top:4px}}
.zesp.otw .arch.akt .arch-dl{{display:none}}
.zesp-info{{background:{SZA};border-radius:20px;padding:30px 32px 34px}}
.zesp-info h3{{font-size:23px}}
.zesp-info .rola{{margin-top:6px}}
.zesp-info dl{{margin-top:22px;font-size:15px;display:grid;grid-template-columns:132px 1fr;gap:11px 16px}}
.zesp-info dt{{color:{MUT}}}
.zesp-info .dzial{{margin-top:26px;padding-top:22px;border-top:1px solid {LIN}}}
.zesp-info .dzial h4{{font-size:13px;letter-spacing:.09em;text-transform:uppercase;color:{MUT};font-family:'PM';font-weight:400}}
.zesp-info .dzial p{{margin-top:8px;font-size:15.5px;line-height:1.6}}
.zesp-info figure{{margin-top:16px}}
.zesp-info figure img{{width:100%;border-radius:14px;display:block}}
.zesp-info figcaption{{margin-top:9px;font-size:13px;color:{MUT}}}
.zesp-zamk{{float:right;background:none;border:0;cursor:pointer;color:{MUT};font:inherit;font-size:14px;padding:4px 6px}}
.zesp-zamk:hover{{color:{ZIE}}}
@media(max-width:900px){{.zesp.otw{{grid-template-columns:1fr}}
 .zesp-karty{{grid-template-columns:1fr}}
 .zesp-info dl{{grid-template-columns:1fr;gap:3px 0}}
 .zesp-info dl dd{{margin-bottom:10px}}}}
/* --- listing realizacji: mapa zbiorcza i karty obiektow --- */
.mapa-wszystko{{display:grid;grid-template-columns:560px 1fr;gap:48px;align-items:start}}
.mapa-wszystko a .pkt{{transition:r .18s}}
.mapa-wszystko a:hover .pkt{{r:8}}
.spis{{list-style:none;margin:20px 0 0;padding:0;counter-reset:none}}
.spis li{{border-top:1px solid {LIN}}}
.spis li:first-child{{border-top:0}}
.spis a{{display:flex;gap:16px;align-items:baseline;padding:12px 0;text-decoration:none;color:{INK}}}
.spis a:hover strong{{color:{ZIE}}}
.spis .nr{{font-family:'PM';font-size:12.5px;color:{MUT};letter-spacing:.08em;min-width:26px}}
.spis strong{{display:block;font-weight:500;font-size:16.5px;line-height:1.35}}
.spis .cicha{{display:block;font-size:13.5px;margin-top:3px}}
.lista-ob{{display:flex;flex-direction:column;gap:18px}}
.poz-ob{{display:grid;grid-template-columns:280px minmax(0,1fr) 178px;align-items:stretch;
 text-decoration:none;color:{INK};background:#fff;border:1px solid {LIN};border-radius:18px;
 overflow:hidden;transition:border-color .18s,transform .18s,box-shadow .18s}}
.poz-ob:hover{{border-color:#BFD2C8;transform:translateY(-2px);box-shadow:0 10px 28px rgba(18,22,21,.07)}}
.poz-foto{{overflow:hidden;background:{SZA}}}
.poz-foto img{{width:100%;height:100%;object-fit:cover;display:block}}
.poz-foto.pusta{{display:flex;align-items:center;justify-content:center;text-align:center;padding:14px}}
.poz-tr{{padding:22px 26px 24px;min-height:192px}}
.poz-tr h3{{font-size:21px;line-height:1.28;margin-bottom:9px}}
.poz-tr .cicha{{font-size:15px;line-height:1.6}}
.poz-mat{{margin-top:10px;font-family:'PM';font-size:11.5px;letter-spacing:.08em;
 text-transform:uppercase;color:{MUT};line-height:1.6}}
.poz-tr .inl{{display:block;margin-top:15px;font-size:14.5px}}
.poz-tr .plakietka-demo{{display:table;margin-top:12px}}
/* prawe pole z datami - osobny blok, nie margines */
.poz-meta{{background:{SZA};border-left:1px solid {LIN};padding:22px 20px;
 display:flex;flex-direction:column;justify-content:center;gap:12px;text-align:left}}
.poz-meta .nr{{font-family:'PM';font-size:12px;letter-spacing:.12em;color:{MUT}}}
.poz-meta .st{{font-family:'PM';font-size:11px;letter-spacing:.08em;text-transform:uppercase;
 color:{MUT};align-self:flex-start;padding:5px 10px;border-radius:999px;
 border:1px solid {LIN};background:#fff;white-space:nowrap}}
.poz-meta .st-odebrana{{color:{ZIE};border-color:#BFD2C8;background:#EDF5F1}}
.poz-meta .zak{{font-family:'PM';font-size:16px;color:{INK};line-height:1.35}}
.poz-meta .zak::before{{content:'Remont';display:block;font-size:10.5px;letter-spacing:.12em;
 text-transform:uppercase;color:{MUT};margin-bottom:4px}}
@media(max-width:1000px){{.poz-ob{{grid-template-columns:200px minmax(0,1fr)}}
 .poz-tr{{min-height:0;padding:18px 20px 16px}}
 .poz-meta{{grid-column:1 / -1;border-left:0;border-top:1px solid {LIN};
  flex-direction:row;align-items:center;gap:14px;flex-wrap:wrap;padding:14px 20px}}
 .poz-meta .zak::before{{display:inline;margin:0 6px 0 0}}}}
@media(max-width:640px){{.poz-ob{{grid-template-columns:1fr}}
 .poz-foto{{aspect-ratio:16/9}}}}
@media(max-width:1100px){{.mapa-wszystko{{grid-template-columns:1fr;gap:28px}}
}}
.zb.zob{{position:relative;overflow:hidden}}
.zb-obraz{{position:absolute;right:0;top:0;bottom:0;width:46%;overflow:hidden}}
.zb-obraz img{{width:100%;height:100%;object-fit:cover;display:block;opacity:.95;filter:brightness(1.12)}}
.zb-obraz::before{{content:'';position:absolute;inset:0;z-index:1;pointer-events:none;
 background:linear-gradient(90deg,{ZIED} 0%,rgba(20,63,51,.72) 22%,rgba(20,63,51,.12) 62%,rgba(20,63,51,0) 100%)}}
.zb-podpis{{position:absolute;z-index:2;right:18px;bottom:14px;font-family:'PM';font-size:11.5px;
 letter-spacing:.09em;text-transform:uppercase;color:rgba(242,245,243,.92);
 background:rgba(20,63,51,.62);padding:5px 11px;border-radius:999px;backdrop-filter:blur(3px)}}
.zb-podpis:empty{{display:none}}
.zb.zob .in{{position:relative;z-index:2;max-width:54%}}
@media(max-width:900px){{.zb-obraz{{width:100%;opacity:.35}}
 .zb-obraz::before{{background:linear-gradient(180deg,rgba(20,63,51,.86),rgba(20,63,51,.92))}}
 .zb.zob .in{{max-width:none}} .zb-podpis{{display:none}}}}
/* --- strona obiektu: tresc po lewej, dane po prawej --- */
.ob-sek{{padding-top:28px!important}}
.ob-okruchy{{display:flex;align-items:center;gap:9px;flex-wrap:wrap;margin-bottom:26px;font-size:14px}}
.ob-okruchy span{{color:{MUT}}}
.ob-ukl{{display:grid;grid-template-columns:minmax(0,1fr) 316px;gap:52px;align-items:start}}
.ob-ukl>*{{min-width:0}}
.ob-tresc .lead{{font-size:19.5px;line-height:1.55;max-width:38em;margin:0}}
.ob-tresc .plakietka-demo{{display:table;margin-top:16px}}
.ob-foto{{margin:30px 0 0}}
.ob-foto img{{width:100%;border-radius:18px;background:#fff;border:1px solid {LIN};
 max-height:520px;object-fit:contain;padding:18px}}
.ob-foto figcaption{{margin-top:10px;font-family:'PM';font-size:12px;letter-spacing:.09em;
 text-transform:uppercase;color:{MUT}}}
.ob-hist{{margin-top:44px}}
.ob-hist h2,.ob-dok h2{{font-size:25px;letter-spacing:-.02em}}
.ob-hist .cicha,.ob-dok .cicha{{margin-top:9px;max-width:40em;font-size:15.5px}}
.ob-hist .os{{margin-top:30px}}
.ob-dok{{margin-top:48px;padding-top:38px;border-top:1px solid {LIN}}}
.dok-siatka{{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:22px;margin-top:24px}}
.dok-siatka figure{{margin:0}}
.dok-siatka img{{width:100%;border:1px solid {LIN};border-radius:12px;background:#fff;
 max-height:360px;object-fit:contain;padding:12px;display:block}}
.dok-siatka figcaption{{margin-top:9px;font-family:'PM';font-size:11.5px;letter-spacing:.08em;
 text-transform:uppercase;color:{MUT}}}
/* prawa kolumna z danymi */
.ob-dane{{position:sticky;top:18px;background:{SZA};border:1px solid {LIN};border-radius:18px;
 padding:24px 24px 26px}}
.dane-tyt{{font-family:'PM';font-size:11.5px;letter-spacing:.11em;text-transform:uppercase;
 color:{MUT};font-weight:400;margin-bottom:16px}}
.ob-dane dl{{display:flex;flex-direction:column;gap:14px;margin:0}}
.ob-dane dt{{font-family:'PM';font-size:11px;letter-spacing:.09em;text-transform:uppercase;color:{MUT}}}
.ob-dane dd{{margin:4px 0 0;font-size:15.5px;line-height:1.45}}
main section.art-sekcja{{padding-top:44px}}
.art a.inl,.ob-dane p a.inl,.art-faq a.inl,.art-zrodla a.inl{{display:inline;min-height:0}}
.art{{max-width:40em}}
.art .lead{{font-size:19.5px;line-height:1.55;margin:0 0 6px}}
.art h2{{font-size:25px;line-height:1.2;margin:40px 0 0;letter-spacing:-.012em}}
.art h3{{font-size:18.5px;margin:28px 0 0}}
.art p{{margin-top:14px;line-height:1.62}}
.art ul,.art ol{{margin-top:14px;padding-left:23px;display:flex;flex-direction:column;gap:9px}}
.art ul{{list-style:disc}}.art ol{{list-style:decimal}}
.art li::marker{{color:{ZIE}}}
.art-zrodla ul{{list-style:none}}
.art li{{line-height:1.55}}
.art table{{margin-top:22px}}
.art .uwaga{{margin-top:22px;background:{SZA};border-left:3px solid {ZIE};padding:18px 20px}}
.art .uwaga p{{margin-top:0}}
.art-faq{{margin-top:48px;border-top:1px solid {LIN}}}
.art-faq h2{{margin-top:26px}}
.art-faq details{{border-bottom:1px solid {LIN};padding:16px 0}}
.art-faq summary{{cursor:pointer;font-weight:500;font-size:16.5px;list-style:none;
 display:flex;justify-content:space-between;gap:14px;min-height:28px;align-items:center}}
.art-faq summary::-webkit-details-marker{{display:none}}
.art-faq summary::after{{content:'+';color:{ZIE};font-size:21px;line-height:1}}
.art-faq details[open] summary::after{{content:'\2013'}}
.art-faq details p{{color:{MUT};max-width:44em}}
.art-zrodla{{margin-top:44px;border-top:1px solid {LIN};padding-top:20px}}
.art-zrodla ul{{padding-left:0;list-style:none;gap:7px;font-size:14.5px}}
.spis{{display:flex;flex-direction:column;gap:9px;margin-top:10px}}
.spis a{{font-size:14.5px;line-height:1.35;color:{INK};border-left:2px solid {LIN};padding-left:11px}}
.spis a:hover{{border-color:{ZIE};color:{ZIE}}}
.por-lista{{display:flex;flex-direction:column;gap:0;margin-top:34px;border-top:1px solid {LIN}}}
.por-poz{{display:grid;grid-template-columns:46px minmax(0,1fr) 112px;gap:22px;align-items:start;
 border-bottom:1px solid {LIN};padding:26px 0}}
.por-poz .nr{{font-family:'PM';font-size:13px;color:{MUT};padding-top:3px}}
.por-poz h2{{font-size:21px;line-height:1.25;margin:0}}
.por-poz h2 a:hover{{color:{ZIE}}}
.por-poz p{{color:{MUT};margin-top:7px;max-width:52em;line-height:1.55}}
.por-poz .czas{{font-family:'PM';font-size:12px;color:{MUT};text-align:right;padding-top:5px}}
@media(max-width:640px){{.por-poz{{grid-template-columns:1fr;gap:4px}}
 .por-poz .czas{{text-align:left;padding-top:8px}}}}
.dane-nr{{margin-top:20px;padding-top:16px;border-top:1px solid {LIN};
 font-family:'PM';font-size:12px;letter-spacing:.1em;color:{MUT}}}
@media(max-width:1000px){{.ob-ukl{{grid-template-columns:1fr;gap:34px}}
 .ob-dane{{position:static}}
 .ob-dane dl{{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:18px 26px}}}}
/* --- ramka na ciagu wpisow z ich wlasnego remontu --- */
.nasze{{position:relative;margin:22px 0 26px;padding:14px 26px 8px;
 border:1px solid #CFE0D8;border-left:3px solid {ZIE};border-radius:16px;background:#F5F9F7}}
.nasze-tag{{display:inline-block;margin-bottom:6px;padding:5px 12px;border-radius:999px;
 background:{ZIE};color:#fff;font-family:'PM';font-size:12px;letter-spacing:.09em;text-transform:uppercase}}
.nasze .wpis{{border-top-color:#DCE8E2}}
.nasze .wpis:first-of-type{{border-top:0;padding-top:10px}}
.nasze .wpis .data{{right:-176px}}
.nasze .wpis .kr{{left:-78px}}
@media(max-width:900px){{.nasze{{padding:14px 16px 8px}}
 .nasze .wpis .data{{right:auto}} .nasze .wpis .kr{{left:auto}}}}

.wpis.pusty .kr{{border-style:dashed;border-color:#C6CFCA}}
.wpis h3{{font-size:19px;font-weight:400;letter-spacing:-.015em}}
.wpis p{{font-size:14.5px;color:{MUT};margin-top:7px;max-width:46em}}
.szara .wpis,.szara .os::before{{border-color:#E0E4E2}}
.szara .wpis .kr{{background:{SZA}}}
@media(max-width:980px){{
 .os{{padding-left:34px;padding-right:0}}.os::before{{left:7px}}
 .wpis .g3,.wpis .g2{{margin-right:0}}
 .wpis .data,.wpis:first-child .data{{position:static;width:auto;text-align:left;display:block;margin-bottom:5px}}
 .wpis .kr,.wpis:first-child .kr{{left:-32px;top:30px}}
}}
footer{{background:{ZIEG};color:{KREM};padding:52px 0 44px;position:relative;overflow:hidden}}
footer .w{{position:relative;z-index:1}}
footer .m{{color:rgba(242,245,243,.72)}}
.fgor{{display:grid;grid-template-columns:minmax(0,1fr) auto auto;gap:34px 64px;align-items:start}}
.fgor-opis{{margin:14px 0 0;max-width:34ch;font-size:14.5px;line-height:1.55;color:rgba(242,245,243,.72)}}
@media(max-width:820px){{.fgor{{grid-template-columns:1fr 1fr;gap:28px 40px}}.fgor>:first-child{{grid-column:1/-1}}}}
@media(max-width:520px){{.fgor{{grid-template-columns:1fr}}}}
.fdol{{display:flex;flex-wrap:wrap;gap:8px 34px;justify-content:space-between;align-items:center;margin-top:40px;padding-top:20px;line-height:1.7;border-top:1px solid rgba(242,245,243,.2)}}
.fdol a.inl{{min-height:0}}
footer a.inl{{color:{KREM};min-height:40px}}
@media(max-width:980px){{
 nav.gl{{display:none}}.burger{{display:inline-flex}}.hin .btn{{display:none}}
 .w{{padding:0 22px}}.g3,.g2{{grid-template-columns:1fr}}
 main section{{padding:56px 0}}.zb .in{{padding:60px 0 66px}}
 .zb.maly{{min-height:auto}}
 .zb .znak{{right:-170px;width:420px;opacity:.9}}
}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}@view-transition{{navigation:none}}}}
"""
JS=r"""
(function(){
 if(window.self!==window.top) return;
 var mojaWersja=null, sprawdzam=false;
 function znacznik(r){ return (r.headers.get('etag')||'')+'|'+(r.headers.get('last-modified')||''); }
 async function sprawdz(){
  if(sprawdzam||document.hidden) return; sprawdzam=true;
  try{
   var r=await fetch(location.pathname+'?v='+Date.now(),{method:'HEAD',cache:'no-store'});
   var z=znacznik(r);
   if(!z){ sprawdzam=false; return; }
   if(mojaWersja===null){ mojaWersja=z; }
   else if(z!==mojaWersja){
     var t=document.getElementById('nowaW'); if(t) t.classList.add('jest');
     setTimeout(function(){ location.reload(); },700);
     return;
   }
  }catch(e){}
  sprawdzam=false;
 }
 sprawdz();
 setInterval(sprawdz,15000);
 document.addEventListener('visibilitychange',function(){ if(!document.hidden) sprawdz(); });
})();

(function(){
 if(window.self!==window.top){ document.body.classList.add('bez-podgladu'); return; }
 var st=document.getElementById('pgStart'), ok=document.getElementById('pgOkno'),
     ram=document.getElementById('pgRam'), ramka=document.getElementById('pgRamka'),
     mia=document.getElementById('pgMiara'), obr=document.getElementById('pgObrot'),
     urz=document.getElementById('pgUrz');
 if(!st||!ok) return;
 var w=390,h=844,poziomo=false;
 function wymiar(){
  var a=poziomo?h:w, b=poziomo?w:h;
  ramka.style.width=a+'px'; ramka.style.height=b+'px';
  mia.textContent=a+' \u00d7 '+b+' px';
 }
 function otworz(){
  ok.classList.add('widok'); document.body.classList.add('pg-stop');
  if(!ram.getAttribute('src')) ram.setAttribute('src',location.pathname.split('/').pop()||'index.html');
  wymiar();
 }
 function zamknij(){ ok.classList.remove('widok'); document.body.classList.remove('pg-stop'); }
 st.addEventListener('click',otworz);
 document.getElementById('pgZamk').addEventListener('click',zamknij);
 ok.addEventListener('click',function(e){
  if(e.target===ok||e.target.classList.contains('pg-scena')) zamknij();
 });
 document.addEventListener('keydown',function(e){ if(e.key==='Escape') zamknij(); });
 urz.addEventListener('click',function(e){
  var b=e.target.closest('button'); if(!b) return;
  [].forEach.call(urz.querySelectorAll('button'),function(x){x.classList.remove('akt')});
  b.classList.add('akt'); w=+b.dataset.w; h=+b.dataset.h; poziomo=false; wymiar();
 });
 obr.addEventListener('click',function(){ poziomo=!poziomo; wymiar(); });
 urz.querySelector('button').classList.add('akt');
})();

(function(){
 var z=document.getElementById('zesp'), inf=document.getElementById('zinfo'),
     dz=document.getElementById('zdane');
 if(!z||!inf||!dz) return;
 var D; try{D=JSON.parse(dz.textContent)}catch(e){return}
 function esc(s){return String(s==null?'':s).replace(/[&<>]/g,function(c){
   return {'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})}
 function rys(o){
  var h='<button class="zesp-zamk" type="button" id="zzamk" aria-label="Zamknij">Zamknij &times;</button>'
   +'<h3>'+esc(o.imie)+'</h3><p class="m rola">'+esc(o.rola)+'</p>'
   +'<dl><dt>Wykształcenie</dt><dd>'+esc(o.wyk)+'</dd>'
   +'<dt>Doświadczenie</dt><dd>'+esc(o.dosw)+'</dd>'
   +'<dt>Uprawnienia</dt><dd>'+esc(o.upr)+'</dd>'
   +'<dt>Telefon</dt><dd><a class="inl" href="tel:'+esc(o.tel).replace(/\s/g,'')+'">'+esc(o.tel)+'</a></dd></dl>';
  if(o.prace) h+='<div class="dzial"><h4>Wybrane prace</h4><p>'
    +esc(o.prace).replace(/\n/g,'<br>')+'</p></div>';
  if(o.ciek) h+='<div class="dzial ciek-d"><h4>Ciekawostka</h4><p>'+esc(o.ciek)+'</p></div>';
  if(o.zaint){
   h+='<div class="dzial"><h4>Poza pracą</h4><p>'+esc(o.zaint)+'</p>';
   if(o.foto) h+='<figure><img src="img/'+esc(o.foto)+'" alt="'+esc(o.podpis||o.imie)+'" loading="lazy">'
     +(o.podpis?'<figcaption>'+esc(o.podpis)+'</figcaption>':'')+'</figure>';
   h+='</div>';
  }
  inf.innerHTML=h;
  var zb=document.getElementById('zzamk');
  if(zb) zb.addEventListener('click',zamknij);
 }
 function zamknij(){
  z.classList.remove('otw'); inf.hidden=true; inf.innerHTML='';
  [].forEach.call(z.querySelectorAll('.arch'),function(a){
    a.classList.remove('akt'); a.setAttribute('aria-expanded','false')});
 }
 [].forEach.call(z.querySelectorAll('.arch'),function(a){
  a.addEventListener('click',function(){
   var k=+a.getAttribute('data-k'); var o=D[k]; if(!o) return;
   if(a.classList.contains('akt')){zamknij();return}
   [].forEach.call(z.querySelectorAll('.arch'),function(x){
     x.classList.remove('akt'); x.setAttribute('aria-expanded','false')});
   a.classList.add('akt'); a.setAttribute('aria-expanded','true');
   rys(o); inf.hidden=false; z.classList.add('otw');
  });
 });
})();

(function(){
 var p=document.querySelectorAll('.portret');
 if(!p.length) return;
 if(window.matchMedia&&window.matchMedia('(hover:none)').matches) return;
 p.forEach(function(e){
  function ruch(ev){
   var r=e.getBoundingClientRect();
   e.style.setProperty('--px',(ev.clientX-r.left)+'px');
   e.style.setProperty('--py',(ev.clientY-r.top)+'px');
  }
  e.addEventListener('pointerenter',function(ev){ruch(ev);e.classList.add('swieci');});
  e.addEventListener('pointermove',ruch);
  e.addEventListener('pointerleave',function(){e.classList.remove('swieci');});
 });
})();

var b=document.getElementById('burger'),m=document.getElementById('mn');
if(b&&m)b.addEventListener('click',function(){var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o)});
var ba=document.getElementById('ba');
if(ba){var r=ba.querySelector('input');r.addEventListener('input',function(){ba.style.setProperty('--p',r.value+'%')})}
var f=document.getElementById('kf');
if(f)f.addEventListener('submit',function(e){e.preventDefault();var ok=true,br=[],er=document.getElementById('ke');
 [['f1','imię'],['f2','e-mail'],['f3','opis obiektu']].forEach(function(p){var el=document.getElementById(p[0]);
  if(!el.value.trim()){ok=false;br.push(p[1]);el.classList.add('zle');el.setAttribute('aria-invalid','true')}
  else{el.classList.remove('zle');el.removeAttribute('aria-invalid')}});
 var em=document.getElementById('f2');
 if(em.value.trim()&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em.value)){ok=false;br.push('poprawny e-mail');em.classList.add('zle')}
 if(!ok){er.hidden=false;er.textContent='Uzupełnijcie: '+br.join(', ')+'.';var p=f.querySelector('.zle');if(p)p.focus();return}
 er.hidden=true;f.hidden=true;var o=document.getElementById('kok');o.hidden=false;o.focus()});
"""
import datetime as _dt, os as _os
WERSJA = _os.environ.get('ARCADA_WERSJA') or _dt.datetime.now().strftime('%H:%M %d.%m')

DOMENA = 'https://arcadaconcept.pl/strona/'

# Adres siedziby. budowa.py podstawia tu slownik z ustawien panelu. Funkcje
# czytaja FIRMA_Z_BAZY dopiero w chwili wywolania i zawsze z tego modulu, wiec
# gen.py (ktory robi "from b import *") tez dostanie aktualne dane.
FIRMA_Z_BAZY = None
_FIRMA_DOM = {'firma_nazwa': 'Arcada Concept sp. z o.o.', 'firma_ulica': 'ul. Wrzosowa 3',
              'firma_kod': '62-571', 'firma_miasto': 'Żychlin',
              'firma_lat': '', 'firma_lon': ''}

def firma(klucz):
    z = FIRMA_Z_BAZY or {}
    return (z.get(klucz) or _FIRMA_DOM.get(klucz, '')).strip()

def _kod_miasto():
    return (firma('firma_kod') + ' ' + firma('firma_miasto')).strip()

def adres_linia():
    """ul. Wrzosowa 3, 62-571 Żychlin"""
    return ', '.join(x for x in (firma('firma_ulica'), _kod_miasto()) if x)

def adres_lamany():
    """ulica i miejscowosc w dwoch wierszach"""
    return '<br>'.join(x for x in (firma('firma_ulica'), _kod_miasto()) if x)

def adres_schema():
    a = {"@type": "PostalAddress", "addressCountry": "PL"}
    for pole, klucz in (("streetAddress", 'firma_ulica'), ("postalCode", 'firma_kod'),
                        ("addressLocality", 'firma_miasto')):
        if firma(klucz):
            a[pole] = firma(klucz)
    return a

def geo_schema():
    """Wspolrzedne siedziby dla wyszukiwarek. Brak albo smiec w polu = pomijamy
    caly blok, zeby nie wyslac Google zera zamiast polozenia."""
    try:
        la, lo = float(firma('firma_lat')), float(firma('firma_lon'))
    except (TypeError, ValueError):
        return None
    if not (-90 <= la <= 90 and -180 <= lo <= 180):
        return None
    return {"@type": "GeoCoordinates", "latitude": round(la, 6), "longitude": round(lo, 6)}

def _css_procesu():
    """CSS mapy procesu. Import w srodku funkcji, bo proces.py importuje barwy z b.py."""
    try:
        import proces, proces_dyn, galeria
        return proces.css() + proces_dyn.css() + galeria.css()
    except Exception:
        return ''

def strona(akt,tytul,opis,zb,tresc,plik=None,dane=''):
    nav=''.join(f'<a href="{h}"{" aria-current=\"page\"" if h==akt else ""}>{t}</a>' for t,h in STRONY)
    kanon = DOMENA + (plik or akt)
    seo = (f'<link rel="canonical" href="{kanon}">'
           f'<meta property="og:type" content="website">'
           f'<meta property="og:site_name" content="Arcada Concept">'
           f'<meta property="og:locale" content="pl_PL">'
           f'<meta property="og:title" content="{tytul}">'
           f'<meta property="og:description" content="{opis}">'
           f'<meta property="og:url" content="{kanon}">'
           f'<meta property="og:image" content="{DOMENA}img/og-arcada.png">'
           f'<meta property="og:image:width" content="1200">'
           f'<meta property="og:image:height" content="630">'
           f'<meta property="og:image:alt" content="Arcada Concept - remonty obiektów zabytkowych">'
           f'<meta name="twitter:card" content="summary_large_image">'
           f'<meta name="twitter:image" content="{DOMENA}img/og-arcada.png">'
           f'<meta name="twitter:title" content="{tytul}">'
           f'<meta name="twitter:description" content="{opis}">'
           f'<meta name="theme-color" content="{ZIE}">'
           f'<meta name="geo.region" content="PL-WP">'
           f'<meta name="author" content="Arcada Concept sp. z o.o.">')
    return ('<!doctype html><html lang="pl"><head><meta charset="utf-8">'
     '<meta name="viewport" content="width=device-width, initial-scale=1">'
     '<meta name="robots" content="noindex,nofollow">'
     + seo + dane +
     '<meta http-equiv="cache-control" content="no-store, must-revalidate">'
     '<meta http-equiv="pragma" content="no-cache">'
     '<meta http-equiv="expires" content="0">'
     f'<title>{tytul}</title><meta name="description" content="{opis}">'
     f'<style>{CSS}{_css_procesu()}</style></head><body>'
     '<a class="skip" href="#main">Przejdź do treści</a>'
     f'<header><div class="w hin"><a href="index.html" aria-label="Arcada Concept, strona główna">{logo(30)}</a>'
     f'<nav class="gl" aria-label="Główne">{nav}</nav>'
     '<div style="display:flex;align-items:center;gap:10px">'
     '<a class="btn" href="kontakt.html">Opiszcie obiekt</a>'
     '<button class="burger" id="burger" aria-expanded="false" aria-controls="mn" aria-label="Menu"><span aria-hidden="true">&#9776;</span></button></div></div>'
     f'<div class="w"><nav id="mn" aria-label="Główne, wersja mobilna">{nav}</nav></div></header>'
     f'{zb}<main id="main">{tresc}</main>'
     f'<footer>{mark("rgba(242,245,243,.08)",6,"position:absolute;left:-120px;bottom:-220px;width:540px;height:auto;pointer-events:none")}'
     f'<div class="w"><div class="fgor">'
     f'<div>{logo(32,KREM,"rgba(242,245,243,.72)")}'
     '<p class="fgor-opis">Remonty obiektów zabytkowych w całej Polsce. '
     'Pomiar, dokumentacja, pozwolenia i roboty w jednej firmie.</p></div>'
          '<div><div class="m">Kontakt</div><div style="margin-top:4px;display:flex;flex-direction:column;font-size:14.5px">'
     '<a class="inl" href="tel:+48693429479">693 429 479</a><a class="inl" href="mailto:arcada.concept@gmail.com">arcada.concept@gmail.com</a></div></div>'
     '<div><div class="m">Siedziba</div><div style="margin-top:10px;font-size:14.5px;line-height:1.55">'
     + adres_lamany() + '</div></div>'
     '</div>'
     '<div class="fdol"><span class="m">Arcada Concept sp. z o.o. · remonty obiektów zabytkowych</span>'
     '<span class="m">NIP 665 305 91 60 · KRS 0001051640 · '
     '<a class="inl" href="polityka-prywatnosci.html">Polityka prywatności</a></span>'
     f'</div><!-- budowa {WERSJA} --></div></footer>'
     '<div class="nowa-wersja" id="nowaW">Nowa wersja strony - odświeżam\u2026</div>'
     '<button class="pg-start" id="pgStart" type="button" aria-haspopup="dialog">'
     '<svg width="14" height="18" viewBox="0 0 14 18" fill="none" aria-hidden="true">'
     '<rect x="1" y="1" width="12" height="16" rx="2.5" stroke="currentColor" stroke-width="1.6"/>'
     '<circle cx="7" cy="14" r="1" fill="currentColor"/></svg>Podgląd</button>'
     '<div class="pg-okno" id="pgOkno" role="dialog" aria-modal="true" aria-label="Podgląd na urządzeniach">'
     '<div class="pg-pas"><span class="et">Podgląd</span>'
     '<span class="gr" id="pgUrz">'
     '<button type="button" data-w="390" data-h="844">Telefon</button>'
     '<button type="button" data-w="820" data-h="1180">Tablet</button>'
     '<button type="button" data-w="1280" data-h="800">Laptop</button></span>'
     '<button class="pom" type="button" id="pgObrot">Obróć</button>'
     '<span class="miara" id="pgMiara"></span>'
     '<button class="zamk" type="button" id="pgZamk" aria-label="Zamknij podgląd">&times;</button></div>'
     '<div class="pg-scena"><div class="pg-ramka" id="pgRamka"><iframe id="pgRam" title="Podgląd strony"></iframe></div></div>'
     '</div>'
     f'<script>{JS}</script></body></html>')

def blok(nadt,h1,lead=None,cta=True,maly=False,obraz=None,podpis=None):
    kl="zb maly" if maly else "zb"
    if obraz: kl+=" zob"
    s=f'<div class="{kl}">{mark("rgba(242,245,243,.07)",6,"","znak")}'
    if obraz:
        s+=(f'<div class="zb-obraz"><img src="img/{obraz}" alt="{podpis or h1}" '
            f'fetchpriority="high"><span class="zb-podpis">{podpis or ""}</span></div>')
    s+=f'<div class="w"><div class="in">'
    s+=f'<div class="m">{nadt}</div><h1>{h1}</h1>'
    if lead: s+=f'<p>{lead}</p>'
    if cta: s+=('<div class="cta"><a class="btn jasny" href="kontakt.html">Opiszcie obiekt</a>'
                '<a class="btn obr" href="realizacje.html">Zobaczcie realizacje</a></div>')
    return s+'</div></div></div>'
