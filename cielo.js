/* Cielo de Jerez: la foto de la portada cambia de luz según la posición real del sol sobre Jerez.
   Se calcula la altura del sol (latitud 36,686 N, longitud 6,137 O) para la hora actual y se recalcula cada minuto.
   Para probar otra hora: añade ?hora=21:15 a la URL (hora peninsular de hoy). */
(function () {
  var hero = document.querySelector('header.hero'); if (!hero) return;
  var img = hero.querySelector('img'); if (!img) return;
  var LAT = 36.686, LON = -6.137, R = Math.PI / 180;

  // Altura del sol sobre el horizonte, en grados (algoritmo simplificado, error < 1°)
  function alturaSol(fecha) {
    var d = fecha.getTime() / 86400000 + 2440587.5 - 2451545.0;
    var g = (357.529 + 0.98560028 * d) % 360, q = (280.459 + 0.98564736 * d) % 360;
    var L = q + 1.915 * Math.sin(g * R) + 0.020 * Math.sin(2 * g * R);
    var e = 23.439 - 0.00000036 * d;
    var ra = Math.atan2(Math.cos(e * R) * Math.sin(L * R), Math.cos(L * R)) / R;
    var dec = Math.asin(Math.sin(e * R) * Math.sin(L * R));
    var gmst = (18.697374558 + 24.06570982441908 * d) % 24;
    var H = (gmst * 15 + LON - ra) * R;
    return Math.asin(Math.sin(LAT * R) * Math.sin(dec) + Math.cos(LAT * R) * Math.cos(dec) * Math.cos(H)) / R;
  }

  // Hora a simular (solo para pruebas)
  function ahora() {
    var m = location.search.match(/[?&]hora=(\d{1,2}):(\d{2})/);
    if (!m) return new Date();
    // hora peninsular de hoy → instante UTC (invierno UTC+1, verano UTC+2)
    var f = new Date(), off = /GMT\+2|CEST/.test(f.toLocaleString('en-GB', { timeZone: 'Europe/Madrid', timeZoneName: 'short' })) ? 2 : 1;
    return new Date(Date.UTC(f.getUTCFullYear(), f.getUTCMonth(), f.getUTCDate(), +m[1] - off, +m[2]));
  }

  var css = document.createElement('style');
  css.textContent =
    '.cielo{position:absolute;inset:0;pointer-events:none;transition:opacity 50s linear}' +
    '.cielo-oro{background:linear-gradient(180deg,rgba(255,150,60,1) 0%,rgba(255,125,45,.85) 45%,rgba(230,100,40,.6) 100%);mix-blend-mode:overlay}' +
    '.cielo-ocaso{background:linear-gradient(180deg,#5b4a8f 0%,#b5607a 42%,#f08a5d 70%,#3b2f4a 100%);mix-blend-mode:soft-light}' +
    '.cielo-noche{background:linear-gradient(180deg,#071433 0%,#0e2350 45%,#16264a 100%);mix-blend-mode:multiply}' +
    '.cielo-estrellas{-webkit-mask-image:linear-gradient(180deg,#000 0%,#000 22%,transparent 42%);mask-image:linear-gradient(180deg,#000 0%,#000 22%,transparent 42%)}' +
    '.cielo-estrellas i{position:absolute;width:2px;height:2px;border-radius:50%;background:#fff;box-shadow:0 0 4px rgba(255,255,255,.9)}' +
    'header.hero img{transition:filter 50s linear}' +
    '.cielo-escena{filter:drop-shadow(0 0 10px rgba(255,170,80,.55))}' +
    '.cielo-luces .lit{position:absolute;inset:0;background-size:100% 100%;filter:sepia(.6) saturate(1.7) hue-rotate(-10deg) brightness(1.08) contrast(1.08)}' +
    '.cielo-luces .ventana{position:absolute;width:3px;height:4px;border-radius:1px;background:#ffd58a;box-shadow:0 0 6px 2px rgba(255,190,100,.75);opacity:0;transition:opacity 4s ease}' +
    '.cielo-luces .ventana.on{opacity:1}';
  document.head.appendChild(css);

  var ultimo = img;
  function capa(cls) { var d = document.createElement('div'); d.className = 'cielo ' + cls; d.style.opacity = 0; d.setAttribute('aria-hidden', 'true'); ultimo.insertAdjacentElement('afterend', d); ultimo = d; return d; }
  var noche = capa('cielo-noche'), ocaso = capa('cielo-ocaso'), oro = capa('cielo-oro'), luces = capa('cielo-luces'), estrellas = capa('cielo-estrellas');

  // Iluminación de edificios: la propia foto, en tono cálido, recortada con la silueta de cada edificio.
  // Coordenadas en % de la foto original (portada.jpg, 1672×941). [polígono, intensidad]
  var SILUETAS = [
    // Catedral: naves y fachada
    ['68 53,68 46,70 44.5,73.9 44,78.1 44,83.8 44,86.6 44,89 44.5,92.5 46,93 53', 1],
    // cúpula con linterna
    ['73.9 44.5,73.9 39.5,74.3 37.6,75 36.4,75.7 35.9,75.75 33.6,76 31.9,76.25 33.6,76.3 35.9,77 36.4,77.7 37.6,78.1 39.5,78.1 44.5', 1],
    // campanario
    ['83.8 44.5,83.8 34,84.3 33.2,84.45 30.6,84.9 29.6,85.05 26.9,85.25 26.9,85.4 29.6,85.85 30.6,86 33.2,86.5 34,86.6 44.5', 1],
    ['43.3 64,43.3 46,48 46,48 64', .95],                                      // torre del Alcázar
    ['47.5 66,47.5 53,53.5 53,53.5 47.5,60 47.5,60 53,69 51.5,69 66', .9],    // murallas y torre central
    ['69 64,69 55,77.5 55,77.5 64', .75]                                       // lienzo derecho
  ];
  // halos suaves sobre el caserío: [x, y, ancho, alto, intensidad]
  var HALOS = [[45.5, 82, 20, 18, .45], [61.5, 77, 17, 13, .4], [18, 62, 26, 14, .22], [86, 60, 16, 10, .22]];
  var ZONAS_VENTANAS = [[0, 44, 54, 72, 46], [52, 70, 62, 70, 8], [74, 96, 54, 66, 12], [39, 56, 78, 88, 6]];
  var escena = document.createElement('div'); escena.className = 'cielo-escena'; luces.appendChild(escena);
  function pieza(clip, mask, op) {
    var d = document.createElement('i'); d.className = 'lit';
    d.style.backgroundImage = 'url("' + img.getAttribute('src') + '")';
    if (clip) d.style.clipPath = clip;
    d.style.webkitMaskImage = d.style.maskImage = mask;
    d.style.opacity = op; escena.appendChild(d);
  }
  SILUETAS.forEach(function (sl) {
    var pts = sl[0].split(',').map(function (p) { return p.trim().split(' ').map(Number); });
    var ymax = Math.max.apply(null, pts.map(function (c) { return c[1]; }));
    pieza('polygon(' + pts.map(function (c) { return c[0] + '% ' + c[1] + '%'; }).join(',') + ')',
          'linear-gradient(180deg,#000 ' + (ymax - 5) + '%,transparent ' + ymax + '%)', sl[1]);   // borde inferior difuminado
  });
  HALOS.forEach(function (h) {
    pieza(null, 'radial-gradient(ellipse ' + (h[2] / 2) + '% ' + (h[3] / 2) + '% at ' + h[0] + '% ' + h[1] + '%,#000 0%,rgba(0,0,0,.6) 45%,transparent 100%)', h[4]);
  });
  var ventanas = [];
  ZONAS_VENTANAS.forEach(function (z) {
    for (var k = 0; k < z[4]; k++) {
      var w = document.createElement('b'); w.className = 'ventana';
      w.style.left = (z[0] + Math.random() * (z[1] - z[0])).toFixed(2) + '%';
      w.style.top = (z[2] + Math.random() * (z[3] - z[2])).toFixed(2) + '%';
      w.umbral = Math.random();             // cada ventana se enciende a su momento
      escena.appendChild(w); ventanas.push(w);
    }
  });
  // La escena reproduce el encuadre de la foto (object-fit:cover, object-position 65% center)
  function encuadrar() {
    var W = hero.clientWidth, H = hero.clientHeight, iw = img.naturalWidth || 1672, ih = img.naturalHeight || 941;
    var k = Math.max(W / iw, H / ih), w = iw * k, h = ih * k;
    escena.style.cssText = 'position:absolute;left:' + ((W - w) * 0.65) + 'px;top:' + ((H - h) * 0.5) + 'px;width:' + w + 'px;height:' + h + 'px';
  }
  encuadrar(); window.addEventListener('resize', encuadrar); if (!img.complete) img.addEventListener('load', encuadrar);
  for (var k = 0; k < 90; k++) {
    var s = document.createElement('i');
    s.style.left = (Math.random() * 100).toFixed(2) + '%'; s.style.top = (Math.random() * 40).toFixed(2) + '%';
    s.style.opacity = (0.35 + Math.random() * 0.65).toFixed(2);
    if (Math.random() < .15) { s.style.width = s.style.height = '3px'; }
    estrellas.appendChild(s);
  }

  function limitar(x) { return Math.max(0, Math.min(1, x)); }
  function aplicar(instantaneo) {
    var h = alturaSol(ahora());
    // Hora dorada: sol entre 12° y 0°; crepúsculo: 0° a −8°; noche cerrada por debajo de −12°
    var vOro = h >= 12 ? 0 : h >= 0 ? (12 - h) / 12 : limitar(1 - (-h) / 4);
    var vOcaso = h >= 3 ? 0 : h >= -4 ? (3 - h) / 7 : limitar(1 - (-4 - h) / 8);
    var vNoche = limitar((-h - 0) / 12);           // 0 al ponerse el sol, 1 a −12°
    var vEstr = limitar((-h - 6) / 8);             // aparecen pasado el crepúsculo civil
    var vLuces = limitar((1 - h) / 9);             // se encienden desde la puesta de sol (≈ +1°) hasta −8°
    if (instantaneo) [noche, ocaso, oro, luces, estrellas, img].forEach(function (el) { el.style.transition = 'none'; });
    oro.style.opacity = (vOro * 0.55).toFixed(3);
    ocaso.style.opacity = (vOcaso * 0.8).toFixed(3);
    noche.style.opacity = (vNoche * 0.78).toFixed(3);
    estrellas.style.opacity = (vEstr * 0.9).toFixed(3);
    luces.style.opacity = (vLuces * 0.85).toFixed(3);
    ventanas.forEach(function (w) { w.classList.toggle('on', vLuces > 0.08 && w.umbral < vLuces * 1.1); });
    img.style.filter = 'saturate(' + (1 - vNoche * 0.4 + vOro * 0.15).toFixed(3) + ') brightness(' + (1 - vNoche * 0.22).toFixed(3) + ')';
    hero.setAttribute('data-sol', h.toFixed(1));
    if (instantaneo) setTimeout(function () { [noche, ocaso, oro, luces, estrellas, img].forEach(function (el) { el.style.transition = ''; }); }, 50);
  }
  aplicar(true);
  setInterval(function () { aplicar(false); }, 60000);
})();
