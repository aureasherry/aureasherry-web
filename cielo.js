/* Portada · línea de tiempo de 24 horas
   La foto de la portada cambia según la hora de España (Europe/Madrid): una imagen por hora
   (portada-horas/jerez-00.jpg … jerez-23.jpg) y, a lo largo de cada hora, se funde poco a poco
   con la de la hora siguiente, para que el paso de día a noche y de noche a día sea continuo.
   Para probar otra hora: añade ?hora=21:15 a la URL. */
(function () {
  var hero = document.querySelector('header.hero'); if (!hero) return;
  var base = hero.querySelector('img'); if (!base) return;
  var RUTA = 'portada-horas/jerez-';

  function ahora() {
    var m = location.search.match(/[?&]hora=(\d{1,2}):(\d{2})/);
    if (m) return { h: +m[1] % 24, min: +m[2] };
    try {
      var p = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Madrid', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' }).formatToParts(new Date());
      var r = {}; p.forEach(function (x) { if (x.type === 'hour') r.h = +x.value % 24; if (x.type === 'minute') r.min = +x.value; });
      return r;
    } catch (e) { var d = new Date(); return { h: d.getHours(), min: d.getMinutes() }; }
  }
  function src(h) { return RUTA + (h < 10 ? '0' : '') + h + '.jpg'; }

  // capa superior: la imagen de la hora siguiente, que va apareciendo a lo largo de la hora
  var sig = base.cloneNode(false);
  sig.removeAttribute('id'); sig.alt = base.alt || 'Vista de Jerez de la Frontera'; sig.setAttribute('aria-hidden', 'true');
  sig.style.opacity = 0;
  base.insertAdjacentElement('afterend', sig);

  var horaActual = -1;
  function fijar(o) { sig.style.transition = 'none'; sig.style.opacity = o; void sig.offsetWidth; sig.style.transition = 'opacity 60s linear'; }
  function aplicar(primera) {
    var t = ahora(), o = (t.min / 60).toFixed(3);
    if (t.h !== horaActual) {
      horaActual = t.h;
      base.src = src(t.h); sig.src = src((t.h + 1) % 24);
      new Image().src = src((t.h + 2) % 24);   // precarga la siguiente
      fijar(o);
    } else if (primera) fijar(o);
    else sig.style.opacity = o;
    hero.setAttribute('data-hora', t.h + ':' + (t.min < 10 ? '0' : '') + t.min);
  }
  aplicar(true);
  setInterval(function () { aplicar(false); }, 60000);
})();
