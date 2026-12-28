"""The profile poster's layout and animation. All behavior is local and self-contained."""
from profile import LIGHTS

SCENE_CSS = '''
.poster .scene { cursor: pointer; user-select: none; -webkit-user-select: none; outline: none; }
.scene:hover .auraglow { animation-play-state: paused; }
.poster .scene .ringeffect { opacity: 0; }
.poster .scene:hover .ringeffect, .poster .scene.is-tapped .ringeffect { opacity: 1; }
.poster .scene:focus-visible { outline: 2px solid #ffd394; outline-offset: -4px; }
@media (prefers-reduced-motion: reduce) { .pulse { display: none; } }
'''

INTERACTION = '''
(function () {
  var root = document.querySelector('.poster');
  if (!root) return;
  var live = document.querySelector('#live-copy');
  var insideOwnPoster = !!document.querySelector('.poster .scene');
  if (!insideOwnPoster) live = null;
  var scene = root.querySelector('.scene');
  var rim = root.querySelector('.ringeffect');
  var plate = root.querySelector('.mainstage');
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  var previous = performance.now();
  var turn = 0;
  var press = 0;
  var glow = 0;
  var active = false;
  var isOver = false;
  var raf = 0;
  var targetTurn = 0;
  function render(now) {
    raf = 0;
    var dt = Math.min((now - previous) / 1000, 0.045);
    previous = now;
    turn += (targetTurn - turn) * Math.min(1, dt * 9);
    press *= Math.exp(-dt * 2.8);
    if (isOver) glow = Math.min(1, glow + dt * 2.5);
    else glow *= Math.exp(-dt * 5);
    root.style.setProperty('--turn', turn.toFixed(4));
    root.style.setProperty('--press', press.toFixed(4));
    root.style.setProperty('--punch', glow.toFixed(4));
    if (rim) rim.style.opacity = String(Math.min(1, glow + press * .45));
    if (scene) scene.style.filter = (glow > .2 || press > .1) ? 'drop-shadow(0 0 ' + (11 + glow * 17 + press * 10).toFixed(1) + 'px rgba(255,116,158,.34))' : '';
    if (plate) plate.style.transform = 'rotate(' + (turn * 9).toFixed(3) + 'deg) scale(' + (1 - press * .032).toFixed(4) + ')';
    if (active && ((!reduced.matches && Math.abs(targetTurn - turn) > .006) || press > .003 || glow > .003)) {
      if (!raf) raf = requestAnimationFrame(render);
    }
  }
  function wake() { if (!raf && !reduced.matches) raf = requestAnimationFrame(render); }
  function open(target) {
    var href = target.getAttribute('data-knock-href');
    if (href) window.open(href, '_blank', 'noopener,noreferrer');
  }
  if (scene) {
    scene.addEventListener('mouseenter', function (event) {
      var at = event.target;
      if (at !== scene && !scene.contains(at)) return;
      isOver = true;
      glow = Math.max(glow, .36);
      wake();
    });
    scene.addEventListener('mouseleave', function () { isOver = false; wake(); });
    scene.addEventListener('click', function (event) {
      if (event.target !== scene && !scene.contains(event.target)) return;
      var now = performance.now();
      var tap = event.detail;
      var rhythm = now - render.last < 750 ? render.drums % 3 + 1 : 1;
      render.drums = rhythm;
      render.last = now;
      targetTurn = rhythm * 9;
      press = 1;
      glow = 1;
      scene.classList.add('is-tapped');
      scene.setAttribute('aria-pressed', String(rhythm === 3));
      if (live) live.textContent = ['咚。敲一下。把想法做成真实的东西。', '咚，咚。两下。故事开始了。', '咚，咚，咚。三下。门开了。'][rhythm - 1];
      wake();
      if (tap && !root.classList.contains('poster') && root.tagName.toLowerCase() === 'svg' && !root.closest('.play')) open(root);
    });
    var keyTarget = scene.parentNode;
    keyTarget.addEventListener('keydown', function (event) {
      if (event.key !== ' ' && event.key !== 'Enter') return;
      event.preventDefault();
      var now = performance.now();
      var rhythm = now - render.last < 750 ? render.drums % 3 + 1 : 1;
      render.last = now;
      render.drums = rhythm;
      targetTurn = rhythm * 9;
      press = 1; glow = 1;
      scene.classList.add('is-tapped');
      scene.setAttribute('aria-pressed', String(rhythm === 3));
      if (live) live.textContent = ['咚。敲一下。把想法做成真实的东西。', '咚，咚。两下。故事开始了。', '咚，咚，咚。三下。门开了。'][rhythm - 1];
      wake();
      if (!root.classList.contains('poster')) open(root);
    });
  }
  var stillMotion = function () {
    active = !reduced.matches;
    if (!active) {
      if (raf) cancelAnimationFrame(raf);
      raf = 0;
      ['--turn', '--press', '--punch'].forEach(function(n) { root.style.removeProperty(n); });
      if (rim) rim.style.opacity = '';
      if (plate) plate.style.transform = '';
      if (scene) { scene.classList.remove('is-tapped'); scene.style.filter = ''; }
    }
    wake();
  };
  if (reduced.addEventListener) reduced.addEventListener('change', stillMotion);
  else if (reduced.addListener) reduced.addListener(stillMotion);
  stillMotion();
})();
'''
