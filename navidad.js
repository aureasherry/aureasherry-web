/* Decoración navideña de aureasherry.com
   Activa del 1 de diciembre a las 00:00 al 6 de enero a las 23:59:59, hora de España peninsular
   (Europe/Madrid), sea cual sea el huso horario del visitante. Fuera de esas fechas no hace nada.
   Si alguien tiene la web abierta al llegar la hora de fin, la decoración se retira sola.
   Para probarla fuera de fechas: añade ?navidad a la URL. */
(function () {
  var ahora = new Date();
  // Fecha actual en Madrid
  var m, d, y;
  try {
    var partes = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Madrid', year: 'numeric', month: 'numeric', day: 'numeric' }).formatToParts(ahora);
    partes.forEach(function (p) { if (p.type === 'month') m = +p.value - 1; if (p.type === 'day') d = +p.value; if (p.type === 'year') y = +p.value; });
  } catch (e) { m = ahora.getMonth(); d = ahora.getDate(); y = ahora.getFullYear(); }
  var forzado = location.search.indexOf('navidad') >= 0;
  var enFechas = m === 11 || (m === 0 && d <= 6);
  if (!enFechas && !forzado) return;
  // Fin: 7 de enero 00:00 en Madrid = 6 de enero 23:00 UTC (en enero Madrid está en UTC+1)
  var finUTC = Date.UTC(m === 11 ? y + 1 : y, 0, 6, 23, 0, 0);

  var apagado = false;
  var quieto = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var movil = window.innerWidth < 700;
  var anio = m === 11 ? y + 1 : y;

  var css = document.createElement('style');
  css.textContent =
    '.xm-lights{position:absolute;left:0;right:0;bottom:-9px;height:16px;pointer-events:none;z-index:2;display:flex;justify-content:space-around;padding:0 2%}' +
    '.xm-lights.top{position:fixed;top:0;bottom:auto;z-index:60}' +
    '.xm-lights::before{content:"";position:absolute;left:0;right:0;top:3px;height:9px;border-bottom:1px solid rgba(120,100,60,.35);border-radius:0 0 50% 50%/0 0 100% 100%}' +
    '.xm-lights i{position:relative;width:7px;height:10px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;margin-top:5px;background:#F3D58A;box-shadow:0 0 8px 2px rgba(243,213,138,.75);animation:xm-tw 2.4s ease-in-out infinite}' +
    '.xm-lights i:nth-child(3n){background:#fff6e0;box-shadow:0 0 8px 2px rgba(255,246,224,.8);animation-delay:.8s}' +
    '.xm-lights i:nth-child(3n+1){background:#E6B65C;box-shadow:0 0 8px 2px rgba(230,182,92,.7);animation-delay:1.6s}' +
    '.xm-lights i:nth-child(even){margin-top:8px}' +
    '@keyframes xm-tw{0%,100%{opacity:1}50%{opacity:.35}}' +
    '#xm-snow{position:fixed;top:0;left:0;width:100vw;height:100vh;pointer-events:none;z-index:45;opacity:0;transition:opacity 2s}#xm-snow.on{opacity:1}' +
    '#xm-card{position:fixed;left:20px;bottom:20px;z-index:9998;max-width:min(340px,calc(100vw - 110px));background:#141414;color:#f1eee7;border-radius:18px;padding:18px 20px 16px;box-shadow:0 20px 50px rgba(0,0,0,.3);font-family:Inter,sans-serif;font-size:.86rem;line-height:1.5;opacity:0;transform:translateY(16px);transition:opacity .6s,transform .6s}' +
    '#xm-card.on{opacity:1;transform:none}' +
    '#xm-card b{display:block;font-family:Fraunces,serif;font-weight:400;font-size:1.25rem;color:#E9CF98;margin-bottom:4px}' +
    '#xm-card a{color:#E9CF98;border-bottom:1px solid rgba(233,207,152,.4);display:inline-block;margin-top:8px}' +
    '#xm-card button{position:absolute;top:8px;right:10px;background:none;border:0;color:#9d978c;font-size:1.2rem;cursor:pointer;line-height:1;padding:4px}' +
    '#xm-card button:hover{color:#fff}' +
    '#xm-card.mini{left:12px;bottom:16px;padding:10px 34px 10px 14px;border-radius:100px;font-size:.78rem;max-width:calc(100vw - 100px)}' +
    '#xm-card.mini b{display:inline;font-size:1rem;margin:0 6px 0 0}#xm-card.mini button{top:50%;transform:translateY(-50%);right:8px}' +
    '@media(max-width:480px){.xm-lights i{width:6px;height:8px}}' +
    '.xm-hw{position:relative;display:inline-block;line-height:0}' +
    '.xm-hat{position:absolute;pointer-events:none;z-index:3;transform-origin:30% 85%;filter:drop-shadow(0 2px 2px rgba(0,0,0,.25))}' +
    '.xm-hat svg{display:block;width:100%;height:auto}' +
    '#as-btn .xm-hat{width:44px;left:-4px;top:-22px;transform:rotate(-18deg)}' +
    '@media(prefers-reduced-motion:reduce){.xm-lights i{animation:none}#xm-card{transition:none}}';
  document.head.appendChild(css);

  var GORRO = '<svg viewBox="0 0 120 92" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">' +
    '<defs><linearGradient id="xmr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D33A3F"/><stop offset="1" stop-color="#8E1B20"/></linearGradient></defs>' +
    '<path d="M14 74 C20 44 44 16 76 12 C96 10 110 22 108 44 C102 36 94 33 86 36 C76 41 72 56 74 74 Z" fill="url(#xmr)"/>' +
    '<path d="M44 30 C58 20 72 16 84 17" stroke="#fff" stroke-opacity=".18" stroke-width="5" fill="none" stroke-linecap="round"/>' +
    '<rect x="4" y="66" width="86" height="22" rx="11" fill="#FBF7F0"/>' +
    '<rect x="4" y="66" width="86" height="22" rx="11" fill="none" stroke="#e4dccd" stroke-width="2"/>' +
    '<circle cx="107" cy="50" r="12" fill="#FBF7F0" stroke="#e4dccd" stroke-width="2"/></svg>';

  // Coloca el gorro sobre el vértice de la «A» del monograma.
  // apex: posición horizontal del vértice (fracción del ancho); alto: fracción de la imagen que ocupa el monograma.
  function gorroEnLogo(img, apex, alto) {
    if (!img || img.closest('.xm-hw')) return;
    var w = document.createElement('span'); w.className = 'xm-hw';
    img.parentNode.insertBefore(w, img); w.appendChild(img);
    var h = document.createElement('span'); h.className = 'xm-hat'; h.innerHTML = GORRO; w.appendChild(h);
    function colocar() {
      var ih = img.getBoundingClientRect().height || img.offsetHeight, iw = img.getBoundingClientRect().width || img.offsetWidth;
      if (!ih) return;
      var mono = ih * alto, hw = mono * 0.72;
      h.style.width = hw + 'px';
      h.style.left = (iw * apex - hw * 0.42) + 'px';
      h.style.top = (-hw * 0.52) + 'px';
      h.style.transform = 'rotate(-14deg)';
    }
    if (img.complete) colocar(); else img.addEventListener('load', colocar);
    window.addEventListener('resize', colocar);
  }

  function gorroEnAsistente() {
    var intentos = 0;
    (function buscar() {
      var b = document.getElementById('as-btn');
      if (b) { if (!b.querySelector('.xm-hat')) { var h = document.createElement('span'); h.className = 'xm-hat'; h.innerHTML = GORRO; b.appendChild(h); } return; }
      if (++intentos < 40) setTimeout(buscar, 250);
    })();
  }

  function iniciar() {
    // 0. Gorros de Papá Noel: logo y asistente
    document.querySelectorAll('nav .logo img[src*="logo-as"]').forEach(function (i) { gorroEnLogo(i, 0.37, 1); });
    document.querySelectorAll('header img[src="logo.png"]').forEach(function (i) { gorroEnLogo(i, 0.37, 0.68); });
    gorroEnAsistente();

    // 1. Guirnalda de luces bajo el menú
    var nav = document.querySelector('nav');
    var g = document.createElement('div');
    g.className = 'xm-lights' + (nav ? '' : ' top');
    g.setAttribute('aria-hidden', 'true');
    var n = movil ? 14 : 34;
    for (var k = 0; k < n; k++) {
      var b = document.createElement('i');
      b.style.animationDelay = (k * 0.17 % 2.4).toFixed(2) + 's';
      g.appendChild(b);
    }
    if (nav) { if (getComputedStyle(nav).position === 'static') nav.style.position = 'relative'; nav.appendChild(g); }
    else document.body.appendChild(g);

    // 2. Nevada ligera (no en «reducir movimiento»)
    if (!quieto) {
      var arrancar = function () {
      if (apagado) return;
      var cv = document.createElement('canvas'); cv.id = 'xm-snow'; cv.setAttribute('aria-hidden', 'true');
      document.body.appendChild(cv);
      var ctx = cv.getContext('2d'), W, H, dpr = Math.min(window.devicePixelRatio || 1, 2), copos = [];
      function medir() { W = window.innerWidth; H = window.innerHeight; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
      medir(); window.addEventListener('resize', medir);
      var total = movil ? 18 : 40;
      for (var c = 0; c < total; c++) copos.push({
        x: Math.random() * W, y: Math.random() * H, r: 1 + Math.random() * 2.4,
        v: .25 + Math.random() * .55, o: Math.random() * Math.PI * 2, oro: Math.random() < .35,
        a: .35 + Math.random() * .45
      });
      (function paso() {
        if (apagado) return;
        if (!document.hidden) {
          ctx.clearRect(0, 0, W, H);
          for (var i = 0; i < copos.length; i++) {
            var p = copos[i];
            p.y += p.v; p.o += .01; p.x += Math.sin(p.o) * .3;
            if (p.y > H + 5) { p.y = -5; p.x = Math.random() * W; }
            ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
            ctx.fillStyle = p.oro ? 'rgba(233,207,152,' + p.a + ')' : 'rgba(255,255,255,' + (p.a + .1) + ')';
            ctx.shadowColor = 'rgba(0,0,0,.12)'; ctx.shadowBlur = 2;
            ctx.fill();
          }
        }
        requestAnimationFrame(paso);
      })();
      cv.classList.add('on');
      };
      // empieza cuando la página ya ha cargado y terminado sus animaciones de entrada
      var tarde = function () { setTimeout(arrancar, 2500); };
      if (document.readyState === 'complete') tarde(); else window.addEventListener('load', tarde);
    }

    // 3. Felicitación (una vez por visita)
    var visto = false;
    try { visto = sessionStorage.getItem('xm-card') === '1'; } catch (e) {}
    if (!visto) {
      var card = document.createElement('div'); card.id = 'xm-card'; card.setAttribute('role', 'status');
      var enZambomba = /zambomba/.test(location.pathname);
      if (movil) {
        card.className = 'mini';
        card.innerHTML = '<button type="button" aria-label="Cerrar">×</button><b>Felices fiestas</b>y próspero ' + anio + ' · Aurea Sherry';
      } else {
        card.innerHTML = '<button type="button" aria-label="Cerrar">×</button><b>Felices fiestas</b>' +
          'Todo el equipo de Aurea Sherry os desea una feliz Navidad y un próspero ' + anio + '.' +
          (enZambomba ? '' : '<br><a href="zambomba-jerez.html">Vive la Navidad en Jerez: la Zambomba →</a>');
      }
      document.body.appendChild(card);
      function cerrar() { card.classList.remove('on'); setTimeout(function () { card.remove(); }, 700); try { sessionStorage.setItem('xm-card', '1'); } catch (e) {} }
      card.querySelector('button').onclick = cerrar;
      setTimeout(function () { card.classList.add('on'); }, 1800);
      setTimeout(cerrar, movil ? 8000 : 16000);
    }
  }
  function retirar() {
    apagado = true;
    ['.xm-lights', '#xm-snow', '#xm-card', '.xm-hat'].forEach(function (sel) {
      document.querySelectorAll(sel).forEach(function (el) { el.remove(); });
    });
    document.querySelectorAll('.xm-hw').forEach(function (w) { var i = w.querySelector('img'); if (i) w.parentNode.insertBefore(i, w); w.remove(); });
    css.remove();
  }
  if (!forzado) {
    var falta = finUTC - Date.now();
    if (falta <= 0) return;
    if (falta < 2147483647) setTimeout(retirar, falta);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar); else iniciar();
})();
