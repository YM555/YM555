from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = 'https://github.com/YM555/YM555'
RAW = BASE + '/raw/refs/heads/main/assets/'
PAGES = 'https://github.com/YM555/YM555/actions/workflows/profile.yml'
RAW_MAIN = RAW + 'hero.svg'

# The rendered README uses GitHub's native Markdown wrapper. No third-party images, scripts, badges, counters or API keys.
readme = f'''**MAKE A LITTLE NOISE.**　敲敲门，把一个想法做成真实的东西。

<p align="center">
  <a href="{RAW_MAIN}" target="_blank" rel="noopener noreferrer">
    <img src="{RAW_MAIN}" alt="YM555 · Knock on — 点击打开动态门环版海报" width="1280" style="max-width:100%;height:auto">
  </a>
</p>

<p align="center">
  <a href="{RAW}knock-on.svg" target="_blank" rel="noopener noreferrer"><img src="{RAW}knock-on.svg" alt="Knock on — a little code, a little noise" width="860"></a>
</p>

<h3 align="center">敲敲看。把想法做成真实的东西。</h3>

[**打开动态版海报 ↗**]({RAW_MAIN})　·　直接看下方静态首页和项目文字。

## OPEN PROJECT / 在公开处打磨

<a href="https://github.com/YM555/knock"><img src="https://img.shields.io/badge/KNOCK-探索项目-f17593?style=for-the-badge&labelColor=271b30&logo=rust&logoColor=ffd0ba" alt="Knock · 探索项目" height="29"></a>
<img src="https://img.shields.io/badge/TAURI_2-RUST-ff9a9d?style=flat-square&labelColor=271b30" alt="Tauri 2 · Rust">
<img src="https://img.shields.io/badge/REACT-MIT-ff99a6?style=flat-square&labelColor=271b30" alt="React · MIT">

**[knock](https://github.com/YM555/knock)** 是一款**本地优先的桌面 API 调试客户端**。  
用 Tauri 2、Rust 和 React，把发送请求的日常收进自己的桌面。项目采用 MIT 许可。

<a href="https://github.com/YM555/knock">查看源码 / 探索项目 ↗</a> · <a href="https://github.com/YM555/knock/stargazers">Star 项目 ★</a>

<table><tr><td width="50%" valign="top">
<b>THE DOOR / 这扇门</b><br>
<a href="https://github.com/YM555/knock">knock</a><br>
<sub>本地优先 · API 调试 · 桌面客户端</sub>
</td><td width="50%" valign="top">
<b>THE CRAFT / 手里打造</b><br>
把一个顺手的小工具，慢慢打磨。 <br>
<sub>Tauri 2 / Rust / React / MIT</sub>
</td></tr></table>

## OTHER NOTES / 其他笔记

<table><tr>
<td width="33%" valign="top"><b>RAIN-CLOUD</b><br><a href="https://github.com/YM555/Rain-cloud">Rain-cloud ↗</a><br><sub>Java</sub></td>
<td width="33%" valign="top"><b>DATEPARSER</b><br><a href="https://github.com/YM555/dateparser">查看仓库 ↗</a><br><sub>Python · Java</sub></td>
<td width="33%" valign="top"><b>NOTES</b><br><a href="https://github.com/YM555/notes">查看仓库 ↗</a><br><sub>收集</sub></td>
</tr></table>

---

<p align="center">
  <sub><a href="https://github.com/YM555?tab=repositories">所有仓库</a> · <a href="{BASE}#design-source">这份设计的幕后</a></sub>
</p>
'''

# Put front matter and design notes after the README content, since GitHub strips HTML comment blocks from displayed Markdown.
front = []
def meta(k, v):
    front.append(f'{k}: {v!r}')
meta('title', 'YM555 / Knock on')
meta('description', 'YM555 的个人 GitHub 主页与原创动态门环海报。')
meta('lang', 'zh-CN')

notes = '''
---

<!-- Keep the top-level README positioned before the design details. -->
<a id="design-source"></a>

<details>
<summary><strong>这份设计 / THE ATELIER</strong></summary>

- **主题**：把「Knock」做成一个人与人之间打招呼的门。大胶囊牌用衬线斜体字和暖象牙牌面呼应开灯的瞬间；门环用头像中的玫瑰粉与莓紫，环形刻度和按钮是唯一的庆祝装置。
- **体验**：主图和独立铭牌作为 README 内的静态图片呈现；「打开动态版海报」指向可独立显示的会客厅，那里点按门环有发光、缩放和项目入口，支持键盘和减少动态效果。图稿不播放音频。GitHub 的静态渲染不保证运行动画，所以静态版和可动版各有明确入口。
- **固定链接**：上面用 GitHub `raw` + `fit=cover&seed=…` 的稳定链接，避免浏览器不同时间的缓存。仓库变化不需要前台远程 API 或在 README 中嵌入跟踪脚本。
- **动态内容**：通过 GitHub 公开仓库接口更新海报里的推荐项目、技术栈和首选项目链接，不保存凭据，不读取私密仓库。图稿由 Actions 定时刷新，也可在 Actions 中手动运行；接口异常时保留上次可用的版本。
- **支持的降级**：浏览器贴图未加载时，下面仍有可点击的文字；无法运行 SVG 动画时保留静态海报。SVG 自带的动效遵循「减少动态效果」。

用 Python 构建器生成图稿、个人会客厅和页面内联素材。可直接打开 `index.html` 预览，或在仓库中修改 `profile.py` 后再构建。图稿为原创矢量绘制，不依赖外部设计文件。

图稿与页面在本仓库独立渲染；无需第三方 Figma、图床或服务器。发布前预览为本地视觉模拟。GitHub 的实际渲染可能去掉部分 SVG 脚本或样式，页面保留一键打开的入口。

</details>
'''
(ROOT/'README.md').write_text('---\n' + '\n'.join(front) + '\n---\n\n' + readme + '\n' + notes, encoding='utf-8')
print('README 已生成',len(readme.encode('utf-8')),'bytes')
