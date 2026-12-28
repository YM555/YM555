/* 线上 GitHub README 只加载可静态呈现的 SVG。独立打开这张海报，
 * 即可用原始交互脚本给同一扇门环添加光晕、敲击和项目入口。
 */
(() => {
  'use strict';
  const art = document.querySelector('#knock-art');
  const scene = art && art.querySelector('.scene');
  const plate = art && art.querySelector('.plate');
  if (!scene || !plate) return;
  const project = 'https://github.com/YM555/knock';
  const target = art.querySelector('[data-knock-href]') || scene;
  const live = document.querySelector('#live-copy');
  const quiet = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)');
  let glow = 0, turn = 0, press = 0, punch = 0, rhythm = 0, timer = 0, raf = 0, last = 0;
  const set = (key, value) => art.style.setProperty(key, String(value));
  const quietMotion = () => quiet && quiet.matches;
  function frame(now) {
    raf = 0;
    if (quietMotion()) return;
    const dt = Math.min(40, last ? now - last : 16) / 1000;
    last = now;
    glow += ((turn ? 1 : 0.36) - glow) * Math.min(1, dt * 7);
    turn *= Math.pow(0.13, dt);
    press *= Math.pow(0.001, dt);
    punch += (0 - punch) * Math.min(1, dt * 9);
    if (Math.abs(turn) < 0.035) turn = 0;
    set('--glow', glow.toFixed(3));
    set('--turn', turn.toFixed(3) + 'deg');
    set('--press', press.toFixed(3));
    set('--punch', punch.toFixed(3));
    plate.style.transform = 'rotate(' + turn.toFixed(2) + 'deg) scale(' + (1 - press * 0.06).toFixed(4) + ')';
    if (turn || press || punch > 0.002) raf = requestAnimationFrame(frame);
    else { last = 0; plate.style.transform = ''; set('--press', 0); set('--punch', 0); }
  }
  function paint() {
    if (quietMotion()) { stop(); return; }
    if (!raf) { last = 0; raf = requestAnimationFrame(frame); }
  }
  function stop() {
    if (raf) cancelAnimationFrame(raf);
    raf = 0; last = 0;
    glow = 0; turn = 0; press = 0; punch = 0;
    art.classList.remove('is-tapped');
    ['--glow', '--turn', '--press', '--punch'].forEach(k => art.style.removeProperty(k));
    plate.style.transform = '';
  }
  function knock() {
    if (quietMotion()) return;
    rhythm = (rhythm + 1) % 4;
    turn = (rhythm || 4) * 9;
    press = 1; punch = 1;
    art.classList.add('is-tapped');
    if (live) live.textContent = rhythm > 1 ? '咚咚！再敲一下。' : '咚。敲一下。把想法做成真实的东西。';
    clearTimeout(timer);
    timer = setTimeout(() => { rhythm = 0; }, 750);
    paint();
  }
  function open() {
    if (live) live.textContent = '咚！门开了，正在前往 knock。';
    window.open(project, '_blank', 'noopener,noreferrer');
  }
  target.addEventListener('pointerenter', () => { if (!quietMotion()) { glow = Math.max(glow, .36); paint(); } });
  target.addEventListener('pointerleave', () => { if (!quietMotion()) paint(); });
  target.addEventListener('pointerup', knock);
  target.addEventListener('keydown', e => {
    if (e.key !== 'Enter' && e.key !== ' ') return;
    e.preventDefault();
    if (e.repeat) return;
    knock(); open();
  });
  if (quiet && quiet.addEventListener) quiet.addEventListener('change', () => {
    clearTimeout(timer); rhythm = 0; stop(); if (live) live.textContent = '咚。敲一下。把想法做成真实的东西。';
  });
})();
