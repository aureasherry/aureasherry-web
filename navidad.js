/* Decoración navideña de aureasherry.com
   Se activa sola del 1 de diciembre al 6 de enero (Reyes). El resto del año no hace nada.
   Para probarla fuera de fechas: añade ?navidad a la URL. */
(function () {
  var hoy = new Date(), m = hoy.getMonth(), d = hoy.getDate();
  var enFechas = m === 11 || (m === 0 && d <= 6);
  if (!enFechas && location.search.indexOf('navidad') < 0) return;

  var quieto = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var movil = window.innerWidth < 700;
  var anio = m === 11 ? hoy.getFullYear() + 1 : hoy.getFullYear();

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
    '@media(prefers-reduced-motion:reduce){.xm-lights i{animation:none}#xm-card{transition:none}}';
  document.head.appendChild(css);

  function iniciar() {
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
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar); else iniciar();
})();
