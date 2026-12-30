// copy the email address
document.querySelectorAll('[data-copy]').forEach(function (b) {
  b.addEventListener('click', function () {
    var s = b.parentElement.querySelector('[role="status"]');
    navigator.clipboard.writeText(b.dataset.copy).then(function () { s.textContent = 'Copied.'; },
      function () { s.textContent = 'Could not copy. Please select the address above.'; });
    setTimeout(function () { s.textContent = ''; }, 3500);
  });
});

// the desk: with a mouse, everything on it can be picked up and moved. A short click on a paper still opens its page.
(function () {
  var desk = document.querySelector('[data-desk]');
  if (!desk || !window.matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  desk.classList.add('live');
  var tidy = desk.querySelector('[data-tidy]'), top = 30;
  desk.querySelectorAll('.thing').forEach(function (el) {
    var sx, sy, ox = 0, oy = 0, dx = 0, dy = 0, moved = false, spin = 0, kind = el.dataset.kind;
    el.addEventListener('dragstart', function (e) { e.preventDefault(); });
    el.addEventListener('pointerdown', function (e) {
      if (e.button !== 0) return;
      sx = e.clientX; sy = e.clientY; moved = false;
      el.classList.remove('back'); el.classList.add('held'); el.style.zIndex = ++top;
      el.setPointerCapture(e.pointerId);
    });
    el.addEventListener('pointermove', function (e) {
      if (!el.classList.contains('held')) return;
      dx = ox + e.clientX - sx; dy = oy + e.clientY - sy;
      if (Math.abs(e.clientX - sx) + Math.abs(e.clientY - sy) > 5) moved = true;
      el.style.setProperty('--dx', dx + 'px'); el.style.setProperty('--dy', dy + 'px');
      if (kind === 'ball') {                       // a ball rolls as far as it travels
        var r = el.offsetWidth / 2; spin = dx / r * 57.3;
        el.querySelector('.spin').style.setProperty('--spin', spin + 'deg');
      }
    });
    function drop() {
      if (!el.classList.contains('held')) return;
      el.classList.remove('held'); ox = dx; oy = dy;
      if (moved && tidy) tidy.hidden = false;
    }
    el.addEventListener('pointerup', drop); el.addEventListener('pointercancel', drop);
    el.addEventListener('click', function (e) { if (moved) { e.preventDefault(); moved = false; } });
    if (kind === 'record') {                       // a short click on the record gives it a turn
      el.addEventListener('click', function () {
        spin += 360; var img = el.querySelector('.spin');
        img.style.transition = 'transform 1.6s cubic-bezier(.3,.6,.2,1)'; img.style.setProperty('--spin', spin + 'deg');
      });
    }
    el._reset = function () {
      ox = oy = dx = dy = 0; el.classList.add('back'); el.style.zIndex = '';
      el.style.setProperty('--dx', '0px'); el.style.setProperty('--dy', '0px');
      if (kind === 'ball') { spin = 0; el.querySelector('.spin').style.setProperty('--spin', '0deg'); }
    };
  });
  if (tidy) tidy.addEventListener('click', function () {
    desk.querySelectorAll('.thing').forEach(function (el) { el._reset(); }); tidy.hidden = true; top = 30;
  });
})();
