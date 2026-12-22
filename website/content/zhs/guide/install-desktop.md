---
title: 桌面安装
description: 在桌面系统安装 Sigilora 字体。
---

# 桌面安装

桌面字体以 TTF 形式随每个 GitHub Release 发布。

1. 下载 Release 归档 `Sigilora-Fonts-<version>.zip`。
2. 解压并安装 `.ttf` 文件（macOS 或 Windows 上双击即可）。
3. 在应用中选用该字体，例如 **Sigilora Magic**、**Sigilora Lorcana** 或 **Sigilora Fab**。

对于 COLRv1 字体族——宝可梦卡牌与符文战场的全量字体，以及符文战场 Lite——归档中还包含一份 `… V0` TTF：同一字体以 COLRv0 编码。常规使用安装标准字体族即可；仅当应用在不支持 COLRv1 的上下文（如内嵌 WebKit webview）中渲染文本时，才需要安装 `… V0` 字体族。宝可梦卡牌 Lite 本身已是 COLRv0 字体，因此没有 `V0` 变体。

在支持 OpenType 的应用中试用宝可梦 1.2.0 时，只选中卡名中的 `V-UNION`、`☆` 或 `◇`，应用 `Sigilora Pokemon` 并开启「自由连字」（`dlig`）。若应用没有这个选项，可使用标准连字 `{V-UNION}`、`{STAR}` 或 `{PRISMSTAR}`。

见 [安装](/docs/guide/install) 了解 Web 用法。
