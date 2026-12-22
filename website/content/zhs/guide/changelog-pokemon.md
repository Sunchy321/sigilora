---
title: 宝可梦卡牌版本记录
description: Sigilora Pokemon（宝可梦卡牌）字体的版本历史与兼容性说明。
---

# 宝可梦卡牌

**Sigilora Pokemon** 字体的版本历史与兼容性说明。

Sigilora Pokemon 以全量 `Sigilora Pokemon`（default / orb / flat 三种样式）与精简版 `Sigilora Pokemon Lite`（仅默认样式）两个字体族发布。当前版本包含 11 个宝可梦卡牌基本能量符号，使用 COLRv1。每个能量通过标准 `liga` 特性，从能量单字母的方括号或花括号两种拼写之一转换——例如草属性为 `[G]` 与 `{G}`。字母沿用社区 EssentiarumTCG 约定：C 无色、D 恶、F 斗、G 草、L 雷、M 钢、N 龙、P 超、R 火、W 水、Y 妖。

1.2.0 本地构建还包含 14 个卡片标志。两个字体族都支持用标准连字 `liga` 渲染 `{V-UNION}`。如果希望复制卡名时保留原文，可只对标志片段开启默认关闭的可选连字 `dlig`，直接输入 `V-UNION`。能量仍需使用方括号或花括号。

全量版的 `orb`（`ss01`）显示光泽能量球和完整彩色标志，`flat`（`ss02`）显示扁平彩色图形。全量版的 COLRv0 兼容字体用扁平图形替代 `orb`，Lite 版直接以 COLRv0 构建。

字体版本遵循 SemVer：**Major** 表示删除 ligature、改变既有文本映射或移除字形；**Minor** 表示新增符号或兼容别名；**Patch** 为视觉修正。

## Sigilora Pokemon 1.2.0

- 新增金星（`{☆}`、`{STAR}`）和棱柱之星（`{◇}`、`{PRISMSTAR}`）。
- 对原文 `☆` 或 `◇` 开启 `dlig`，复制卡名时可保留原字符。关闭时显示普通空心符号。裸词 `STAR` 和 `PRISMSTAR` 不会触发这两个标志。
- 两个标志默认跟随文字颜色。全量版的 `ss01` 显示金色拖尾和棱柱渐变，`ss02` 使用扁平配色。金星的两种彩色样式均比正文样式大。
- 本版本仅供本地评估，尚未核实再分发许可。

## Sigilora Pokemon 1.1.0

- 新增 8 个正文标志 `EX`、`ex`、`GX`、`TAG TEAM`、`V`、`VMAX`、`VSTAR`、`V-UNION`。默认跟随文字颜色。卡名标志 `BREAK`、`LEGEND`、`LV.X` 和独立标志 `ACE SPEC` 默认使用扁平彩色。
- 12 个标志都支持花括号输入，如 `{V-UNION}`。开启可选连字 `dlig` 后，也能直接使用原文 `V-UNION`。两种输入都支持 `ss01` 和 `ss02`。
- 保留 22 种能量输入和原有样式。裸字母 `W` 不会变成水能量。
- 仅供本地评估，尚未发布。部分轮廓改编自 EssentiarumTCG，再分发许可尚未核实。

查看[网页用法](/docs/guide/install)或[试排卡名](/game/pokemon)。

## Sigilora Pokemon 1.0.0

- 以 [XY 官方规则书第 4 页](https://assets.pokemon.com/assets/cms2/pdf/trading-card-game/rulebook/xy1-rulebook-en.pdf#page=4)为参照，将全部 11 枚 `orb`（`ss01`）图标重建为 COLRv1 图稿，复现弧形高光和各属性特有的明暗层次。
- `default` 改用 `flat` 的内符号轮廓和位置，Lite 版同步更新。裸符号仍随文字颜色显示。
- COLRv0 兼容版的 `orb` 继续使用 `flat` 图稿。现有连字和样式集编号沿用。

## Sigilora Pokemon 0.4.0

- 将全部 11 枚 `flat`（`ss02`）图标替换为[《朱／紫》官方规则书第 4 页](https://assets.pokemon.com/assets/cms2/pdf/trading-card-game/rulebook/par_rulebook_en.pdf#page=4)能量类型标题旁的矢量图稿，保留规则书的轮廓、比例和配色。
- COLRv0 兼容版的 `flat` 和 `orb`（`ss01`）都使用更新后的图稿。现有连字与样式集编号继续适用。

## Sigilora Pokemon 0.3.0

- 全量字体新增 COLRv0 回退 flavor：字形、ligature 与版本完全一致。不支持 COLRv1 的引擎——Safari/WebKit、原生 CoreText、Windows 10 DirectWrite、Android 13 及以下——在 Web 端通过游戏 CSS 自动获得（或安装随附的 `… V0` 桌面字体），符号正常渲染而非空白。
- 在该 v0 回退中，`orb`（`ss01`）样式改用 `flat` 样式的图形，因此无 COLRv1 的环境下光泽能量球渲染为平面圆徽。默认的文字色裸符号与 flat 盘面保持不变。
- Lite（仅默认样式）现直接以 COLRv0 构建——裸 `currentColor` 符号不需要 COLRv1——因此没有 v1/回退之分，任何引擎都能渲染。

## Sigilora Pokemon 0.2.0

- 为每个能量新增两种样式：`orb`（`ss01`，带光泽的能量球）与 `flat`（`ss02`，平面圆徽）。
- `default` 样式改为随文字颜色（`currentColor`）的裸符号，便于行内嵌入。

## Sigilora Pokemon 0.1.0

- 新增宝可梦卡牌基本能量符号集：`[G]`/`{G}` 草、`[R]`/`{R}` 火、`[W]`/`{W}` 水、`[L]`/`{L}` 雷、`[P]`/`{P}` 超、`[F]`/`{F}` 斗、`[D]`/`{D}` 恶、`[M]`/`{M}` 钢、`[Y]`/`{Y}` 妖、`[N]`/`{N}` 龙、`[C]`/`{C}` 无色。
- 每个能量同时注册方括号（`[G]`）与花括号（`{G}`）拼写，使两种既有游戏文本写法都能匹配。
- COLRv1，单一默认样式；暂不提供样式集变体。
