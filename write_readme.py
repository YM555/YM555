from pathlib import Path

ROOT = Path(__file__).resolve().parent
README = '''---
title: 'YM555'
description: 'YM555 的 GitHub 主页。'
lang: 'zh-CN'
---

<img src="https://github.com/YM555.png?size=184" width="92" height="92" align="right" alt="YM555 的头像">

## YM555

写点东西。

**knock**　本地优先的桌面 API 调试客户端，用 Rust、Tauri 和 React 构建，MIT 许可。

[下载 Windows 版](https://github.com/YM555/knock/releases/latest) · [源码](https://github.com/YM555/knock)

**Rain-cloud**　Java 仓库。

[dateparser](https://github.com/YM555/dateparser) · [notes](https://github.com/YM555/notes) · [全部仓库](https://github.com/YM555?tab=repositories)

<!--
改文案：编辑本文件。改首页：编辑 simple_page.py。
更新动作只检查公开的 knock 仓库和正式版本，同步这个 README 里的仓库链接。
-->
'''
(ROOT / 'README.md').write_text(README, encoding='utf-8')
print('已生成 README.md')
