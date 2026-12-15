# -*- coding: utf-8 -*-
"""Wyszukiwanie lokalizacji obiektu i reczne ustawianie pinezki w panelu.

Dwa zrodla, bo kazde jest dobre w czym innym:
  * GUGiK (Urzedowa Usluga Geokodowania) - panstwowy rejestr adresow. Trafia
    w konkretny numer domu, zwraca kod pocztowy i jednostke administracyjna.
    Formatu "Miejscowosc, Ulica numer". Kodu pocztowego NIE uzywa do filtrowania,
    wiec samo "62-571 Zychlin" zwraca wszystkie Zychliny w Polsce.
  * Nominatim (OpenStreetMap) - jako jedyny rozumie sam kod pocztowy i wskazuje
    okolice, ktora kod obejmuje.

Dlatego pytamy oba naraz i pokazujemy jedna liste z oznaczeniem zrodla.
Zadnych kluczy API - obie uslugi sa otwarte, wiec w publicznym repozytorium
nie laduje zaden sekret.
"""

CSS = """
.geo{margin-bottom:14px}
.geo-rzad{display:flex;gap:8px;align-items:flex-start}
.geo-rzad input{flex:1}
.geo-pod{font-size:12px;color:#5A625E;margin-top:6px}
.geo-mapa{height:380px;margin-top:12px;border:1px solid #DDE5E0;border-radius:8px;
 background:#F2F5F3;overflow:hidden}
.geo-mapa.pusta{display:flex;align-items:center;justify-content:center;
 color:#5A625E;font-size:14px;text-align:center;padding:20px}
.geo-lista{margin-top:10px;border:1px solid #DDE5E0;border-radius:8px;overflow:hidden}
.geo-lista:empty{display:none}
.geo-tr{display:block;width:100%;text-align:left;font:inherit;font-size:14px;
 background:#fff;border:0;border-bottom:1px solid #DDE5E0;padding:10px 12px;cursor:pointer;color:#121615}
.geo-tr:last-child{border-bottom:0}
.geo-tr:hover{background:#EFF6F2}
.geo-tr b{font-weight:600}
.geo-tr span{display:block;font-size:12.5px;color:#5A625E;margin-top:2px}
.geo-zn{display:inline-block;font-size:11px;letter-spacing:.04em;text-transform:uppercase;
 color:#5A625E;border:1px solid #DDE5E0;border-radius:4px;padding:1px 6px;margin-left:8px;vertical-align:1px}
.geo-stopa{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-top:10px;
 font-size:13.5px;color:#5A625E}
.geo-stopa code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:13px;color:#121615}
.geo-info{font-size:13px;color:#9A5B16;margin-top:8px}
.geo-info:empty{display:none}
.leaflet-container{font:inherit}
/* Panel ma globalny reset (* {box-sizing:border-box}), a Leaflet liczy rozmiary
   kafli i ikon po staremu. Bez tego kafle potrafia sie rozjechac o 1-2 px. */
.leaflet-container img,.leaflet-marker-icon,.leaflet-tile{max-width:none;box-sizing:content-box}
"""

# Leaflet lezy na naszym serwerze (panel/app/statyki/leaflet), nie na cudzym CDN.
# Panel administracyjny nie powinien zaciagac skryptow z zewnatrz: przejety CDN
# widzialby sesje redaktora. Przy okazji nie ma czego podpisywac SRI i panel
# dziala takze wtedy, gdy CDN jest nieosiagalny.
# Sciezki zaczynaja sie od "/" - middleware prefiksu doklei /panel w HTML-u.
GLOWA = '<link rel="stylesheet" href="/statyki/leaflet/leaflet.css">'

SKRYPT_ZRODLO = '<script src="/statyki/leaflet/leaflet.js"></script>'


def pole_wyboru(lat, lon, p_lat='lat', p_lon='lon', p_kod='kod'):
    """Blok HTML: szukajka, lista wynikow, mapa i podglad wspolrzednych.

    p_lat / p_lon / p_kod to nazwy pol formularza, ktore ma uzupelniac - inne
    przy obiekcie, inne przy siedzibie firmy. Skrypt czyta je z data-atrybutow,
    zeby nie bylo w nim zadnej nazwy na sztywno."""
    ma = lat is not None and lon is not None and str(lat) != '' and str(lon) != ''
    return (
      f'<div class="geo" data-lat="{p_lat}" data-lon="{p_lon}" data-kod="{p_kod}">'
      '<label><span>Znajdź na mapie</span>'
      '<div class="geo-rzad">'
      '<input type="text" id="geo-fraza" autocomplete="off" '
      'placeholder="62-571 Żychlin, Wrzosowa 3">'
      '<button type="button" class="btn b2" id="geo-szukaj">Szukaj</button>'
      '</div>'
      '<em>Sam kod pocztowy wskaże okolicę. „Miejscowość, Ulica numer” trafia w budynek. '
      'Potem przeciągnij pinezkę albo kliknij w mapę, żeby poprawić.</em></label>'
      '<div class="geo-lista" id="geo-lista"></div>'
      '<div class="geo-info" id="geo-info"></div>'
      f'<div class="geo-mapa{"" if ma else " pusta"}" id="geo-mapa">'
      f'{"" if ma else "Wyszukaj adres albo wpisz współrzędne poniżej - mapa pojawi się z pinezką."}</div>'
      '<div class="geo-stopa">'
      f'<span id="geo-wsp">{"" if ma else "Brak współrzędnych - obiekt nie pokaże się na mapie Polski."}</span>'
      '<button type="button" class="btn b2 maly rozc" id="geo-czysc">Usuń pinezkę</button>'
      '</div></div>'
    )


# Pisane bez f-stringa - w JS jest pelno klamer.
SKRYPT = """
<script>
(function(){
  var blok = document.querySelector('.geo');
  if (!blok) return;
  var nazwaKod = blok.dataset.kod || 'kod';
  var polaLat = document.querySelector('[name="' + (blok.dataset.lat || 'lat') + '"]');
  var polaLon = document.querySelector('[name="' + (blok.dataset.lon || 'lon') + '"]');
  if (!polaLat || !polaLon) return;

  var elMapa  = document.getElementById('geo-mapa');
  var elLista = document.getElementById('geo-lista');
  var elInfo  = document.getElementById('geo-info');
  var elWsp   = document.getElementById('geo-wsp');
  var elFraza = document.getElementById('geo-fraza');
  var btn     = document.getElementById('geo-szukaj');
  var btnCzysc= document.getElementById('geo-czysc');

  var mapa = null, pin = null;

  function liczba(x){ var v = parseFloat(String(x).replace(',', '.')); return isFinite(v) ? v : null; }
  function zPol(){ var a = liczba(polaLat.value), b = liczba(polaLon.value);
                   return (a === null || b === null) ? null : [a, b]; }

  function opisz(){
    var w = zPol();
    elWsp.innerHTML = w
      ? 'Pinezka: <code>' + w[0].toFixed(6) + ', ' + w[1].toFixed(6) + '</code>'
      : 'Brak współrzędnych - obiekt nie pokaże się na mapie Polski.';
  }

  function doPol(la, lo){
    polaLat.value = la.toFixed(6);
    polaLon.value = lo.toFixed(6);
    opisz();
  }

  function zrobMape(la, lo, zoom){
    if (typeof L === 'undefined') {
      elMapa.classList.add('pusta');
      elMapa.textContent = 'Nie udało się wczytać mapy. Współrzędne możesz wpisać ręcznie poniżej.';
      return null;
    }
    if (mapa) { mapa.setView([la, lo], zoom || mapa.getZoom()); return mapa; }
    // Leaflet zgaduje sciezke do ikon po adresie swojego arkusza. Pod prefiksem
    // /panel zgaduje zle, wiec wskazujemy ja wprost - tym samym adresem, ktory
    // middleware juz poprawil w atrybucie href.
    var ark = document.querySelector('link[href$="leaflet.css"]');
    if (ark) L.Icon.Default.imagePath = ark.href.replace(/leaflet\\.css.*$/, 'images/');
    elMapa.classList.remove('pusta');
    elMapa.textContent = '';
    mapa = L.map(elMapa).setView([la, lo], zoom || 16);
    var osm = L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',
      {maxZoom: 19, attribution: '&copy; OpenStreetMap'});
    var orto = L.tileLayer('https://mapy.geoportal.gov.pl/wss/service/PZGIK/ORTO/WMTS/StandardResolution'
      + '?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER=ORTOFOTOMAPA&STYLE=default'
      + '&FORMAT=image/jpeg&tileMatrixSet=EPSG:3857&TileMatrix=EPSG:3857:{z}&TileRow={y}&TileCol={x}',
      {maxZoom: 21, attribution: 'Ortofotomapa &copy; GUGiK'});
    osm.addTo(mapa);
    L.control.layers({'Mapa': osm, 'Zdjęcie lotnicze': orto}, null, {position: 'topright'}).addTo(mapa);
    mapa.on('click', function(e){ ustaw(e.latlng.lat, e.latlng.lng); });
    return mapa;
  }

  function ustaw(la, lo, zoom){
    if (!zrobMape(la, lo, zoom)) { doPol(la, lo); return; }
    if (zoom) mapa.setView([la, lo], zoom);
    if (pin) { pin.setLatLng([la, lo]); }
    else {
      pin = L.marker([la, lo], {draggable: true}).addTo(mapa);
      pin.on('drag', function(){ var p = pin.getLatLng(); doPol(p.lat, p.lng); });
    }
    doPol(la, lo);
  }

  // ---- zrodla ----------------------------------------------------------
  function jednostka(s){
    // GUGiK oddaje '{Polska,wielkopolskie,koniński,"Stare Miasto"}'
    if (!s) return '';
    return String(s).replace(/[{}"]/g, '').split(',').slice(1).filter(Boolean).join(' · ');
  }

  async function gugik(fraza){
    var u = 'https://services.gugik.gov.pl/uug/?request=GetAddress&srid=4326&address='
          + encodeURIComponent(fraza);
    var o = await (await fetch(u)).json();
    if (!o || !o.results) return [];
    return Object.values(o.results).map(function(r){
      var tyt = [r.city, [r.street, r.number].filter(Boolean).join(' ')].filter(Boolean).join(', ');
      return {la: +r.y, lo: +r.x, tytul: tyt || 'adres', kod: r.code || '',
              pod: [r.code, jednostka(r.jednostka)].filter(Boolean).join(' · '),
              zrodlo: 'GUGiK', waga: r.number ? 0 : 2};
    }).filter(function(r){ return isFinite(r.la) && isFinite(r.lo); });
  }

  async function nominatim(parametry){
    var u = 'https://nominatim.openstreetmap.org/search?format=jsonv2&countrycodes=pl'
          + '&addressdetails=1&limit=5&' + parametry;
    var o = await (await fetch(u, {headers: {'Accept': 'application/json'}})).json();
    if (!Array.isArray(o)) return [];
    return o.map(function(r){
      var czesci = String(r.display_name || '').split(',').map(function(s){ return s.trim(); });
      return {la: +r.lat, lo: +r.lon, tytul: czesci[0] || r.name || 'punkt',
              kod: (r.address && r.address.postcode) || '',
              pod: czesci.slice(1, 4).join(' · '),
              zrodlo: 'OpenStreetMap', waga: r.addresstype === 'postcode' ? 1 : 3};
    }).filter(function(r){ return isFinite(r.la) && isFinite(r.lo); });
  }

  async function szukaj(){
    var fraza = (elFraza.value || '').trim();
    if (!fraza) { elFraza.focus(); return; }
    btn.disabled = true; btn.textContent = 'Szukam...';
    elLista.innerHTML = ''; elInfo.textContent = '';

    var kod = (fraza.match(/\\b\\d{2}-\\d{3}\\b/) || [])[0] || '';
    var reszta = fraza.replace(/\\b\\d{2}-\\d{3}\\b/, '').replace(/^[\\s,]+|[\\s,]+$/g, '');
    var zadania = [];
    if (reszta) zadania.push(gugik(reszta));
    if (kod)    zadania.push(nominatim('postalcode=' + encodeURIComponent(kod)));
    zadania.push(nominatim('q=' + encodeURIComponent(fraza + ', Polska')));

    var paczki = await Promise.allSettled(zadania);
    var padlo = paczki.filter(function(p){ return p.status === 'rejected'; }).length;
    var wszystkie = [];
    paczki.forEach(function(p){ if (p.status === 'fulfilled') wszystkie = wszystkie.concat(p.value); });

    // odsiew duplikatow: ten sam punkt z dokladnoscia do ok. 10 m
    var widziane = {}, wyniki = [];
    wszystkie.sort(function(a, b){ return a.waga - b.waga; }).forEach(function(r){
      var k = r.la.toFixed(4) + '/' + r.lo.toFixed(4);
      if (widziane[k]) return;
      widziane[k] = 1; wyniki.push(r);
    });
    wyniki = wyniki.slice(0, 8);

    btn.disabled = false; btn.textContent = 'Szukaj';
    if (!wyniki.length) {
      elInfo.textContent = padlo
        ? 'Nie udało się połączyć z wyszukiwarką adresów. Sprawdź połączenie albo wpisz współrzędne ręcznie.'
        : 'Nic nie znalazłem. Spróbuj samego kodu pocztowego albo „Miejscowość, Ulica numer”.';
      return;
    }
    if (padlo) elInfo.textContent = 'Jedno ze źródeł nie odpowiedziało - lista może być niepełna.';

    wyniki.forEach(function(r){
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'geo-tr';
      var t = document.createElement('b'); t.textContent = r.tytul;
      var z = document.createElement('i'); z.className = 'geo-zn'; z.textContent = r.zrodlo;
      z.style.fontStyle = 'normal';
      var p = document.createElement('span');
      p.textContent = (r.pod ? r.pod + ' · ' : '') + r.la.toFixed(5) + ', ' + r.lo.toFixed(5);
      b.appendChild(t); b.appendChild(z); b.appendChild(p);
      b.addEventListener('click', function(){
        ustaw(r.la, r.lo, r.waga === 0 ? 18 : (r.waga === 1 ? 13 : 15));
        var pk = document.querySelector('[name="' + nazwaKod + '"]');
        if (pk && r.kod && !pk.value.trim()) pk.value = r.kod;
        elLista.innerHTML = '';
        elMapa.scrollIntoView({block: 'nearest', behavior: 'smooth'});
      });
      elLista.appendChild(b);
    });
  }

  btn.addEventListener('click', szukaj);
  elFraza.addEventListener('keydown', function(e){
    if (e.key === 'Enter') { e.preventDefault(); szukaj(); }
  });
  btnCzysc.addEventListener('click', function(){
    polaLat.value = ''; polaLon.value = '';
    if (pin && mapa) { mapa.removeLayer(pin); pin = null; }
    opisz();
  });
  [polaLat, polaLon].forEach(function(p){
    p.addEventListener('change', function(){
      var w = zPol();
      if (w) ustaw(w[0], w[1], mapa ? mapa.getZoom() : 16);
    });
  });

  var start = zPol();
  if (start) ustaw(start[0], start[1], 16);
  opisz();
})();
</script>
"""
