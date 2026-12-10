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
    'header.hero img{transition:filter 50s linear}';
  document.head.appendChild(css);

  function capa(cls) { var d = document.createElement('div'); d.className = 'cielo ' + cls; d.style.opacity = 0; d.setAttribute('aria-hidden', 'true'); img.insertAdjacentElement('afterend', d); return d; }
  var noche = capa('cielo-noche'), ocaso = capa('cielo-ocaso'), oro = capa('cielo-oro'), estrellas = capa('cielo-estrellas');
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
    if (instantaneo) [noche, ocaso, oro, estrellas, img].forEach(function (el) { el.style.transition = 'none'; });
    oro.style.opacity = (vOro * 0.55).toFixed(3);
    ocaso.style.opacity = (vOcaso * 0.8).toFixed(3);
    noche.style.opacity = (vNoche * 0.78).toFixed(3);
    estrellas.style.opacity = (vEstr * 0.9).toFixed(3);
    img.style.filter = 'saturate(' + (1 - vNoche * 0.4 + vOro * 0.15).toFixed(3) + ') brightness(' + (1 - vNoche * 0.22).toFixed(3) + ')';
    hero.setAttribute('data-sol', h.toFixed(1));
    if (instantaneo) setTimeout(function () { [noche, ocaso, oro, estrellas, img].forEach(function (el) { el.style.transition = ''; }); }, 50);
  }
  aplicar(true);
  setInterval(function () { aplicar(false); }, 60000);
})();
