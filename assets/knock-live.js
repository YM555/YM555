/* 线上 GitHub README 只加载可静态呈现的 SVG。独立打开这张海报，
 * 即可用原始交互脚本给同一扇门环添加光晕、敲击和项目入口。
 */
(() => {
  'use strict';
  const project = 'https://github.com/YM555/knock';
  let opening = false;
  const play = document.querySelector('button.play');
  const source = document.querySelector('a.secondary');
  const link = play && play.querySelector('svg .scene');
  function start() {
    const art = document.querySelector('#knock-art');
    const scene = art && art.querySelector('.scene');
    const stage = art && art.querySelector('.mainstage');
    // 图稿的几何按局部坐标组织：门板旋转 -12° 后，暖色标牌起点是 584 310。
    const plate = art && art.querySelector('[transform="translate(733 364) rotate(-12)"]');
    const motionPlate = plate || (stage && Array.from(stage.children).find(x => x.tagName.toLowerCase() === 'g' && (x.getAttribute('transform') || '').includes('translate(584 310)')));
    if (!scene || !stage || !motionPlate) return;
    motionPlate.dataset.base = motionPlate.getAttribute('transform');
    stage.style.transformOrigin = '840px 303px';
    motionPlate.style.transformOrigin = '733px 364px';
    motionPlate.style.transformBox = 'view-box';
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
    motionPlate.style.transform = 'rotate(' + turn.toFixed(2) + 'deg) scale(' + (1 - press * 0.06).toFixed(4) + ')';
    if (turn || press || punch > 0.002 || (hovering && Math.abs(glow - 1) > 0.01)) raf = requestAnimationFrame(frame);
    else { last = 0; motionPlate.style.transform = ''; set('--press', 0); set('--punch', 0); }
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
    if (play) play.setAttribute('aria-pressed', 'false');
    ['--glow', '--turn', '--press', '--punch'].forEach(k => art.style.removeProperty(k));
    motionPlate.style.transform = '';
  }
  function knock() {
    if (live) live.textContent = '正在打开 knock。';
    if (quietMotion()) return;
    rhythm = (rhythm + 1) % 4;
    turn = (rhythm || 4) * 9;
    press = 1; punch = 1;
    art.classList.add('is-tapped');
    scene.setAttribute('aria-pressed', 'true');
    if (play) play.setAttribute('aria-pressed', 'true');
    clearTimeout(timer);
    timer = setTimeout(() => { rhythm = 0; }, 750);
    paint();
  }
  function open() {
    if (opening) return;
    opening = true;
    setTimeout(() => { opening = false; }, 420);
    // 用公开项目链接作为原生跳转目标；不依赖弹窗拦截器的放行策略。
    if (source) {
      const target = new URL(source.href);
      if (target.protocol === 'https:' && target.hostname === 'github.com') window.location.assign(target.href);
    } else window.open(project, '_blank', 'noopener,noreferrer');
  }
  // 主页外层是按钮，统一接收点击和键盘，不必让 SVG 嵌套聚焦。
  if (play) {
    play.setAttribute('type', 'button');
    play.dataset.live = 'true';
    scene.setAttribute('tabindex', '-1');
    const launch = () => {
      const node = art && art.querySelector('.scene');
      const state = document.querySelector('#live-copy');
      if (node) node.setAttribute('aria-pressed', 'true');
      if (state) state.textContent = '正在打开 knock。';
      // 直接导航在受信任的用户激活内发起，不依赖嵌套 SVG 合成事件。
      window.location.href = source ? source.href : project;
    };
    // 鼠标按下时直接处理；键盘用 click（detail===0）处理，触屏由 pointerup 处理。
    // 键盘点击 detail 为 0；鼠标或触摸的 click 都在用户激活内完成。
    play.addEventListener('click', event => {
      if (event.detail === 0 || event.isTrusted) launch();
    });
    return;
  }
  const over = () => { if (!quietMotion()) { hovering = true; glow = Math.max(glow, .36); paint(); } };
  const leave = () => { hovering = false; if (!quietMotion()) paint(); };
  if (play) { play.addEventListener('pointerenter', over); play.addEventListener('pointerleave', leave); }
  else { scene.addEventListener('pointerenter', over); scene.addEventListener('pointerleave', leave); }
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
    clearTimeout(timer); rhythm = 0; stop(); if (live) live.textContent = '点击或按 Enter，打开 knock。';
  });
  art.dataset.playing = 'true';
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start, {once:true});
  else start();
})();
