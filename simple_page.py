"""YM555 的 GitHub 主页。只保留头像、正在做的项目和真实公开仓库。"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
KNOCK = 'https://github.com/YM555/knock'
LATEST = KNOCK + '/releases/latest'


def page():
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
      --page: #15191b;
      --surface: #1b2022;
      --text: #edf2ee;
      --muted: #a1b1ae;
      --line: #303b3d;
      --link: #9cd9cd;
      --accent: #e4b675;
    }
    @media (prefers-color-scheme: light) {
      :root { color-scheme: light; --page: #f7f8f5; --surface: #eef2ed; --text: #202a2c; --muted: #536669; --line: #d2dbd6; --link: #23665f; --accent: #9a5d12; }
    }
    * { box-sizing: border-box; }
    html { background: var(--page); color: var(--text); }
    body { margin: 0; font: 16px/1.8 system-ui, -apple-system, "Segoe UI", "Microsoft YaHei", sans-serif; }
    a { color: var(--link); text-underline-offset: .23em; text-decoration-thickness: 1px; }
    a:hover { text-decoration-thickness: 2px; }
    a:focus-visible { outline: 2px solid var(--accent); outline-offset: 4px; border-radius: 2px; }
    .page { width: min(calc(100% - 40px), 728px); margin: 0 auto; }
    .intro { display: grid; grid-template-columns: 132px minmax(0, 1fr); gap: 32px; padding: 68px 0 46px; align-items: center; }
    .portrait { width: 132px; height: 132px; display: block; border-radius: 50%; object-fit: cover; background: var(--surface); }
    h1 { font-size: 31px; line-height: 1.3; letter-spacing: -.025em; font-weight: 650; margin: 0 0 6px; }
    .intro p { margin: 0; color: var(--muted); }
    .works { border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); padding: 33px 0 29px; }
    h2 { font-size: 19px; line-height: 1.5; font-weight: 650; margin: 0; }
    .project + .project { margin-top: 28px; }
    .project h2 a { color: var(--text); text-decoration: none; }
    .project h2 a:hover { color: var(--link); text-decoration: underline; }
    .project p { max-width: 43em; margin: 6px 0 0; }
    .project small { display: block; color: var(--muted); font-size: 13px; line-height: 1.8; }
    .links { display: flex; flex-wrap: wrap; gap: 10px 25px; margin-top: 8px; padding: 0; list-style: none; }
    .links li { white-space: nowrap; }
    .note { padding: 26px 0 32px; color: var(--muted); font-size: 14px; }
    .note p { margin: 0; }
    footer { border-top: 1px solid var(--line); padding: 25px 0 37px; }
    footer nav { display: flex; gap: 22px; flex-wrap: wrap; font-size: 14px; }
    @media (max-width: 540px) {
      .intro { grid-template-columns: 82px minmax(0, 1fr); gap: 19px; padding: 39px 0 32px; }
      .portrait { width: 82px; height: 82px; }
      h1 { font-size: 27px; }
      .intro p { font-size: 14px; }
      .works { padding-top: 28px; }
    }
  </style>
</head>
<body>
  <main class="page">
    <header class="intro">
      <img class="portrait" src="https://github.com/YM555.png?size=264" width="132" height="132" alt="YM555 的 GitHub 头像">
      <div>
        <h1>YM555</h1>
        <p>写点代码。</p>
      </div>
    </header>
    <section class="works" aria-labelledby="knock">
      <article class="project">
        <h2 id="knock"><a href="https://github.com/YM555/knock">knock</a></h2>
        <p>本地优先的桌面 API 调试客户端，用 Rust、Tauri 和 React 构建。</p>
        <small>MIT · 支持 Windows 10 / 11 x64</small>
        <ul class="links">
          <li><a href="https://github.com/YM555/knock/releases/latest">下载</a></li>
          <li><a href="https://github.com/YM555/knock">源码</a></li>
        </ul>
      </article>
      <article class="project">
        <h2><a href="https://github.com/YM555/Rain-cloud">Rain-cloud</a></h2>
        <p>Java 仓库。</p>
      </article>
    </section>
    <aside class="note">
      <p>其他仓库在 <a href="https://github.com/YM555/dateparser">dateparser</a> 和 <a href="https://github.com/YM555/notes">notes</a>。</p>
    </aside>
  </main>
  <footer>
    <nav class="page" aria-label="GitHub 导航">
      <a href="https://github.com/YM555?tab=repositories">全部仓库</a>
      <a href="https://github.com/YM555/knock/releases/latest">最新版本</a>
    </nav>
  </footer>
</body>
</html>
'''


if __name__ == '__main__':
    # 构建入口；index.html 也可直接用浏览器打开，不依赖服务器或脚本。
    (ROOT / 'index.html').write_text(page(), encoding='utf-8')
    print('已生成 index.html')
