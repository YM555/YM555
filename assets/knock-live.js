/* 线上 GitHub README 只加载可静态呈现的 SVG。独立打开这张海报，
 * 即可用原始交互脚本给同一扇门环添加光晕、敲击和项目入口。
 */
(() => {
  'use strict';
  const project = 'https://github.com/YM555/knock';
  function start() {
    const art = document.querySelector('#knock-art');
    const scene = art && art.querySelector('.scene');
    const stage = art && art.querySelector('.mainstage');
    // 图稿的几何按局部坐标组织：门板旋转 -12° 后，暖色标牌起点是 584 310。
    const plate = stage && Array.from(stage.children).find(x => x.tagName.toLowerCase() === 'g' && (x.getAttribute('transform') || '').includes('translate(584 310)'));
    if (!scene || !stage || !plate) return;
    plate.dataset.base = plate.getAttribute('transform');
    stage.style.transformOrigin = '840px 303px';
    plate.style.transformOrigin = '584px 310px';
    plate.style.transformBox = 'view-box';
  const target = art.querySelector('[data-knock-href]') || scene;
  const live = document.querySelector('#live-copy');
  const quiet = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)');
  let glow = 0, turn = 0, press = 0, punch = 0, rhythm = 0, timer = 0, raf = 0, last = 0, hovering = false;
  const set = (key, value) => art.style.setProperty(key, String(value));
  const quietMotion = () => quiet && quiet.matches;
  function frame(now) {
    raf = 0;
    if (quietMotion()) return;
    const dt = Math.min(40, last ? now - last : 16) / 1000;
    last = now;
    const desiredGlow = hovering || turn ? 1 : 0.36;
    glow += (desiredGlow - glow) * Math.min(1, dt * 7);
    art.style.setProperty('--glow', glow.toFixed(3));
    if (stage) stage.style.filter = glow > .2 ? 'drop-shadow(0 0 ' + (11 + glow * 17 + press * 10).toFixed(1) + 'px rgba(255,116,158,.34))' : '';
    turn *= Math.pow(0.13, dt);
    press *= Math.pow(0.001, dt);
    punch += (0 - punch) * Math.min(1, dt * 9);
    if (Math.abs(turn) < 0.035) turn = 0;
    set('--glow', glow.toFixed(3));
    set('--turn', turn.toFixed(3) + 'deg');
    set('--press', press.toFixed(3));
    set('--punch', punch.toFixed(3));
    plate.style.transform = 'rotate(' + turn.toFixed(2) + 'deg) scale(' + (1 - press * 0.06).toFixed(4) + ')';
    if (turn || press || punch > 0.002 || (hovering && Math.abs(glow - 1) > 0.01)) raf = requestAnimationFrame(frame);
    else { last = 0; plate.style.transform = ''; set('--press', 0); set('--punch', 0); }
  }
  function paint() {
    if (quietMotion()) { stop(); return; }
    if (raf) cancelAnimationFrame(raf);
    last = 0; raf = requestAnimationFrame(frame);
  }
  function stop() {
    if (raf) cancelAnimationFrame(raf);
    raf = 0; last = 0;
    glow = 0; turn = 0; press = 0; punch = 0; hovering = false;
    art.classList.remove('is-tapped');
    scene.setAttribute('aria-pressed', 'false');
    ['--glow', '--turn', '--press', '--punch'].forEach(k => art.style.removeProperty(k));
    plate.style.transform = '';
  }
  function knock() {
    if (live) live.textContent = '咚！门开了，正在前往 knock。';
    if (quietMotion()) return;
    rhythm = (rhythm + 1) % 4;
    turn = (rhythm || 4) * 9;
    press = 1; punch = 1;
    art.classList.add('is-tapped');
    scene.setAttribute('aria-pressed', 'true');
    clearTimeout(timer);
    timer = setTimeout(() => { rhythm = 0; }, 750);
    paint();
  }
  function open() {
    if (live) live.textContent = '咚！门开了，正在前往 knock。';
    const link = document.createElement('a');
    link.href = project;
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    document.body.appendChild(link);
    link.click();
    link.remove();
  }
  scene.addEventListener('pointerenter', () => { if (!quietMotion()) { hovering = true; glow = Math.max(glow, .36); paint(); } });
  scene.addEventListener('pointerleave', () => { hovering = false; if (!quietMotion()) paint(); });
  // 冒泡目标不一定保留 focusable 属性；在可交互的 scene 上记录事件状态。
  scene.addEventListener('pointerup', event => {
    if (event.button === 0) {
      // 打开项目直接由本次受信任的鼠标或触摸事件触发。
      open();
      knock();
    }
  });
  scene.addEventListener('keydown', e => {
    if (e.key !== 'Enter' && e.key !== ' ') return;
    e.preventDefault();
    if (e.repeat) return;
    knock();
    open();
  });
  if (quiet && quiet.addEventListener) quiet.addEventListener('change', () => {
    clearTimeout(timer); rhythm = 0; stop(); if (live) live.textContent = '咚。敲一下。把想法做成真实的东西。';
  });
  art.dataset.playing = 'true';
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start, {once:true});
  else start();
})();
