"""YM555 主页的页面外壳；build.py 把可动门环内联进按钮，不依赖外部 CSS/JS。"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
SHOTS = 'https://github.com/YM555/knock/raw/refs/heads/master/docs/screenshots/'


def page(version='0.12.10', description='本地优先的桌面 API 调试客户端。', screenshot=None):
    version = escape(version, quote=True)
    description = escape(description, quote=True)
    layout = (ROOT / 'profile_layout.html').read_text(encoding='utf-8').format(
        version=version, description=description,
        screenshot=escape(screenshot or SHOTS + 'screenshot-editor-dark.png', quote=True),
        light=SHOTS + 'screenshot-editor.png', more=SHOTS + 'screenshot-workspace-home.png')
    return '''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="dark light">
  <meta name="description" content="YM555 的 GitHub 主页。">
  <title>YM555</title>
  <style>
    :root {
      color-scheme: dark;
      --page: #19171f;
      --panel: #24212b;
      --ink: #f2eeea;
      --muted: #b5acb6;
      --line: #37303e;
      --link: #ffa99e;
      --focus: #ffd394;
      --stage: #100d16;
      --note: #d78c9d;
      --row: #231f29;
    }
    @media (prefers-color-scheme: light) {
      :root { color-scheme: light; --page: #f4f2f0; --panel: #fcfbf9; --ink: #28202d; --muted: #655965; --line: #d9d0d7; --link: #9e3f50; --focus: #8c5024; --stage: #261e2c; --note: #9f475e; --row: #eeeaed; }
    }
    * { box-sizing: border-box; }
    html { background: var(--page); color: var(--ink); }
    body { margin: 0; font: 15px/1.75 system-ui, -apple-system, "Segoe UI", "Microsoft YaHei", sans-serif; }
    a { color: inherit; }
    a:focus-visible, button:focus-visible { outline: 2px solid var(--focus); outline-offset: 4px; }
    .page { width: min(calc(100% - 44px), 880px); margin: 0 auto; }
    .top { display: flex; align-items: center; justify-content: space-between; min-height: 75px; border-bottom: 1px solid var(--line); }
    .who { text-decoration: none; font-weight: 680; font-size: 16px; letter-spacing: .02em; }
    .top nav { display: flex; gap: 26px; font-size: 13px; }
    .top nav a { text-decoration: none; color: var(--muted); }
    .top nav a:hover { color: var(--link); }
    .intro { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.13fr); gap: 35px; align-items: center; padding: 44px 0 42px; }
    .identity { min-width: 0; }
    .hello { display: flex; align-items: center; gap: 21px; }
    .face { display: inline-block; border-radius: 50%; padding: 5px; background: linear-gradient(140deg, #ffd39f, #ff8f96 42%, #bd5d89); box-shadow: 0 0 28px #ff78932b; }
    .face img { display: block; width: 108px; height: 108px; border-radius: 50%; object-fit: cover; }
    .face { position: relative; }
    .face::after { content: ""; position: absolute; right: -6px; bottom: 7px; width: 18px; height: 18px; border-radius: 50%; background: radial-gradient(circle at 35% 33%, #ffe0ae, #ff8c9e 45%, #b64264); border: 3px solid var(--page); box-shadow: 0 0 14px #ff8b9f70; }
    .greeting { margin: 0; }
    h1 { font-size: 35px; line-height: 1.2; font-weight: 720; letter-spacing: -.045em; margin: 0 0 5px; }
    .bio { margin: 0; color: var(--muted); font-size: 14px; }
    .version { display: flex; align-items: center; gap: 11px; margin: 0 0 10px; font: 12px/1.7 Consolas, "IBM Plex Mono", monospace; color: var(--muted); letter-spacing: .035em; }
    .version span { display: inline-block; padding: 1px 8px; border: 1px solid var(--line); border-radius: 4px; color: var(--ink); font-size: 12px; font-weight: 600; }
    .summary { max-width: 30em; margin: 0 0 22px; color: var(--muted); line-height: 1.85; }
    .actions { display: flex; flex-wrap: wrap; gap: 10px; padding: 0; margin: 0; list-style: none; }
    .actions a { display: inline-flex; gap: 9px; align-items: center; justify-content: center; min-height: 40px; padding: 5px 15px; border-radius: 6px; font-size: 13px; font-weight: 600; text-decoration: none; }
    .primary { color: #291924; background: #ffb59f; }
    .primary:hover { background: #ffd0aa; }
    .secondary { color: var(--ink); border: 1px solid var(--line); }
    .secondary:hover { color: var(--link); border-color: var(--link); }
    .doorway { min-width: 0; }
    .play { display: block; width: 100%; padding: 0; border: 0; border-radius: 12px; background: var(--stage); overflow: hidden; position: relative; line-height: 0; box-shadow: 0 16px 32px #08050d4d, 0 0 0 1px #c28aab29; }
    .play svg { display: block; width: 100%; height: auto; border-radius: 12px; }
    .play .scene { cursor: pointer; pointer-events: all; }
    .play .scene:focus-visible { outline: none; }
    .play:has(.scene:focus-visible) { outline: 2px solid var(--focus); outline-offset: 5px; }
    .play .mainstage { transition: filter .20s ease-out; }
    .play .scene:hover .mainstage, .play:hover .mainstage { filter: drop-shadow(0 0 20px #ff628a66); }
    .play .scene.is-tapped .mainstage { filter: drop-shadow(0 0 29px #ff8aa7b3); }
    .play .ringeffect.rim { transition: opacity .15s ease-out; }
    .play .scene:hover .ringeffect.rim { opacity: 1; }
    .play .scene.is-tapped .ringeffect { opacity: 1; animation: ring-out .40s ease-out both; }
    .play .pulse, .play .scene .coordinate, .play .scene .auraglow, .play .scene .spark, .play .scene .rippulse { display: none !important; }
    .play .scene > g:not(.mainstage) { display: none !important; }
    @keyframes ring-out { from { opacity: .65; } to { opacity: 0; } }
    .under { display: flex; justify-content: space-between; gap: 10px; margin: 11px 3px 0; font-size: 12px; line-height: 1.75; color: var(--muted); }
    #live-copy { margin: 0; }
    .play-label { flex: 0 0 auto; color: var(--link); }
    .more, .repos { border-top: 1px solid var(--line); padding: 32px 0 34px; }
    .section-title { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 5px 16px; margin-bottom: 19px; }
    h2 { font-size: 21px; line-height: 1.45; margin: 0; font-weight: 690; letter-spacing: -.02em; }
    .section-title p { margin: 0; font-size: 13px; color: var(--muted); }
    .section-title a { color: var(--link); text-underline-offset: .23em; }
    .themes { display: inline-flex; border: 1px solid var(--line); border-radius: 6px; padding: 2px; margin: 0 0 15px; gap: 2px; }
    .themes button { appearance: none; border: 0; border-radius: 4px; padding: 4px 15px; background: transparent; color: var(--muted); font: inherit; font-size: 12px; line-height: 1.65; cursor: pointer; }
    .themes button[aria-pressed="true"] { background: var(--row); color: var(--ink); box-shadow: inset 0 0 0 1px var(--line); }
    .themes button:hover { color: var(--link); }
    .gallery { display: grid; grid-template-columns: minmax(0, 1.55fr) minmax(0, 1fr); gap: 14px; align-items: start; }
    figure { margin: 0; min-width: 0; }
    figure a { display: block; overflow: hidden; border-radius: 8px; border: 1px solid var(--line); line-height: 0; box-shadow: 0 12px 24px #09051133; }
    figure a:hover { border-color: var(--link); }
    figure img { display: block; width: 100%; height: auto; aspect-ratio: 1440 / 900; object-fit: cover; }
    figcaption { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 3px 12px; margin: 8px 2px 0; font-size: 12px; color: var(--muted); line-height: 1.6; }
    figcaption span:last-child { color: var(--note); }
    .repo-list { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; padding: 0; margin: 0; list-style: none; }
    .repo-list li { min-width: 0; }
    .repo { display: grid; grid-template-columns: minmax(0, 1fr) auto; align-content: center; align-items: center; height: 100%; min-height: 90px; column-gap: 12px; padding: 15px 18px; border-radius: 8px; background: var(--row); border: 1px solid var(--line); text-decoration: none; }
    .repo:hover { border-color: var(--link); }
    .repo-name { font-weight: 640; font-size: 15px; color: var(--ink); }
    .repo-desc { grid-column: 1 / -1; color: var(--muted); font-size: 12px; line-height: 1.8; overflow-wrap: anywhere; }
    .lang { display: inline-flex; align-items: center; gap: 5px; font: 11px/1.6 Consolas, monospace; color: var(--muted); }
    .lang i { width: 7px; height: 7px; border-radius: 50%; background: var(--note); }
    .lang.rust i { background: #de9a70; }
    .lang.python i { background: #75a8b8; }
    .lang.java i { background: #d39a69; }
    .foot { padding: 0 0 34px; color: var(--muted); font-size: 12px; }
    .foot p { margin: 0; }
    .foot a { color: var(--note); text-underline-offset: .23em; }
    @media (max-width: 720px) {
      .page { width: min(calc(100% - 36px), 560px); }
      .top { min-height: 64px; }
      .top nav { gap: 20px; }
      .intro { grid-template-columns: 1fr; gap: 26px; padding: 27px 0 30px; }
      .face img { width: 76px; height: 76px; }
      .hello { gap: 16px; }
      .greeting { display: flex; flex-direction: column; gap: 3px; }
      .hello + .version { margin-top: 24px; }
      h1 { font-size: 30px; margin: 0; }
      .bio { font-size: 13px; }
      .play { max-width: 580px; }
      .under { margin-top: 9px; }
      .more, .repos { padding: 26px 0 27px; }
      .section-title { margin-bottom: 14px; }
      h2 { font-size: 19px; }
      .gallery { grid-template-columns: 1fr; gap: 18px; }
      .side-shot { width: 100%; }
      .repo-list { gap: 9px; }
      .repo { padding: 12px 13px; min-height: 91px; column-gap: 7px; }
      .foot { padding-bottom: 28px; }
    }
    @media (max-width: 420px) {
      .repo-list { grid-template-columns: 1fr; }
    }
    @media (prefers-reduced-motion: reduce) {
      .play .mainstage, .play .ringeffect.rim { transition: none; }
      .play .scene.is-tapped .ringeffect { animation: none; }
    }
  </style>
</head>
<body>
''' + layout + '''
    <script src="assets/knock-live.js"></script>
  </body>
</html>
'''
