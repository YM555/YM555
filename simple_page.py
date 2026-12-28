"""YM555 的个人主页：安静的项目文字，醒目的门环。"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent


def page(version='0.12.10', description='本地优先的桌面 API 调试客户端。', screenshot=None):
    version = escape(version, quote=True)
    description = escape(description, quote=True)
    screenshot = escape(screenshot or 'https://github.com/YM555/knock/raw/refs/heads/master/docs/screenshots/screenshot-editor-dark.png', quote=True)
    return f'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="dark light">
  <meta name="description" content="YM555 的 GitHub 主页。">
  <title>YM555</title>
  <style>
    :root {{
      color-scheme: dark;
      --page: #17151b;
      --ink: #f3efeb;
      --muted: #b3aaaf;
      --line: #363039;
      --link: #ffac9f;
      --focus: #ffd394;
      --rose: #ff7a94;
      --stage: #0d0b10;
    }}
    @media (prefers-color-scheme: light) {{
      :root {{ color-scheme: light; --page: #f8f6f4; --ink: #251e27; --muted: #665b63; --line: #d9d0d2; --link: #a73d4c; --focus: #9e4c26; --rose: #d64964; --stage: #261d28; }}
    }}
    * {{ box-sizing: border-box; }}
    html {{ background: var(--page); color: var(--ink); }}
    body {{ margin: 0; font: 16px/1.8 system-ui, -apple-system, "Segoe UI", "Microsoft YaHei", sans-serif; }}
    a {{ color: inherit; }}
    a:focus-visible, button:focus-visible {{ outline: 2px solid var(--focus); outline-offset: 5px; }}
    .page {{ width: min(calc(100% - 40px), 824px); margin: 0 auto; }}
    .top {{ display: flex; justify-content: space-between; align-items: center; min-height: 72px; border-bottom: 1px solid var(--line); }}
    .who {{ display: flex; align-items: center; gap: 12px; text-decoration: none; font-weight: 680; letter-spacing: .015em; }}
    .portrait {{ width: 34px; height: 34px; border-radius: 50%; display: block; object-fit: cover; }}
    .top nav {{ display: flex; gap: 22px; font-size: 14px; }}
    .top nav a {{ text-decoration: none; color: var(--muted); }}
    .top nav a:hover {{ color: var(--link); }}
    main {{ padding: 33px 0 36px; }}
    .intro {{ display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.08fr); gap: 38px; align-items: center; }}
    .version {{ display: inline-flex; align-items: center; gap: 8px; margin: 0 0 10px; font: 12px/1.8 Consolas, "IBM Plex Mono", monospace; color: var(--muted); letter-spacing: .055em; }}
    .version::before {{ content: ""; display: inline-block; width: 6px; height: 6px; border-radius: 50%; background: var(--rose); box-shadow: 0 0 10px var(--rose); }}
    h1 {{ font-size: clamp(2.6rem, 7vw, 4.4rem); line-height: 1.08; letter-spacing: -.06em; margin: 0 0 16px; font-weight: 730; }}
    .summary {{ max-width: 28em; margin: 0 0 19px; color: var(--muted); line-height: 1.9; }}
    .actions {{ display: flex; flex-wrap: wrap; gap: 11px; margin: 0; padding: 0; list-style: none; }}
    .actions a {{ display: inline-flex; align-items: center; justify-content: center; gap: 10px; min-height: 39px; padding: 6px 17px; border-radius: 6px; font-size: 14px; font-weight: 600; text-decoration: none; }}
    .primary {{ color: #21171f; background: #ffad99; }}
    .primary:hover {{ background: #ffd0aa; }}
    .secondary {{ color: var(--ink); border: 1px solid var(--line); }}
    .secondary:hover {{ border-color: var(--link); color: var(--link); }}
    .play {{ padding: 0; border: 0; border-radius: 10px; background: var(--stage); overflow: hidden; position: relative; display: block; line-height: 0; }}
    .play svg {{ display: block; width: 100%; height: auto; border-radius: 10px; }}
    .play::after {{ content: ""; position: absolute; inset: 0; border-radius: 10px; box-shadow: inset 0 0 0 1px #d896b622; pointer-events: none; }}
    .play .scene {{ cursor: pointer; pointer-events: all; }}
    .play .scene:focus-visible {{ outline: none; }}
    .play:has(.scene:focus-visible) {{ outline: 2px solid var(--focus); outline-offset: 4px; }}
    .play .mainstage {{ transition: filter .20s ease-out; }}
    .play .scene:hover .mainstage, .play:hover .mainstage {{ filter: drop-shadow(0 0 20px #ff628a66); }}
    .play .scene.is-tapped .mainstage {{ filter: drop-shadow(0 0 29px #ff8aa7b3); }}
    .play .ringeffect.rim {{ transition: opacity .15s ease-out; }}
    .play .scene:hover .ringeffect.rim {{ opacity: 1; }}
    .play .scene.is-tapped .ringeffect {{ opacity: 1; animation: ring-out .40s ease-out both; }}
    .play .ringeffect:not(.rim) {{ opacity: 0; pointer-events: none; }}
    .play .pulse, .play .scene .coordinate, .play .scene .auraglow, .play .scene .spark, .play .scene .rippulse {{ display: none !important; }}
    .play .scene > g:not(.mainstage) {{ display: none !important; }}
    @keyframes ring-out {{ from {{ opacity: .65; }} to {{ opacity: 0; }} }}
    .under {{ display: flex; justify-content: space-between; gap: 12px; margin: 15px 1px 0; font-size: 13px; line-height: 1.7; color: var(--muted); }}
    #live-copy {{ margin: 0; }}
    .play-label {{ flex: 0 0 auto; color: var(--link); }}
    .more {{ border-top: 1px solid var(--line); padding-top: 26px; margin-top: 34px; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.08fr); gap: 38px; align-items: start; }}
    h2 {{ font-size: 16px; line-height: 1.6; margin: 0 0 12px; font-weight: 660; }}
    .shot {{ display: block; border: 1px solid var(--line); border-radius: 8px; overflow: hidden; line-height: 0; }}
    .shot img {{ width: 100%; height: auto; display: block; }}
    .shot:hover {{ border-color: var(--link); }}
    .also {{ display: flex; flex-wrap: wrap; gap: 7px 18px; font-size: 14px; margin: 0 0 18px; padding: 0; list-style: none; }}
    .also a {{ color: var(--link); text-underline-offset: .24em; }}
    .stack {{ margin: 0; color: var(--muted); font-size: 14px; }}
    .foot {{ padding: 0 0 36px; border-top: 1px solid var(--line); color: var(--muted); font-size: 12px; }}
    .foot p {{ margin: 22px 0 0; }}
    @media (max-width: 720px) {{
      .top nav {{ gap: 16px; }}
      main {{ padding-top: 26px; }}
      .intro, .more {{ grid-template-columns: 1fr; gap: 25px; }}
      h1 {{ font-size: clamp(2.6rem, 12vw, 4rem); }}
      .summary {{ margin-bottom: 16px; }}
      .play {{ max-width: 560px; }}
      .more {{ margin-top: 27px; }}
      .under {{ margin-top: 10px; font-size: 12px; }}
      .foot {{ padding-bottom: 28px; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .play .mainstage, .play .ringeffect.rim {{ transition: none; }}
      .play .scene.is-tapped .ringeffect {{ animation: none; }}
    }}
  </style>
</head>
<body>
  <header class="page top">
    <a class="who" href="https://github.com/YM555"><img class="portrait" src="https://github.com/YM555.png?size=80" width="34" height="34" alt="YM555 的头像">YM555</a>
    <nav aria-label="GitHub"><a href="https://github.com/YM555?tab=repositories">仓库</a><a href="https://github.com/YM555/knock/releases">版本</a></nav>
  </header>
  <main class="page">
    <section class="intro" aria-labelledby="project-title">
      <div>
        <p class="version">v{version} · Windows</p>
        <h1 id="project-title">knock</h1>
        <p class="summary">{description}</p>
        <ul class="actions">
          <li><a class="primary" href="https://github.com/YM555/knock/releases/latest">下载</a></li>
          <li><a class="secondary" href="https://github.com/YM555/knock">查看源码 <span aria-hidden="true">↗</span></a></li>
        </ul>
      </div>
      <div>
        <button class="play" type="button" aria-label="打开 knock 项目" aria-controls="live-copy" aria-pressed="false">
          <svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" role="group" data-knock-href="https://github.com/YM555/knock" aria-labelledby="title desc" viewBox="0 0 1280 640" width="1280" height="640" id="knock-art">
          <title id="title">YM555 — Make a little noise.</title>
          <desc id="desc">Night-violet editorial cover with an over-sized porcelain YM555 wordmark and a rose-enamel heart pin on a magenta doorway. A glossy ivory card reads PRESS TO MAKE A LITTLE NOISE. A pink ribbed strip reads knock knock. The footer points to an open-source desktop API client, knock, built with Tauri 2, Rust and React.</desc>
          <defs>
              <linearGradient id="night" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#24182e"/><stop offset=".58" stop-color="#1a121f"/><stop offset="1" stop-color="#150e20"/></linearGradient>
              <linearGradient id="door" x1="0" y1="1" x2="1" y2="0"><stop stop-color="#221626"/><stop offset="1" stop-color="#3b2437"/></linearGradient>
              <linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffd7b8"/><stop offset=".25" stop-color="#ffc0b3"/><stop offset=".5" stop-color="#ff7895"/><stop offset=".78" stop-color="#d74872"/><stop offset="1" stop-color="#ffa58d"/></linearGradient>
              <linearGradient id="rimfold" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#9b3556"/><stop offset=".33" stop-color="#d25675"/><stop offset=".66" stop-color="#5a283b"/><stop offset="1" stop-color="#a13c53"/></linearGradient>
              <linearGradient id="enamel" x1=".15" y1="0" x2=".85" y2="1"><stop stop-color="#fc8ea3"/><stop offset=".32" stop-color="#e15576"/><stop offset=".62" stop-color="#b43864"/><stop offset="1" stop-color="#77385c"/></linearGradient>
              <linearGradient id="roseglass" x1="0" y1="0" x2=".8" y2="1"><stop stop-color="#ffc199"/><stop offset=".5" stop-color="#ff8b9e"/><stop offset="1" stop-color="#ec527d"/></linearGradient>
              <radialGradient id="aura"><stop stop-color="#ff698b" stop-opacity=".21"/><stop offset=".58" stop-color="#ee5089" stop-opacity=".06"/><stop offset="1" stop-color="#e71e67" stop-opacity="0"/></radialGradient>
              <linearGradient id="beam" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ff9aa6" stop-opacity=".08"/><stop offset="1" stop-color="#ff9aa6" stop-opacity="0"/></linearGradient>
              <linearGradient id="ivory" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff6e9"/><stop offset="1" stop-color="#eecdbd"/></linearGradient>
              <radialGradient id="softshadow" cx=".5" cy=".5" r=".5"><stop stop-color="#09050c" stop-opacity=".8"/><stop offset=".7" stop-color="#09050c" stop-opacity=".34"/><stop offset="1" stop-color="#09050c" stop-opacity="0"/></radialGradient>
              <linearGradient id="tip" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffa980"/><stop offset="1" stop-color="#ff547b"/></linearGradient>
              <linearGradient id="punch" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#ff668b"/><stop offset=".4" stop-color="#ffd39d"/><stop offset=".8" stop-color="#fff0dd"/></linearGradient>
              <filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".72" numOctaves="3" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>
              <clipPath id="clip"><rect width="1280" height="640"/></clipPath>
              <clipPath id="doorClip"><path d="M854 508V158c0-49 28-79 66-79s66 30 66 79v350Z"/></clipPath>
              <pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><path d="M-1 3h10" stroke="#ffabc0" stroke-opacity=".15" stroke-width="2"/></pattern>
              <pattern id="rib" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#2b1d32"/><rect width="3" height="8" fill="#4b304a"/><rect x="6" width="1" height="8" fill="#0d0913"/><rect y="6" width="8" height="2" fill="#0a0713" fill-opacity=".26"/></pattern>
              </defs>
          <rect width="1280" height="640" fill="url(#night)"/>
                  <g clip-path="url(#clip)">
                    <!-- Atmosphere, roughly painted without stock material -->
                    <ellipse cx="1002" cy="378" rx="375" ry="320" fill="url(#aura)"/>
                    <path d="M0 420V0h514L1000 0 750 292 0 598Z" fill="url(#beam)"/>
                    <g fill="none" stroke="#da7095" opacity=".22">
                      <path d="M425 0A268 268 0 0 1 688 262" stroke-width="1"/>
                      <path d="M441 0A246 246 0 0 1 686 227" stroke-width="1"/>
                      <circle cx="431" cy="75" r="328" stroke-dasharray="2 19"/>
                    </g>
                    <g fill="#ffd1bb"><circle cx="431" cy="75" r="4"/><circle cx="1121" cy="66" r="2.2"/><circle cx="787" cy="136" r="1.8"/><circle cx="1201" cy="143" r="2"/></g>
                    <g opacity=".45">
                      <circle cx="1097" cy="100" r="8" fill="#ff6486"/>
                      <circle cx="1109" cy="113" r="4" fill="#ffd394"/>
                      <path d="M1152 61l1 10 10 1-10 1-1 10-1-10-10-1 10-1Z" fill="#ffe8ce"/>
                    </g>
                    <rect x="0" y="0" width="1280" height="640" filter="url(#grain)" opacity=".055"/>
                    <g fill="url(#hatch)" opacity=".65">
                      <path d="M1 528h148v112H1z"/><path d="M1192 561h88v79h-88z"/>
                    </g>
          
                    <!-- The door is an oversized portal, deliberately cropped by the top edge -->
                    <g transform="translate(930 350) rotate(6) translate(-930 -350)">
                      <ellipse cx="932" cy="534" rx="239" ry="32" fill="url(#softshadow)"/>
                      <path d="M797 515V126l16-17h231l17 17v389l-35 21H829Z" fill="#0e0a15" stroke="#754153" stroke-opacity=".48"/>
                      <path d="M810 504V129l13-16h216l15 16v375l-29 16H825Z" fill="url(#door)" stroke="#f3779a" stroke-opacity=".27"/>
                      <path d="M807 504V130l15-17M1028 507V129l15 17" fill="none" stroke="#ffb0bd" stroke-opacity=".26"/>
                      <path d="M821 506V134M1045 508V139" fill="none" stroke="#130c1b" stroke-width="3"/>
                      <path d="M864 180q30-82 106-76 59 2 73 64" fill="#ff9aad" fill-opacity=".065" stroke="#ff8da8" stroke-opacity=".2"/>
                      <g clip-path="url(#doorClip)">
                        <rect x="830" y="74" width="178" height="439" fill="url(#hatch)" opacity=".37"/>
                        <path d="M939 120 839 502 1045 521 1005 107Z" fill="#ff9fb8" opacity=".047"/>
                        <path d="M813 489 1037 434" stroke="#100b1b" stroke-width="13" opacity=".6"/>
                        <g fill="#120d1b">
                          <circle cx="825" cy="482" r="3"/><circle cx="825" cy="494" r="3"/><circle cx="1028" cy="439" r="3"/><circle cx="1028" cy="451" r="3"/>
                        </g>
                        <path d="M826 478 1028 435" stroke="#ffa8bd" stroke-opacity=".22"/>
                        <!-- magnetic release highlight; small asymmetry against a symmetric badge -->
                        <path d="M1049 267q-5 44-22 77" fill="none" stroke="#ffcdb5" stroke-width="3" opacity=".52"/>
                      </g>
                      <path d="M801 516 828 509 1025 466 1055 480 1026 498 801 528Z" fill="#4e2d46" stroke="#b66e86" stroke-opacity=".34"/>
                      <path d="M815 520 1027 478 1048 485 1021 496 810 533Z" fill="#1b1121"/>
                      <g class="scene" role="link" tabindex="0" aria-label="打开 YM555 的 knock 项目" aria-pressed="false" aria-controls="live-copy"><g transform="translate(840 303) rotate(-12)"><g class="mainstage" style="transform-origin:840px 303px">
                        <circle r="150" fill="url(#softshadow)" opacity=".8"/>
                        <circle r="139" fill="#4e263d"/>
                        <circle class="ringeffect rim" r="141" fill="none" stroke="url(#punch)" stroke-width="2.6" stroke-linecap="round" pathLength="100" stroke-dasharray="18 100" stroke-dashoffset="-55"/><circle r="139" fill="url(#rimfold)" stroke="#200f21" stroke-width="4"/>
                        <circle r="132" fill="url(#rim)" stroke="#ffc4ae" stroke-opacity=".83" stroke-width="1.2"/>
                        <circle r="122" fill="#e47182" stroke="#591f39" stroke-width="3"/>
                        <circle r="120" fill="none" stroke="#ffcfb0" stroke-opacity=".6"/>
                        <circle r="113" fill="none" stroke="#662c42" stroke-opacity=".55"/>
                        <circle r="110" fill="none" stroke="#ffc5a8" stroke-opacity=".5"/>
                  <circle r="105" fill="url(#enamel)" stroke="#6e2546" stroke-width="1.4"/>
                        <circle r="97" fill="none" stroke="#ffc8b9" stroke-opacity=".39" stroke-width="1.5"/>
                        <circle r="66" fill="#8c3352" fill-opacity=".53"/>
                        <!-- gloss ramps, with a cutaway for the ivory key -->
                        <path d="M-103-17A104 104 0 0 1 31-99Q-39-76-75-44Z" fill="#fff6e8" opacity=".15"/>
                        <path d="M97 22A100 100 0 0 1 50 91Q81 65 88 20Z" fill="#ffb4b2" opacity=".14"/>
                        <path d="M-66 48Q-74-36-17-62Q22-45 10-7L30 28Q24 57-3 55L-11 68Q-52 69-66 48Z" fill="#24152c" opacity=".26" transform="translate(4 6)"/>
                        <path d="M-66 48Q-74-36-17-62Q22-45 10-7L30 28Q24 57-3 55L-11 68Q-52 69-66 48Z" fill="url(#ivory)" stroke="#7e3b4e" stroke-width="1.8"/>
                        <path d="M-66 48Q-38 37-12 9Q-30-18-17-61" fill="none" stroke="#b0696d" stroke-width="1.5" opacity=".8"/>
                        <path d="M-59 43Q-34 31-14 5L-8 16 23 18 16 38Q-34 63-69 55" fill="#ffe0cb" fill-opacity=".35"/>
                        <path d="M-32 4Q-14-24-28-52M-29 36q19-13 20-32" fill="none" stroke="#aa686e" stroke-width="1.4" opacity=".46"/>
                        <path d="M18 15 42 22 54 12" fill="none" stroke="#ffe7d1" stroke-width="2.4" stroke-linecap="round" opacity=".75"/>
                        <!-- Luminous rim, and one distinct rose tick --><circle class="pulse" cx="25" cy="-10" r="151" fill="none" stroke="#ff9cae" stroke-width="1.8" opacity="0" pointer-events="none"/>
                        <g fill="#135248" stroke="#481d34" stroke-width=".9">
                          <circle cx="0" cy="-108" r="2"/><circle cx="30" cy="-104" r="2"/><circle cx="-34" cy="-102" r="2"/><circle cx="64" cy="-88" r="2"/><circle cx="-68" cy="-83" r="2"/><circle cx="90" cy="-61" r="2"/><circle cx="-93" cy="-55" r="2"/><circle cx="108" cy="-29" r="2"/><circle cx="-109" cy="-21" r="2"/><circle cx="109" cy="9" r="2"/><circle cx="-104" cy="30" r="2"/><circle cx="102" cy="47" r="2"/><circle cx="-89" cy="68" r="2"/><circle cx="85" cy="76" r="2"/><circle cx="-64" cy="90" r="2"/><circle cx="61" cy="97" r="2"/><circle cx="-30" cy="106" r="2"/><circle cx="25" cy="109" r="2"/><circle cx="0" cy="111" r="1.5"/>
                        </g><g class="coordinate" transform="translate(584 310)" fill="#f6ccd2" font-family="IBM Plex Mono" font-size="10"><text y="0" letter-spacing="2" fill="#e3afc5">THE DOORBELL</text><path d="M0 10H94" stroke="#a76882" stroke-opacity=".6"/><text y="33" letter-spacing="1">移过来，推一下。</text><text y="51" letter-spacing="1.1" fill="#ffbe9f">CLICK / 打开 KNOCK ↗</text></g></g>
          <g class="auraglow" style="transform-origin:1002px 378px" pointer-events="none"><ellipse cx="1002" cy="378" rx="358" ry="296" fill="url(#aura)"/></g>
          <g class="spark" pointer-events="none"><circle cx="647" cy="249" r="1.7" fill="#ffe6c7"/><circle cx="1065" cy="606" r="2.5" fill="#ffd394"/><circle cx="617" cy="458" r="1.5" fill="#ffa0b8"/><circle cx="1209" cy="402" r="1.6" fill="#ffd7bd"/></g>
          </g>
                        <circle cx="7" cy="120" r="6" fill="#ff6486" stroke="#69203d" stroke-width="2"/>
                        <path d="M5 118a3 3 0 0 1 4 0" fill="none" stroke="#ffacc2" stroke-width="1.4" stroke-linecap="round"/>
                        <!-- Lower arc is brightened on snap -->
                        <!-- Plate shadows have gentle drop, not distracting continuous rotation -->
                        <circle cx="121" cy="-74" r="4.3" fill="#29152d" stroke="#b8667c" stroke-width="1"/><path d="m121-76 1 3 1-3" stroke="#ffa6a9" fill="none"/><circle cx="120" cy="-73" r="1.2" fill="#ffb791"/>
                        <path d="M-109 17q-3 16 2 25M-98 55q5 13 12 20" fill="none" stroke="#fff5d9" stroke-width="2.2" stroke-linecap="round" opacity=".78"/>
                      </g>
                    </g>
                    <!-- brass chain and clip ties the frame to the pink plate -->
                    <g transform="translate(662 377) rotate(-11)" fill="none" stroke-linecap="round">
                      <ellipse cx="0" cy="0" rx="84" ry="23" fill="url(#softshadow)" stroke="none" opacity=".65"/>
                      <path d="M-51-6C-21 27 38 2 56-18" stroke="#9c526e" stroke-width="5"/>
                      <path d="M-54-6C-19 22 32 1 52-13" stroke="#ffc5ac" stroke-width="1.5" stroke-dasharray="4 3"/>
                      <g transform="translate(55 -16) rotate(-31)" stroke="#be7183" stroke-width="3"><rect x="-5" y="-13" width="10" height="20" rx="5"/><rect x="-5" y="-3" width="10" height="20" rx="5"/></g>
                      <path d="M-61-7 72-29" stroke="#e49ba6" stroke-width="2.8"/><path d="M-62-9 70-30" stroke="#ffe0ce" stroke-width="1"/>
                    </g>
                    <g transform="translate(733 364) rotate(-12)">
                      <rect x="-152" y="-68" width="317" height="159" rx="5" fill="#0e0916" opacity=".67"/>
                      <rect x="-161" y="-80" width="320" height="164" rx="5" fill="url(#ivory)" stroke="#ffd7b6" stroke-width="1.5"/>
                      <rect x="-153" y="-72" width="304" height="148" rx="1" fill="none" stroke="#9f5c70" stroke-width="1.2"/>
                      <circle cx="-140" cy="-59" r="2.4" fill="#994e66"/><circle cx="138" cy="-59" r="2.4" fill="#994e66"/><circle cx="-140" cy="63" r="2.4" fill="#994e66"/><circle cx="138" cy="63" r="2.4" fill="#994e66"/>
                      <text x="-127" y="-30" fill="#854354" font-family="IBM Plex Mono" font-size="13" letter-spacing="2.8" font-weight="500">PRESS TO MAKE A LITTLE NOISE</text>
                      <text x="-127" y="33" fill="#2a152d" font-family="Bodoni Moda" font-size="64" font-weight="700" font-style="italic" letter-spacing="-1.3">YM555<tspan dx="-11" dy="-1" font-family="IBM Plex Mono" font-size="27" font-weight="500" fill="#d13664">●</tspan></text>
                      <text x="-124" y="61" fill="#6b4055" font-family="IBM Plex Mono" font-size="12" letter-spacing="1.6">里 面 有 写 代 码 的 人</text>
                      <g transform="translate(110 49)"><rect x="-3" y="-16" width="25" height="26" rx="3" fill="#bb4767" fill-opacity=".14" stroke="#bd566f"/><path d="m3-4 6 7 6-7" fill="none" stroke="#af4968" stroke-width="2"/></g>
                    </g>
                    <path d="M-174 478Q702 599 1327 425" fill="none" stroke="#8e4b62" stroke-opacity=".39" stroke-width="1"/>
                    <path d="M-174 480Q702 601 1327 427" fill="none" stroke="#ffe4c2" stroke-opacity=".12"/>
          
                    <!-- Ribbed strip repeats the idea of the physical key -->
                    <path d="M0 582Q598 496 1280 562V642H0Z" fill="#110c19"/>
                    <g transform="translate(640 598) rotate(-4.2) translate(-640 -598)">
                      <rect x="0" y="566" width="1290" height="63" fill="url(#rib)"/>
                      <path d="M0 566h1290M0 629h1290" stroke="#cf859a" stroke-opacity=".55"/>
                      <path d="M0 568h1290" stroke="#ffd9b9" stroke-opacity=".27"/><circle cx="78" cy="594" r="2.5" fill="#ff685e"/><g fill="none" stroke="#ff9e9e" stroke-width="1.5" stroke-linecap="round"><path class="rippulse" d="M114 594q-5 5 0 15M118 591q-9 8 0 21"/><path class="rippulse rmid" d="M140 594q5 5 0 15M136 591q9 8 0 21"/></g><circle cx="78" cy="594" r="2.5" fill="#ff685e"/>
                      <text y="606" fill="#ffb8af" font-family="IBM Plex Mono" font-weight="500" font-size="22" letter-spacing="9">KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK KNOCK</text>
                    </g>
          
                    <!-- Identity marker: all readable type stays outside the portal -->
                    <g transform="translate(51 727)">
                      <path d="M14 0Q0 0 0 14L0 37 M14 0H153" fill="none" stroke="#e398a1" stroke-opacity=".66"/>
                      <path d="m8 8 7 14 7-14M22 22V8l8 10V8M22 22l-8-10" fill="none" stroke="#ffd7c1" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                      <text x="48" y="18" fill="#ffceb9" font-family="IBM Plex Mono" font-size="12" font-weight="500" letter-spacing="1.7">PERSONAL FIELD NOTES</text>
                      <text x="48" y="33" fill="#b690a7" font-family="IBM Plex Mono" font-size="8.5" letter-spacing="2.2">CODE  /  PEOPLE  /  PIXELS</text>
                    </g>
                    <g transform="translate(131850 130)">
                      <circle cx="0" cy="0" r="2.4" fill="#ff6486"/><text x="11" y="4" fill="#ffaeaa" font-family="IBM Plex Mono" font-size="9" letter-spacing="1.6">FIELD NOTES</text>
                    </g>
                    <g transform="translate(52 192)" font-family="Bodoni Moda" font-weight="700" font-size="181" font-style="italic" letter-spacing="-9">
                      <title>YM555</title>
                      <text x="6" y="6" fill="#07070c" opacity=".78">YM555</text>
                      <text x="6" y="6" fill="none" stroke="#91556e" stroke-width="1" opacity=".44">YM555</text>
                      <text x="0" y="0" fill="url(#ivory)">YM555</text>
                    </g>
                    <g transform="translate(1689 493)">
                      <rect y="-16" width="36" height="1" fill="#ffa89c"/>
                      <path d="M0-18v-8M4-18v-5" stroke="#ffa89c"/>
                      <text x="48" y="48" fill="#ffa89c" font-family="IBM Plex Mono" font-weight="500" font-size="9" letter-spacing="2.8">FIELD NOTES</text>
                      <text x="4" y="45" fill="#ffb19e" font-family="IBM Plex Sans" font-weight="500" font-size="14" letter-spacing="3.8">MAKE A LITTLE NOISE.</text>
                      <text x="4" y="69" fill="#d0adbd" font-family="IBM Plex Sans" font-size="13" letter-spacing="1.7">敲一下。把想法做成真实的东西。</text>
                    </g>
                    <g transform="translate(58 390)">
                      <path d="M0 0H34" stroke="#9e687f"/><path d="m27-3 7 3-7 3" fill="none" stroke="#ffa89c"/>
                      <text x="47" y="4" fill="#f8c5b8" font-family="IBM Plex Mono" font-size="11" letter-spacing="1.7">OPEN ATELIER</text>
                    </g>
                    <!-- Actual public project, editorial annotation not a fake button -->
                    <g transform="translate(51 462)">
                      <path d="M0 17H80M0 17V60" fill="none" stroke="#ffa89c" stroke-opacity=".6"/>
                      <text x="0" y="8" fill="#ffa89c" font-family="IBM Plex Mono" font-size="10" letter-spacing="2.3">IN PUBLIC</text>
                      <text x="0" y="45" fill="#fff0dd" font-family="IBM Plex Sans" font-size="28" font-weight="600" letter-spacing="-.5">knock</text>
                      <path d="M114 34h54m-6-5 6 5-6 5" fill="none" stroke="#ffa89c"/>
                      <text x="186" y="29" fill="#f6d4d1" font-family="IBM Plex Sans" font-size="15">桌面 API 调试，本地优先。</text>
                      <text x="186" y="47" fill="#c6a0b8" font-family="IBM Plex Mono" font-size="10" letter-spacing="1.5">TAURI 2  /  RUST  /  REACT</text>
                    </g>
                    <!-- the portrait's smaller companion mark -->
                    <g transform="translate(1221 38)">
                      <path d="M0 0h13M13 0v13" stroke="#e496a3" stroke-opacity=".55"/>
                      <text x="-7" y="192" font-family="IBM Plex Mono" font-size="10" letter-spacing="3" fill="#d7a7b8" transform="translate(188 4) rotate(90)">THIS SIDE UP / KEEP MAKING</text>
                    </g>
                  </g>
                  
          </svg>
        </button>
        <div class="under"><p id="live-copy" role="status" aria-live="polite">点一下，打开 knock。</p><span class="play-label" aria-hidden="true">点门环</span></div>
      </div>
    </section>
    <section class="more" aria-label="项目详情和其他仓库">
      <div>
        <h2>界面</h2>
        <a class="shot" href="https://github.com/YM555/knock"><img src="{screenshot}" width="1440" height="900" loading="lazy" alt="knock 主界面：左边是请求列表，中间是 JSON 编辑器，下面是响应体。"></a>
      </div>
      <div>
        <h2>其他仓库</h2>
        <ul class="also">
          <li><a href="https://github.com/YM555/Rain-cloud">Rain-cloud</a></li>
          <li><a href="https://github.com/YM555/dateparser">dateparser</a></li>
          <li><a href="https://github.com/YM555/notes">notes</a></li>
        </ul>
        <p class="stack">Rust、Tauri、React 和 SQLite。</p>
      </div>
    </section>
  </main>
  <footer class="page foot"><p>YM555 · <a href="https://github.com/YM555/knock">MIT License</a></p></footer>
  <script src="assets/knock-live.js"></script>
</body>
</html>
'''


def main():
    (ROOT / 'index.html').write_text(page(), encoding='utf-8')
    print('已生成 index.html')


if __name__ == '__main__':
    main()
