/* 独立动态入口：由一扇模具外框托管已有自包含会客厅；只测量同源的页面高度。 */
(function () {
  var frame = document.querySelector('iframe');
  if (!frame) return;
  function fit() {
    try {
      var doc = frame.contentDocument;
      if (!doc) return;
      var h = Math.max(560, doc.documentElement.scrollHeight);
      frame.style.height = Math.min(24000, h) + 'px';
    } catch (err) { /* 跨域时保留 100vh，不依赖外部脚本。 */ }
  }
  frame.addEventListener('load', function () {
    fit();
    try {
      var win = frame.contentWindow;
      if (win) {
        win.addEventListener('resize', fit);
        win.setTimeout(fit, 350);
      }
    } catch (err) {}
  });
  window.addEventListener('resize', fit);
})();
