"""仅从 YM555 的公开仓库生成主页；不读取凭据、不写入私密仓库。"""
from html import escape
from pathlib import Path
from urllib.error import URLError, HTTPError
from urllib.parse import urlparse
from urllib.request import ProxyHandler, Request, build_opener, HTTPSHandler
import ssl
import certifi
import argparse
import json
import os
import re
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from simple_page import page as page_text


def get_json(url, opener):
    import time
    for attempt in range(2):
        req = Request(url, headers={'User-Agent': 'YM555-public-profile', 'Accept': 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28'})
        try:
            with opener.open(req, timeout=15) as response:
                if response.status != 200:
                    raise ValueError('GitHub 接口未返回 200')
                body = response.read()
                try:
                    return json.loads(body)
                except ValueError:
                    # 不把被截断、带 HTML 错误页或代理提示的响应当成有效数据。
                    if os.environ.get('PROFILE_REFRESH_DEBUG'):
                        print('接口返回非 JSON:', body[:420].decode('utf-8','replace').replace('\n',' ')[:240], file=sys.stderr)
                    # 下一次重试仍走同一个固定 GitHub 地址，不更换来源或传输凭据。
                    if attempt:
                        raise
                    time.sleep(0.5)
                    continue
        except (URLError, ValueError, OSError) as error:
            # 公共接口偶尔返回不完整的响应，非 JSON 的 404 不应当作“没有正式版”。
            if isinstance(error, HTTPError) or attempt:
                raise
            time.sleep(0.6)


def validate_project(repo, owner):
    url = repo.get('html_url', '')
    if (repo.get('owner', {}).get('login', '').lower() != owner.lower()
            or not url.startswith('https://github.com/' + owner + '/')
            or urlparse(url).netloc != 'github.com'
            or repo.get('visibility') != 'public'
            or repo.get('private') or repo.get('fork') or repo.get('disabled')
            or repo.get('archived') or not repo.get('name') or len(repo['name']) > 100):
        raise ValueError('不是可展示的公开自有仓库')


def render(repo, latest_release, readme, owner='YM555'):
    validate_project(repo, owner)
    name = escape(repo['name'], quote=True)
    url = escape(repo['html_url'], quote=True)
    markup = page_text()
    old = '<a href="https://github.com/YM555/knock">knock</a>'
    assert markup.count(old) == 1
    markup = markup.replace(old, f'<a href="{url}">{name}</a>', 1)
    if url != 'https://github.com/YM555/knock':
        plain_name = escape(repo['name'], quote=False)
        readme = readme.replace('https://github.com/YM555/knock', url).replace('**knock**', f'**{plain_name}**')
    if not (latest_release and not latest_release.get('draft') and latest_release.get('tag_name')):
        # 没有正式版本时只保留版本记录链接，不提供“下载”假入口。
        markup = markup.replace('https://github.com/YM555/knock/releases/latest', url + '/releases')
        readme = re.sub(r'\[下载 Windows 版\]\([^)]+/releases/latest\)\s*·\s*', '', readme)
        readme = readme.replace('/releases/latest', '/releases')
    return markup, readme


def main():
    args = argparse.ArgumentParser()
    args.add_argument('--owner', default='YM555')
    args.add_argument('--offline', action='store_true')
    args.add_argument('--out', type=Path, default=ROOT)
    args.add_argument('--check', action='store_true')
    opts = args.parse_args()
    if opts.owner != 'YM555':
        raise SystemExit('主页文案对应 YM555；不用于其他账号。')
    if opts.offline:
        projects = json.loads((ROOT / 'review' / 'repos-public.json').read_text(encoding='utf-8'))
        release = {'tag_name': 'v0.12.10'} if any(p['name'] == 'knock' for p in projects) else None
        chosen = next((p for p in projects if p['name'].lower() == 'knock'), None)
    else:
        proxy = os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
        handlers = [HTTPSHandler(context=ssl.create_default_context(cafile=certifi.where()))]
        if proxy:
            p = urlparse(proxy)
            assert p.scheme == 'http' and p.hostname in ('127.0.0.1', 'localhost') and not p.username and not p.password
            # 系统代理仅服务外网 GitHub；不得用于 localhost 或回环地址。
            handlers.append(ProxyHandler({'https': proxy, 'http': proxy}))
        opener = build_opener(*handlers)
        try:
            projects = get_json(f'https://api.github.com/users/{opts.owner}/repos?type=owner&sort=updated&per_page=100', opener)
            chosen = next(r for r in projects if r['name'].lower() == 'knock')
            validate_project(chosen, opts.owner)
            try:
                # GitHub 对 HTML 版本的 /latest 会跳转，API 的 releases/latest 才返回版本 JSON。
                release = get_json('https://api.github.com/repos/' + chosen['full_name'] + '/releases/latest', opener)
            except (URLError, ValueError, OSError) as error:
                if not (isinstance(error, HTTPError) and error.code == 404):
                    raise
                release = None
        except (URLError, ValueError, OSError) as error:
            print('GitHub 拉取失败，保留当前已发布的主页：', type(error).__name__, str(error)[:100], file=sys.stderr)
            return 1
    if not opts.offline:
        chosen = next((r for r in projects if r['name'].lower() == 'knock'), None)
    if chosen is None:
        print('当前没有可展示的公开项目，保留已发布的主页。', file=sys.stderr)
        return 1
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    html, readme = render(chosen, release, readme, opts.owner)
    if not opts.check:
        opts.out.mkdir(parents=True, exist_ok=True)
        (opts.out / 'index.html').write_text(html, encoding='utf-8')
        (opts.out / 'README.md').write_text(readme, encoding='utf-8')
    print('公开项目校验通过：' + chosen['name'] + (' · 有正式版本' if release else ' · 无正式版本'))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
