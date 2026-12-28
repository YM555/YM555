#!/usr/bin/env python3
"""Refresh the project teaser from the account's public GitHub repositories.

Only GitHub API responses are fetched. No personal access token, cookies,
local private projects, or third-party services are required.
"""
from datetime import date
from html import escape
import argparse
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import urlparse
from urllib.request import ProxyHandler, Request, build_opener

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from profile import build  # noqa: E402
from build import art  # noqa: E402
import scene  # noqa: E402


def fetch_public(owner, opener):
    uri = f'https://api.github.com/users/{owner}/repos?type=owner&sort=updated&per_page=100'
    req = Request(uri, headers={'User-Agent':'YM555-profile-refresh', 'Accept':'application/vnd.github+json', 'X-GitHub-Api-Version':'2022-11-28'})
    with opener.open(req, timeout=25) as r:
        if r.status != 200:
            raise ValueError('GitHub 公开接口未返回 200')
        data = json.load(r)
    # 公开接口清楚区分 visibility；自己名下的公开仓库用给主页，绝不写出私密仓库信息。
    projects = [r for r in data if r.get('owner', {}).get('login', '').lower() == owner.lower()
                and r.get('visibility', 'public') == 'public' and r.get('fork') is False
                and not r.get('archived') and not r.get('disabled') and not r.get('private')]
    return projects


def render_project(project, clock_day):
    name = project['name']
    desc = project.get('description') or ''
    if name.lower() == 'knock' and project.get('language') == 'Rust':
        desc = '桌面 API 调试，本地优先。'
    elif name.lower() == 'knock' and desc.strip():
        desc = desc.strip()
    elif name.lower() == 'rain-cloud':
        desc = '一段 Java 小练习。'
    elif name.lower() == 'dateparser':
        desc = 'dateparser · 想法和代码放在一起。'
    elif name.lower() == 'notes':
        desc = '收进来，慢慢翻的笔记。'
    else:
        desc = desc.strip() or '一件公开的小制作。'
    if len(desc) > 34:
        desc = desc[:33].rstrip() + '…'
    tags = ' / '.join([str(project.get('language') or 'CODE').upper(),
                       *[str(t).upper() for t in project.get('topics', []) if str(t).lower() in ('mit-license', 'mit', 'license', 'api-client', 'desktop', 'tauri')][:2]])
    project_url = project['html_url']
    # Snapshots may come from the read-only API, where state fields are cached.
    # 原始链接必须仍指向真实公开账号的仓库，不能来自本地路径。
    if not project_url.startswith('https://github.com/YM555/') or any(c in project_url for c in ('"', '<', '>', "'", '&', ' ')):
        raise ValueError('需要标准 GitHub HTTPS 仓库地址')
    link = escape(project_url, quote=True)
    date_text = clock_day.split('-')[0] + ' / ' + clock_day[5:].replace('-', ' / ') + ' · PUBLIC'
    # 主海报在 art() 里嵌入项目文字，只刷新经 API 校验的公开仓库信息。
    s = art()
    s = s.replace('role="group" data-knock-href="https://github.com/YM555/knock"', 'role="group" data-knock-href="' + link + '"')
    lower = s.replace('aria-label="打开 YM555 的 knock 项目"', 'aria-label="打开 ' + escape(name, quote=True) + '"')
    lower = lower.replace('CLICK / 打开 KNOCK ↗', escape('CLICK / 打开 ' + name[:14].upper() + ' ↗'))
    lower = lower.replace('>knock</text>', '>' + escape(name) + '</text>', 1)
    lower = lower.replace('桌面 API 调试，本地优先。', escape(desc), 1)
    lower = lower.replace('TAURI 2  /  RUST  /  REACT', escape(tags), 1)
    lower = lower.replace('THIS SIDE UP / KEEP MAKING', date_text + ' / KEEP MAKING')
    assert lower != s
    return lower


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--owner', default='YM555')
    ap.add_argument('--out', type=Path, default=ROOT)
    ap.add_argument('--check', action='store_true', help='只验证当前图和公开接口，不写文件')
    ap.add_argument('--offline', action='store_true', help='不联网，基于本地项目数据生成检查稿')
    args = ap.parse_args()
    assert args.owner.replace('-', '').isalnum()
    if not args.offline and args.owner != 'YM555':
        raise ValueError('当前图稿使用 YM555 的署名；切换账号之前请同步修改视觉文件。')
    proxy = os.environ.get('HTTPS_PROXY')
    handlers = []
    if proxy:
        u = urlparse(proxy)
        assert u.scheme == 'http' and u.hostname in ('127.0.0.1', 'localhost') and not u.username
        handlers.append(ProxyHandler({'https': proxy}))
    opener = build_opener(*handlers)
    day = date.today().isoformat()
    if args.offline:
        # 检查专用、已筛选的公开数据。不要把本地临时网页的 HTML 写入 SVG。
        data = json.loads((ROOT/'review'/'repos-public.json').read_text(encoding='utf-8'))
        candidates = [r for r in data if r.get('visibility', 'public') == 'public' and not r.get('private') and not r.get('fork')]
    else:
        candidates = fetch_public(args.owner, opener)
    chosen = next((r for r in candidates if r['name'].lower() == 'knock'), candidates[0] if candidates else None)
    if chosen is None:
        raise SystemExit('当前没有可展示的公开项目，保留原图。')
    updated = render_project(chosen, day)
    if args.check:
        # 恢复后的公开首页也内联了门环和交互，只验证其存在，不改写任何线上文件。
        if not (ROOT/'index.html').is_file() or 'id="knock-art"' not in (ROOT/'index.html').read_text(encoding='utf-8'):
            raise SystemExit('公开主页图稿缺失，保留当前主页。')
        print(f'公开项目校验通过：{chosen["name"]} ({chosen["html_url"]})')
        print(f'图稿字节数：{len(updated.encode("utf-8"))}')
        return
    out = args.out
    (out/'assets').mkdir(parents=True, exist_ok=True)
    (out/'assets'/'hero.svg').write_text(updated, encoding='utf-8')
    # 每天可独立刷新海报；与配图、正文保持独立，不覆盖页面结构。
    # 项目文字已在 render_project 中按真实 API 字段编码和裁切。
    note = (ROOT/'README.md').read_text(encoding='utf-8')
    current = next(url for url in ('https://github.com/YM555/knock', 'https://github.com/YM555/Rain-cloud', 'https://github.com/YM555/dateparser', 'https://github.com/YM555/notes') if url in note)
    link = escape(chosen['html_url'], quote=True)
    # 项目文字链接由稳定模板维护；图稿与工作流只刷新项目的内容，不更改导航方式。
    line = next(t for t in note.splitlines() if '查看源码 / 探索项目' in t)
    if 'href="https://github.com/' in line:
        updated_line = re.sub(r'(href=")[^"]+("[^>]*>查看源码 / 探索项目)', lambda m: m[1]+link+m[2], line, count=1)
        note = note.replace(line, updated_line, 1)
    note = re.sub(r'(data-knock-href=")[^"]+(")', lambda m: m[1]+link+m[2], note, count=1) if 'data-knock-href="' in note else note
    (out/'README.md').write_text(note, encoding='utf-8')
    print(f'已刷新：{chosen["name"]} · {day}')

if __name__ == '__main__':
    main()
