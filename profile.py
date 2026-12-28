from pathlib import Path
import base64
import html

ROOT = Path(__file__).resolve().parent
LIGHTS = ('#17101e', '#23172e', '#fff0dd', '#ffa89c', '#ff6486', '#ffd394')


def portrait():
    # Use the public avatar on final GitHub images; local review stays offline.
    if (ROOT / 'avatar-remote.txt').is_file():
        return (ROOT / 'avatar-remote.txt').read_text(encoding='utf-8').strip()
    data = (ROOT / 'assets' / 'avatar.jpg').read_bytes()
    return 'data:image/jpeg;base64,' + base64.b64encode(data).decode('ascii')


def text(x, y, value, size, family='IBM Plex Mono', fill='#fff0dd', weight=400, extra=''):
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{html.escape(value)}</text>'

def build(compact=False):
    w, h = (860, 240) if compact else (1280, 640)
    defs = '''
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
    '''

    name='YM555'
    if compact:
        body = f'''
        <rect width="860" height="240" fill="url(#night)"/>
        <path d="M0 0h4v240H0z" fill="url(#punch)"/>
        {text(44,51,'RECORDED ON GITHUB  /  YM555',12,fill='#ffa89c',extra='letter-spacing="2.3"')}
        <text x="48" y="145" fill="none" stroke="url(#punch)" stroke-width="1.9" font-family="Bodoni Moda" font-weight="700" font-size="110" font-style="italic">Knock on.</text>
        <text x="49" y="145" fill="url(#punch)" font-family="Bodoni Moda" font-weight="700" font-size="110" font-style="italic">Knock on.</text>
        {text(52,193,'A LITTLE CODE. A LITTLE NOISE.',16,weight=500,extra='letter-spacing="1.7"')}
        <g transform="translate(598 44)">
          <path d="M0 0v97M0 0h209" stroke="#fdacc0" stroke-opacity=".42"/>
          <circle cx="0" cy="0" r="4" fill="#ffd394"/>
          <text x="13" y="16" fill="#ffa89c" font-family="IBM Plex Mono" font-size="10" letter-spacing="2.5">01 / IN PUBLIC</text>
          <text x="13" y="56" fill="#fff0dd" font-family="IBM Plex Sans" font-weight="500" font-size="24">knock</text>
          <text x="13" y="80" fill="#dbbcc6" font-family="IBM Plex Sans" font-size="13">API tooling, local-first.</text>
        </g>
        {text(598,184,'TAURI 2  /  RUST  /  REACT',10,fill='#cfa9b7',extra='letter-spacing="1.1"')}
        '''
    else:
        # Distressed bold display with a subtle rose-light reflection and a lower shadow.
        body = '''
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
            <g transform="translate(840 303) rotate(-12)">
              <circle r="150" fill="url(#softshadow)" opacity=".8"/>
              <circle r="139" fill="#4e263d"/>
              <circle r="139" fill="url(#rimfold)" stroke="#200f21" stroke-width="4"/>
              <circle r="132" fill="url(#rim)" stroke="#ffc4ae" stroke-opacity=".83" stroke-width="1.2"/>
              <circle r="122" fill="#e47182" stroke="#591f39" stroke-width="3"/>
              <circle r="120" fill="none" stroke="#ffcfb0" stroke-opacity=".6"/>
              <circle r="113" fill="none" stroke="#662c42" stroke-opacity=".55"/>
              <circle r="110" fill="none" stroke="#ffc5a8" stroke-opacity=".5"/>
        '''.replace('        <g transform="translate(840 303) rotate(-12)">','\n        <g transform="translate(840 303) rotate(-12)">',0).lstrip()+'''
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
              <!-- Luminous rim, and one distinct rose tick -->
              <g fill="#135248" stroke="#481d34" stroke-width=".9">
                <circle cx="0" cy="-108" r="2"/><circle cx="30" cy="-104" r="2"/><circle cx="-34" cy="-102" r="2"/><circle cx="64" cy="-88" r="2"/><circle cx="-68" cy="-83" r="2"/><circle cx="90" cy="-61" r="2"/><circle cx="-93" cy="-55" r="2"/><circle cx="108" cy="-29" r="2"/><circle cx="-109" cy="-21" r="2"/><circle cx="109" cy="9" r="2"/><circle cx="-104" cy="30" r="2"/><circle cx="102" cy="47" r="2"/><circle cx="-89" cy="68" r="2"/><circle cx="85" cy="76" r="2"/><circle cx="-64" cy="90" r="2"/><circle cx="61" cy="97" r="2"/><circle cx="-30" cy="106" r="2"/><circle cx="25" cy="109" r="2"/><circle cx="0" cy="111" r="1.5"/>
              </g>
              <circle cx="7" cy="120" r="6" fill="#ff6486" stroke="#69203d" stroke-width="2"/>
              <path d="M5 118a3 3 0 0 1 4 0" fill="none" stroke="#ffacc2" stroke-width="1.4" stroke-linecap="round"/>
              <!-- Lower arc is brightened on snap -->
              <circle cx="0" cy="0" r="142" fill="none" stroke="#ffd5a8" stroke-width="0" stroke-linecap="round" pathLength="100" stroke-dasharray="17 100" stroke-dashoffset="-57"/>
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
            <path d="M0 568h1290" stroke="#ffd9b9" stroke-opacity=".27"/>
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
            {sub}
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
        '''.lstrip().replace('{sub}', '''<text x="48" y="25" fill="#ffa89c" font-family="IBM Plex Mono" font-weight="500" font-size="16" letter-spacing="3.8">YM555</text>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" role="img" aria-labelledby="title desc" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<title id="title">YM555 — Make a little noise.</title>
<desc id="desc">{"A recorded typographic mark reading Knock on, with a reference to the local-first API project knock." if compact else "Night-violet editorial cover with an over-sized porcelain YM555 wordmark and a rose-enamel heart pin on a magenta doorway. A glossy ivory card reads PRESS TO MAKE A LITTLE NOISE. A pink ribbed strip reads knock knock. The footer points to an open-source desktop API client, knock, built with Tauri 2, Rust and React."}</desc>
<defs>{defs}</defs>
{body}
<style>{CORE_CSS}</style>
</svg>'''

CORE_CSS = '''
:root { --punch: 0; --turn: 0; --press: 0; }
.scene { cursor: default; }
@media (prefers-reduced-motion: no-preference) {
  .auraglow { animation: aura 7s ease-in-out infinite alternate; }
  .spark { animation: spark 4s ease-in-out infinite alternate; }
  .pulse { animation: pulse 2.8s ease-out infinite; }
  .tick { animation: tick 1.15s steps(2, end) infinite; }
  .tickquiet { opacity: .72; }
  .motiondot { animation: blink 2.1s ease-in-out infinite alternate; }
}
@keyframes aura { from { opacity: .81; } to { opacity: 1; transform: scale(1.03); } }
@keyframes spark { from { opacity: .45; } to { opacity: 1; } }
@keyframes pulse { from { opacity: .86; transform: translate(0,-1px); } to { opacity: 0; transform: translate(145px,-30px) scale(1.035); } }
@keyframes tick { from { opacity: .47; } to { opacity: 1; } }
@keyframes blink { from { opacity: .35; } to { opacity: 1; } }
'''

DECORATION = '''
<g class="auraglow" style="transform-origin:1002px 378px" pointer-events="none"><ellipse cx="1002" cy="378" rx="358" ry="296" fill="url(#aura)"/></g>
<g class="spark" pointer-events="none"><circle cx="647" cy="249" r="1.7" fill="#ffe6c7"/><circle cx="1065" cy="606" r="2.5" fill="#ffd394"/><circle cx="617" cy="458" r="1.5" fill="#ffa0b8"/><circle cx="1209" cy="402" r="1.6" fill="#ffd7bd"/></g>
'''
PIN_HIGHLIGHT = '''
<g class="mainstage" style="transform-origin:840px 303px">
  <circle cx="0" cy="0" r="142" fill="none" stroke="#1b1122" stroke-width="8" opacity=".66" pathLength="100" stroke-dasharray="17 100" stroke-dashoffset="-57"/>
  <circle class="pulse" cx="29" cy="-9" r="147" fill="none" stroke="#ff9cae" stroke-width="1.8" opacity="0" pathLength="100" stroke-dasharray="16 100" stroke-dashoffset="-61" pointer-events="none"/>
  <path d="M-72-82A112 112 0 0 1-5-111" stroke="#fff0db" stroke-width="2.1" stroke-linecap="round" fill="none" opacity=".75"/>
  <path class="pulse" d="M-122-54q7-15 19-24" fill="none" stroke="#ffe5bd" stroke-width="2.3" stroke-linecap="round" pointer-events="none"/>
</g>
'''
