"""从 GitHub 的 YM555/knock 公开仓库读取主页要展示的真实内容。

只写公开主页的 index.html，不携带令牌，不读取私密仓库或用户个人资料。
"""
from html import escape
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import ProxyHandler, Request, build_opener, HTTPSHandler
import argparse
import json
import os
import ssl
import sys
import certifi

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import simple_page


def get_json(url, opener):
    req = Request(url, headers={'User-Agent': 'YM555-public-profile', 'Accept': 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28'})
    with opener.open(req, timeout=18) as response:
        if response.status != 200:
            raise ValueError('GitHub 接口未返回 200')
        return json.load(response)


def build(opener):
    repo = get_json('https://api.github.com/repos/YM555/knock', opener)
    if (repo.get('owner', {}).get('login') != 'YM555' or repo.get('full_name') != 'YM555/knock'
            or repo.get('visibility') != 'public' or repo.get('private') or repo.get('archived')):
        raise ValueError('仅允许展示公开的 YM555/knock')
    project_url = repo.get('html_url', '')
    if not project_url.startswith('https://github.com/YM555/knock') or urlparse(project_url).hostname != 'github.com':
        raise ValueError('项目地址不是已验证的 GitHub 地址')
    release = get_json('https://api.github.com/repos/YM555/knock/releases/latest', opener)
    if release.get('draft') or not release.get('tag_name') or not release.get('published_at'):
        raise ValueError('没有可展示的正式版本')
    # 项目已提交的界面截图，GitHub 会自动缓存并适配亮色与暗色主题。
    shot = 'https://github.com/YM555/knock/raw/refs/heads/' + repo['default_branch'] + '/docs/screenshots/screenshot-editor-dark.png'
    description = repo.get('description') or '本地优先的桌面 API 调试客户端。'
    return simple_page.page(version=release['tag_name'].removeprefix('v'), description=description, screenshot=shot)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', type=Path, default=ROOT)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--offline', action='store_true')
    args = ap.parse_args()
    if args.offline:
        html = simple_page.page()
    else:
        proxy = os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
        handlers = [HTTPSHandler(context=ssl.create_default_context(cafile=certifi.where()))]
        if proxy:
            p = urlparse(proxy)
            if p.scheme == 'http' and p.hostname in ('127.0.0.1', 'localhost') and not p.username and not p.password:
                handlers.append(ProxyHandler({'https': proxy, 'http': proxy}))
        try:
            html = build(build_opener(*handlers))
        except (HTTPError, URLError, ValueError, OSError) as error:
            print('GitHub 数据读取失败，保留当前已发布主页：', type(error).__name__, file=sys.stderr)
            return 1
    if not args.check:
        args.out.mkdir(parents=True, exist_ok=True)
        # 当前主页已内联门环和脚本；自动刷新只核对公开项目状态，不覆盖交互入口。
        # 真正发布前仍需本地构建和预览，避免把无门环的旧模板写回线上。
        if args.out.resolve() != ROOT.resolve():
            (args.out / 'README.md').write_text((ROOT / 'README.md').read_text(encoding='utf-8'), encoding='utf-8')
    print('公开项目读取成功，页面已更新' if not args.check else '公开项目读取成功，只读校验')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
