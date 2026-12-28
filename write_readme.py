from pathlib import Path

ROOT = Path(__file__).resolve().parent
README = '''---
title: 'YM555'
description: 'YM555 的 GitHub 主页。'
lang: 'zh-CN'
---

<!-- 头像已由 GitHub 显示在侧栏，README 不再重复。 -->

## YM555

[打开互动主页（门环、界面截图、仓库）](https://github.com/YM555/YM555/blob/main/index.html)

写点代码。

**knock**　本地优先的桌面 API 调试客户端，用 Rust、Tauri 和 React 构建，MIT 许可。

[下载 Windows 版](https://github.com/YM555/knock/releases/latest) · [源码](https://github.com/YM555/knock)

**Rain-cloud**　Java 仓库。

[dateparser](https://github.com/YM555/dateparser) · [notes](https://github.com/YM555/notes) · [全部仓库](https://github.com/YM555?tab=repositories)

<!--
改文案：编辑本文件。改首页：编辑 simple_page.py、profile_layout.html 后本地构建。
更新动作只检查公开的 knock 仓库和正式版本，不改写主页。
-->
'''
(ROOT / 'README.md').write_text(README, encoding='utf-8')
print('已生成 README.md')
