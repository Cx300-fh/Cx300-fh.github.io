// copy the email address
document.querySelectorAll('[data-copy]').forEach(function (b) {
  b.addEventListener('click', function () {
    var s = b.parentElement.querySelector('[role="status"]');
    navigator.clipboard.writeText(b.dataset.copy).then(function () { s.textContent = 'Copied.'; },
      function () { s.textContent = 'Could not copy. Please select the address above.'; });
    setTimeout(function () { s.textContent = ''; }, 3500);
  });
});

// gallery: a print opens large; click outside, the button or Esc closes it
(function () {
  var links = document.querySelectorAll('[data-zoom]');
  if (!links.length || !window.HTMLDialogElement) return;
  var d = document.createElement('dialog');
  d.className = 'lightbox';
  d.innerHTML = '<img alt=""><form method="dialog"><button>Close</button></form>';
  document.body.appendChild(d);
  links.forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      var img = d.querySelector('img');
      img.src = a.href; img.alt = a.querySelector('img').alt;
      d.showModal();
    });
  });
  d.addEventListener('click', function (e) { if (e.target === d) d.close(); });
})();

// the desk
(function () {
  var desk = document.querySelector('[data-desk]');
  if (!desk) return;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var things = [].slice.call(desk.querySelectorAll('.thing'));

  // once per visit, the things are set down one after another
  if (!reduce && things[0].animate) {
    var seen = false;
    try { seen = sessionStorage.getItem('desk'); sessionStorage.setItem('desk', '1'); } catch (e) {}
    if (!seen) {
      var lift = desk.offsetWidth * 0.03;
      things.forEach(function (el, i) {
        var a = (i % 2 ? 1 : -1) * (4 + (i % 5) * 2);
        el.animate([{ opacity: 0, scale: '1.16', rotate: a + 'deg', translate: '0 ' + (-lift) + 'px' }, { opacity: 1, offset: 0.6 }, {}],
          { duration: 620, delay: 120 + i * 38, easing: 'cubic-bezier(.2,.9,.3,1.12)', fill: 'backwards' });
      });
    }
  }

  // with a mouse, everything can be picked up, thrown and put back. A short click on a paper still opens its page.
  if (!window.matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  desk.classList.add('live');
  var tidy = desk.querySelector('[data-tidy]'), shuffle = desk.querySelector('[data-shuffle]'), top = 30, raf = 0;

  // depth: taller things shift a little against the pointer
  if (!reduce) desk.addEventListener('pointermove', function (e) {
    if (raf) return;
    raf = requestAnimationFrame(function () {
      raf = 0;
      var r = desk.getBoundingClientRect();
      desk.style.setProperty('--px', ((e.clientX - r.left) / r.width - 0.5).toFixed(3));
      desk.style.setProperty('--py', ((e.clientY - r.top) / r.height - 0.5).toFixed(3));
    });
  });

  things.forEach(function (el) {
    var sx, sy, lx, ly, lt = 0, ox = 0, oy = 0, dx = 0, dy = 0, vx = 0, vy = 0, moved = false, coast = 0, turns = 0;
    var kind = el.dataset.kind, spinEl = el.querySelector('.spin');
    function place() {
      el.style.setProperty('--dx', dx + 'px'); el.style.setProperty('--dy', dy + 'px');
      if (kind === 'ball') spinEl.style.setProperty('--spin', (dx / (el.offsetWidth / 2) * 57.3) + 'deg');   // a ball rolls as far as it travels
    }
    function glide() {                               // let go while moving and it slides on, slowing down
      var last = performance.now();
      coast = requestAnimationFrame(function step(now) {
        var dt = Math.min(32, now - last); last = now;
        dx += vx * dt; dy += vy * dt;
        var f = Math.pow(0.994, dt); vx *= f; vy *= f;
        var r = el.getBoundingClientRect(), d = desk.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2;
        if ((cx < d.left && vx < 0) || (cx > d.right && vx > 0)) vx = -vx * 0.4;
        if ((cy < d.top && vy < 0) || (cy > d.bottom && vy > 0)) vy = -vy * 0.4;
        place();
        if (Math.abs(vx) + Math.abs(vy) > 0.02) coast = requestAnimationFrame(step);
      });
    }
    el.addEventListener('dragstart', function (e) { e.preventDefault(); });
    el.addEventListener('pointerdown', function (e) {
      if (e.button !== 0) return;
      cancelAnimationFrame(coast);
      sx = lx = e.clientX; sy = ly = e.clientY; lt = e.timeStamp; vx = vy = 0; ox = dx; oy = dy; moved = false;
      el.classList.remove('back'); el.classList.add('held'); el.style.zIndex = ++top;
      el.setPointerCapture(e.pointerId);
    });
    el.addEventListener('pointermove', function (e) {
      if (!el.classList.contains('held')) return;
      dx = ox + e.clientX - sx; dy = oy + e.clientY - sy;
      var dt = Math.max(1, e.timeStamp - lt);
      vx = 0.7 * vx + 0.3 * (e.clientX - lx) / dt; vy = 0.7 * vy + 0.3 * (e.clientY - ly) / dt;
      lx = e.clientX; ly = e.clientY; lt = e.timeStamp;
      if (Math.abs(e.clientX - sx) + Math.abs(e.clientY - sy) > 5) moved = true;
      el.style.setProperty('--tilt', Math.max(-7, Math.min(7, vx * 5)) + 'deg');      // it swings a little as it is carried
      place();
    });
    function drop(e) {
      if (!el.classList.contains('held')) return;
      el.classList.remove('held'); el.style.setProperty('--tilt', '0deg');
      if (moved && tidy) tidy.hidden = false;
      if (e.timeStamp - lt > 80) vx = vy = 0;         // it was held still before letting go
      if (!reduce && moved && Math.abs(vx) + Math.abs(vy) > 0.25) glide();
    }
    el.addEventListener('pointerup', drop); el.addEventListener('pointercancel', drop);
    el.addEventListener('click', function (e) { if (moved) { e.preventDefault(); moved = false; } });
    if (kind === 'record') el.addEventListener('click', function () {                   // a short click gives the record a turn
      turns += 360; spinEl.style.transition = 'transform 1.6s cubic-bezier(.3,.6,.2,1)'; spinEl.style.setProperty('--spin', turns + 'deg');
    });
    el._move = function (x, y, tilt) {
      cancelAnimationFrame(coast); vx = vy = 0; dx = ox = x; dy = oy = y;
      el.classList.add('back'); el.style.setProperty('--tilt', tilt + 'deg'); place();
    };
  });

  if (shuffle) shuffle.addEventListener('click', function () {
    var s = desk.offsetWidth * 0.045;
    things.forEach(function (el) {
      if (el.tagName === 'A' && !el.dataset.kind) return;                  // the papers that are links stay where they are
      el._move((Math.random() * 2 - 1) * s, (Math.random() * 2 - 1) * s, Math.random() * 16 - 8);
      el.style.zIndex = 10 + Math.floor(Math.random() * 15);
    });
    if (tidy) tidy.hidden = false;
  });
  if (tidy) tidy.addEventListener('click', function () {
    things.forEach(function (el) { el._move(0, 0, 0); el.style.zIndex = ''; });
    tidy.hidden = true; top = 30;
  });
})();
