from profile import ROOT, build, CORE_CSS, DECORATION
from scene import SCENE_CSS, INTERACTION, LIGHTS
import re
from pathlib import Path

ASSETS = ROOT / 'assets'
ASSETS.mkdir(exist_ok=True)


def art(compact=False):
    s = build(compact)
    if compact:
        return s
    target = 'https://github.com/YM555/knock'
    start = '<g transform="translate(840 303) rotate(-12)">'
    assert s.count(start) == 1
    s = s.replace('role="img"', 'role="group" data-knock-href="' + target + '"', 1)
    s = s.replace(start, '<g class="scene" role="link" tabindex="0" aria-label="打开 YM555 的 knock 项目" aria-pressed="false" aria-controls="live-copy">' + start + '<g class="mainstage" style="transform-origin:840px 303px">', 1)
    stop = '          <!-- brass chain'
    coord = '<g class="coordinate" transform="translate(584 310)" fill="#f6ccd2" font-family="IBM Plex Mono" font-size="10"><text y="0" letter-spacing="2" fill="#e3afc5">THE DOORBELL</text><path d="M0 10H94" stroke="#a76882" stroke-opacity=".6"/><text y="33" letter-spacing="1">移过来，推一下。</text><text y="51" letter-spacing="1.1" fill="#ffbe9f">CLICK / 打开 KNOCK ↗</text></g></g>'
    before, tail = s.split(stop, 1)
    pos = before.rindex('</g>', 0, len(before) - 100)
    s = before[:pos] + '</g>' + coord + DECORATION + before[pos:] + stop + tail
    s = s.replace('translate(51 36)', 'translate(51 727)', 1)
    s = s.replace('<text x="48" y="25" fill="#ffa89c" font-family="IBM Plex Mono" font-weight="500" font-size="16" letter-spacing="3.8">YM555</text>', '<text x="48" y="48" fill="#ffa89c" font-family="IBM Plex Mono" font-weight="500" font-size="9" letter-spacing="2.8">FIELD NOTES</text>', 1)
    s = s.replace('translate(576 75)', 'translate(131850 130)', 1)
    s = s.replace('SOUND: ON', 'DESIGN / YM555', 1)
    # 不增加容器，直接对可动画的门环轮廓做光影。
    s = s.replace('<circle r="139" fill="#4e263d"/>', '<circle r="139" fill="#4e263d"/>', 1)
    s = re.sub(r'<circle class="pulse" cx="29" cy="-9"[^>]+/>', '', s)
    s = re.sub(r'\s*<circle cx="0" cy="0" r="142" fill="none" stroke="#ffd5a8"[^>]+/>', '', s)
    s = s.replace('<!-- Luminous rim, and one distinct rose tick -->', '<!-- Luminous rim, and one distinct rose tick --><circle class="pulse" cx="25" cy="-10" r="151" fill="none" stroke="#ff9cae" stroke-width="1.8" opacity="0" pointer-events="none"/>', 1)
    s = s.replace('<circle r="139" fill="url(#rimfold)"', '<circle class="ringeffect rim" r="141" fill="none" stroke="url(#punch)" stroke-width="2.6" stroke-linecap="round" pathLength="100" stroke-dasharray="18 100" stroke-dashoffset="-55"/><circle r="139" fill="url(#rimfold)"', 1)
    # The SVG itself preserves the original composition; native link wrapper enables click without reloading the README.
    s = s.replace('•</tspan>', '<tspan fill="#6b4055" dx="5">↗</tspan></text><ellipse cx="0" cy="61" rx="139" ry="28" fill="url(#softshadow)" opacity=".18"/>', 1)
    s = s.replace('KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK</text>', '''KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK</text>''', 1)
    s = s.replace('<path d="M0 568h1290" stroke="#ffd9b9" stroke-opacity=".27"/>', '<path d="M0 568h1290" stroke="#ffd9b9" stroke-opacity=".27"/><circle cx="78" cy="594" r="2.5" fill="#ff685e"/>', 1)
    s = s.replace('<path d="M0 568h1290" stroke="#ffd9b9" stroke-opacity=".27"/>', '<path d="M0 568h1290" stroke="#ffd9b9" stroke-opacity=".27"/><circle cx="78" cy="594" r="2.5" fill="#ff685e"/><g fill="none" stroke="#ff9e9e" stroke-width="1.5" stroke-linecap="round"><path class="rippulse" d="M114 594q-5 5 0 15M118 591q-9 8 0 21"/><path class="rippulse rmid" d="M140 594q5 5 0 15M136 591q9 8 0 21"/></g>', 1)
    svg_css = SCENE_CSS + '''
@keyframes pulse { from { opacity: .87; transform: translate(0,-1px); } to { opacity: 0; transform: translate(141px,-27px) scale(1.045); } }
@media (prefers-reduced-motion: no-preference) { .pulse { animation: pulse 2.8s ease-out infinite; transform-origin: 0 0; } }
'''
    # The scripts are standard XML character data in the image; no external JavaScript dependency.
    s = s.replace('</svg>', '<style>' + svg_css + '</style><script><![CDATA[' + INTERACTION + ']]></script></svg>')
    # 降低动效模式的页面仍读得到说明，不靠脚本加载才能看见海报。
    return s


def page(hero):
    hero = hero.replace('<svg ', '<svg id="knock-art" ', 1)
    return f'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="dark">
  <meta name="theme-color" content="#17101e">
  <meta name="description" content="YM555 的个人 GitHub 会客厅。点一下门环，听听 knock 这件本地优先的 API 调试工具。">
  <title>YM555 — Knock on.</title>
  <style>
    * {{ box-sizing: border-box; }}
    html {{ background: #17101e; color: #fff0dd; scroll-behavior: smooth; }}
    body {{ margin: 0; font-family: "IBM Plex Sans", "Microsoft YaHei", sans-serif; background: radial-gradient(ellipse at 53% -10%, #3e2939 0, #17101e 50%); }}
    a {{ color: inherit; }}
    :focus-visible {{ outline: 2px solid #ffd394; outline-offset: 5px; }}
    .wrap {{ width: min(1240px, calc(100% - 56px)); margin: 0 auto; }}
    .masthead {{ min-height: 86px; display: flex; justify-content: space-between; gap: 24px; align-items: center; border-bottom: 1px solid #563746; }}
    .brand {{ text-decoration: none; font-weight: 700; letter-spacing: .07em; font-size: 1.2rem; }}
    .brand i {{ font-family: Georgia, serif; }} .brand span {{ color: #ffa89c; padding-left: 10px; }}
    .eyebrow {{ font: 500 .68rem/1.7 Consolas, "IBM Plex Mono", monospace; letter-spacing: .15em; color: #ffa89c; }}
    .masthead .eyebrow {{ margin: 0; }}
    .poster {{ overflow: hidden; margin: 34px 0 54px; border: 1px solid #5a3d55; border-radius: 12px; background: #17101e; box-shadow: 0 28px 90px #04020975; line-height: 0; }}
    .poster svg {{ display: block; width: 100%; height: auto; }}
    .caption {{ display: flex; align-items: center; justify-content: space-between; gap: 18px; padding-bottom: 22px; color: #c5a4b8; font: 12px/1.8 Consolas, monospace; }}
    .instruction {{ display: flex; gap: 12px; align-items: center; margin: 0; }}
    .instruction .glyph {{ border: 1px solid #ab607a; border-radius: 7px; color: #ffdab5; padding: 2px 8px; font: 15px/1.6 Georgia, serif; }}
    .instruction b {{ color: #fff0dd; font-weight: 400; }}
    .identity {{ text-align: right; }} .identity strong {{ color: #ffceb8; font-weight: 400; }}
    .strip {{ border-top: 1px solid #654256; border-bottom: 1px solid #654256; padding: 29px 0; margin-bottom: 46px; display: flex; justify-content: space-between; align-items: center; gap: 28px; }}
    .strip h1 {{ font-size: clamp(1.9rem, 3.2vw, 2.6rem); font-weight: 600; margin: 6px 0 0; line-height: 1.2; letter-spacing: -.035em; }}
    .strip p {{ margin: 0; color: #c2a1b3; font-size: .87rem; max-width: 265px; line-height: 1.9; }}
    .project {{ display: grid; grid-template-columns: 1fr 1.40fr; gap: 8%; align-items: end; padding-bottom: 56px; }}
    .project h2 {{ font: 700 clamp(4.7rem, 11vw, 7.8rem)/.86 Georgia, serif; letter-spacing: -.07em; margin: 14px 0 26px; color: #fff0dd; }}
    .project .eyebrow {{ display: flex; gap: 12px; align-items: center; color: #ffae9e; }}
    .project .eyebrow::before {{ content: ""; display: block; width: 20px; height: 2px; background: currentColor; }}
    .lede {{ font-size: .96rem; color: #d0b2c0; line-height: 1.85; margin: 0 0 24px; max-width: 31em; }}
    .link {{ text-decoration: none; display: inline-flex; gap: 21px; align-items: center; padding: 13px 0 11px; border-bottom: 1px solid #bd6884; font-weight: 500; font-size: .9rem; }}
    .link svg {{ width: 17px; height: 17px; transition: transform .2s ease; }}
    .link:hover svg {{ transform: translate(3px, -3px); }} .link:hover {{ color: #ffa9a5; }}
    .facts {{ margin: 0; border-top: 1px solid #654256; }}
    .facts > div {{ display: grid; grid-template-columns: 124px 1fr; column-gap: 12px; border-bottom: 1px solid #443042; align-items: center; padding: 17px 0; min-height: 55px; }}
    .facts dt {{ font: 10px/1.7 Consolas, monospace; color: #d1a2b5; letter-spacing: .15em; }} .facts dd {{ font-size: .89rem; margin: 0; line-height: 1.6; }}
    .facts a {{ text-underline-offset: 4px; text-decoration-color: #b85b7b; }} .facts a:hover {{ color: #ffa99c; }}
    .chips {{ display: flex; flex-wrap: wrap; gap: 7px; }} .chip {{ border: 1px solid #6e465d; border-radius: 4px; padding: 1px 8px; font: 10px/1.75 Consolas, monospace; color: #ffe0dc; letter-spacing: .05em; }}
    .also {{ border-top: 1px solid #503445; padding: 25px 0 38px; display: flex; align-items: center; justify-content: space-between; gap: 18px; flex-wrap: wrap; }}
    .also p {{ margin: 0; font-size: .82rem; color: #bea0b3; }} .also .eyebrow {{ margin-right: 12px; }}
    .also nav {{ display: flex; gap: 24px; align-items: center; flex-wrap: wrap; }}
    .also nav a {{ display: inline-block; padding: 8px 0; font-size: .8rem; text-underline-offset: 5px; text-decoration-color: #8d5673; }}
    .also nav a:hover {{ color: #ffd394; text-decoration-color: #ffd394; }}
    footer {{ border-top: 1px solid #3a2939; }} footer .wrap {{ padding: 28px 0; display: flex; justify-content: space-between; flex-wrap: wrap; gap: 12px; align-items: center; }}
    footer p {{ margin: 0; font: 10px/1.9 Consolas, monospace; letter-spacing: .12em; color: #ad8fa5; }}
    footer a {{ padding: 6px 0; text-decoration: none; font-size: .76rem; color: #e5c8ce; }} footer a:hover {{ color: #ffd394; }}
    @media (max-width: 800px) {{
      .wrap {{ width: min(100% - 36px, 1240px); }} .poster {{ margin: 24px 0 30px; }}
      .masthead {{ min-height: 72px; }} .caption {{ line-height: 1.7; align-items: flex-start; }} .identity {{ max-width: 180px; }}
      .strip {{ align-items: flex-start; flex-direction: column; gap: 11px; padding: 25px 0; margin-bottom: 35px; }}
      .project {{ grid-template-columns: 1fr; gap: 24px; padding-bottom: 40px; }} .project h2 {{ font-size: clamp(4.4rem, 24vw, 6.8rem); margin-bottom: 28px; }}
      .project .eyebrow {{ font-size: .65rem; }} .lede {{ font-size: .92rem; }} .facts > div {{ grid-template-columns: 115px 1fr; padding: 15px 0; }}
    }}
    @media (max-width: 420px) {{ .caption .identity {{ display: none; }} .also nav {{ gap: 19px; }} }}
    @media (prefers-reduced-motion: reduce) {{ html {{ scroll-behavior: auto; }} .link svg {{ transition: none; }} }}
  </style>
</head>
<body>
  <header class="wrap masthead">
    <a class="brand" href="https://github.com/YM555" target="_blank" rel="noopener noreferrer" aria-label="YM555 on GitHub"><i>YM</i>555<span>/</span></a>
    <p class="eyebrow">A SMALL DOOR, OPEN TO THE WEB</p>
  </header>
  <main class="wrap">
    <section class="poster" aria-label="YM555 个人视觉海报">
      {hero.split('<script>')[0]}
    </section>
    <div class="caption">
      <p class="instruction"><span class="glyph" aria-hidden="true">☟</span><span><b>推一下门环。</b> 一扇为想法留的门。</span></p>
      <span class="identity"><strong>YM555</strong> / 个人会客厅</span>
    </div>
    <section class="strip" aria-labelledby="punchline">
      <div><span class="eyebrow">SOUND IS OPTIONAL</span><h1 id="punchline">想想还不够，得敲敲看。</h1></div>
      <p>把灵感做成能打开的东西，<br>让它在真实世界里响一声。</p>
    </section>
    <section class="project" aria-labelledby="project-heading">
      <div>
        <span class="eyebrow">NOW OPEN / 在公开处打磨</span>
        <h2 id="project-heading">knock</h2>
        <p class="lede">一个本地优先的桌面 API 调试客户端。用 Tauri 2、Rust 和 React，把发送请求的日常，收进自己的桌面。</p>
        <a class="link" href="https://github.com/YM555/knock" target="_blank" rel="noopener noreferrer">在 GitHub 查看 knock <svg viewBox="0 0 20 20" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M4 16 16 4M7 4h9v9"/></g></svg></a>
      </div>
      <dl class="facts">
        <div><dt>PROJECT NOTES</dt><dd><span class="chips"><span class="chip">TAURI 2</span><span class="chip">RUST</span><span class="chip">REACT</span><span class="chip">MIT</span></span></dd></div>
        <div><dt>THE DOOR</dt><dd><a href="https://github.com/YM555?tab=repositories" target="_blank" rel="noopener noreferrer">在 GitHub 浏览全部仓库 ↗</a></dd></div>
        <div><dt>DRAWING CREDITS</dt><dd><a href="https://github.com/YM555.png?size=460" target="_blank" rel="noopener noreferrer">头像色盘取自 YM555 的 GitHub 头像</a></dd></div>
      </dl>
    </section>
    <section class="also" aria-label="其他公开仓库">
      <p><span class="eyebrow">ALSO ON THE SHELF</span> 其他公开仓库</p>
      <nav>
        <a href="https://github.com/YM555/Rain-cloud" target="_blank" rel="noopener noreferrer">Rain-cloud ↗</a>
        <a href="https://github.com/YM555/dateparser" target="_blank" rel="noopener noreferrer">dateparser ↗</a>
        <a href="https://github.com/YM555/notes" target="_blank" rel="noopener noreferrer">notes ↗</a>
      </nav>
    </section>
    <p id="live-copy" class="eyebrow" role="status" aria-live="polite" aria-atomic="true" style="min-height:1.7em;padding:0 0 32px;margin:0">敲一下，门后会回答你。</p>
  </main>
  <footer><div class="wrap"><p>YM555 / KNOCK ON — DESIGNED TO MAKE A LITTLE NOISE.</p><a href="#punchline">回到那句话 ↑</a></div></footer>
</body>
</html>'''


def main():
    # 构建主页：动态图稿仅保留画作，脚本与灯光由网页集中控制。
    import simple_page
    from lxml import etree
    node = etree.fromstring(art().encode('utf-8'))
    for child in list(node):
        if isinstance(child.tag, str) and child.tag.endswith(('}script', '}style')):
            node.remove(child)
    node.set('id', 'knock-art')
    # 旧模板图层即使 display:none 也会进入 DOM，移除它们避免任何不该显示的文案泄漏。
    ns = '{http://www.w3.org/2000/svg}'
    for element in list(node):
        if isinstance(element.tag, str) and element.tag.endswith(('}desc', '}text')):
            node.remove(element)
    # 主画作保留完整门板和暖色牌面；scene 的交互副本只留圆环门板与可动画的标牌。
    for element in list(node.iter(ns + 'g')):
        if element.get('class') == 'coordinate':
            element.getparent().remove(element)
    for element in list(node.iter(ns + 'g')):
        if element.get('transform') in ('translate(51 727)', 'translate(131850 130)', 'translate(1689 493)', 'translate(58 390)'):
            element.getparent().remove(element)
    # 外层暖色牌面是可动画的标牌，保留实绘路径、去掉模板文字。
    plaque = next(x for x in node.iter(ns + 'g') if x.get('transform') == 'translate(733 364) rotate(-12)')
    for desc in list(plaque.iter()):
        if isinstance(desc.tag, str) and desc.tag.endswith(('}text', '}tspan')):
            desc.getparent().remove(desc)
    mainstage = next(x for x in node.iter(ns + 'g') if x.get('class') == 'mainstage')
    for child in list(mainstage):
        if isinstance(child.tag, str) and child.tag.endswith('}g'):
            # 动态入口里暖色牌面的实绘属于外层，舞台内仅留门环和阴影；标牌由独立外层随动画转动。
            mainstage.remove(child)
    for element in node.iter():
        for key in list(element.attrib):
            if key.lower().startswith('on'):
                del element.attrib[key]
    template = simple_page.page()
    start = template.index('<button class="play"')
    art_start = template.index('<svg', start)
    art_end = template.index('</svg>', art_start) + len('</svg>')
    markup = etree.tostring(node, encoding='unicode')
    template = template[:art_start] + markup + template[art_end:]
    live = (ASSETS / 'knock-live.js').read_text(encoding='utf-8').replace('</script', '<\\/script')
    template = template.replace('<script src="assets/knock-live.js"></script>', '<script>' + live + '</script>')
    (ROOT / 'index.html').write_text(template, encoding='utf-8')
    print('主页已构建，内联门环与互动脚本')
    return
    (ASSETS / 'hero.svg').write_text(art(), encoding='utf-8')
    signature = art(compact=True)
    signature = signature.replace('<svg xmlns="http://www.w3.org/2000/svg" ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' xmlns:xlink="http://www.w3.org/1999/xlink"', '', 1)
    assert signature.startswith('<svg xmlns="http://www.w3.org/2000/svg" role="img"')
    (ASSETS / 'knock-on.svg').write_text(signature, encoding='utf-8')
    (ROOT / 'index.html').write_text(page(art()).replace('</main>', '<script>' + INTERACTION.replace('<![CDATA[', '').replace(']]>', '').replace('</script>', '<\\/script>') + '</script></main>'), encoding='utf-8')
    print('已生成 3 份页面资产')


if __name__ == '__main__':
    main()
