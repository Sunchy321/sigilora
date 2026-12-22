---
title: 安装
description: 如何在 Web 项目中使用 Sigilora 字体。
---

# 安装

Sigilora 字体通过 npm 包 `@sigilora/fonts` 分发。每个游戏都有独立的 CSS、WOFF2 与字体族。

## 快速开始

安装包：

```bash
npm install @sigilora/fonts
```

导入对应游戏的 CSS 并应用其字体族。以 Magic 为例：

```js
import '@sigilora/fonts/magic.css'
```

```css
.sigilora-magic {
  font-family: 'Sigilora Magic', serif;
}
```

以 Lorcana 为例：

```js
import '@sigilora/fonts/lorcana.css'
```

```css
.sigilora-lorcana {
  font-family: 'Sigilora Lorcana', serif;
}
```

以符文战场（Riftbound）为例：

```js
import '@sigilora/fonts/riftbound.css'
```

```css
.sigilora-riftbound {
  font-family: 'Sigilora Riftbound', serif;
}
```

以宝可梦卡牌（Pokémon TCG）为例：

```js
import '@sigilora/fonts/pokemon.css'
```

```css
.sigilora-pokemon {
  font-family: 'Sigilora Pokemon', serif;
}
```

以 Flesh and Blood 为例：

```js
import '@sigilora/fonts/fab.css'
```

```css
.sigilora-fab {
  font-family: 'Sigilora Fab', serif;
}
```

匹配的游戏文本会通过标准 `liga` 特性自动转换为彩色符号——例如 Magic 中的 `{W}{U}{B}{R}{G}`、Lorcana 中的 `{S}{W}{L}{I}`、符文战场中的 `[R][M]`、宝可梦卡牌中的 `[G]`/`{G}`，或 Flesh and Blood 中的 `{r}{r}{p}`。

## 宝可梦卡名与能量

在[宝可梦试排区](/game/pokemon)打开「原文标志 (dlig)」，输入 `Pikachu V-UNION`。拖选渲染后的卡名并复制，得到的仍是 `Pikachu V-UNION`。1.2.0 目前仅供本地评估，尚未发布。

网页接入时，只把标志本身放进开启 `dlig` 的行内元素。卡名里的外部空格与连字符留在普通文本中。

```html
Pikachu <span class="mark title">V-UNION</span>
Charizard <span class="mark title">☆</span> δ
ダークライ<span class="mark title">◇</span>
Mewtwo-<span class="mark title">EX</span>
皮卡丘<span class="mark">ex</span>
<span class="mark flat">ACE SPEC</span>
<span class="energy">{W}{W}</span>
```

```css
.mark, .energy {
  font: normal 1em 'Sigilora Pokemon', sans-serif;
  white-space: nowrap;
  letter-spacing: normal;
  text-transform: none;
}
.mark { font-feature-settings: 'dlig' 1; }
.mark.title { font-feature-settings: 'dlig' 1, 'ss01' 1; }
.mark.flat { font-feature-settings: 'dlig' 1, 'ss02' 1; }
.energy { display: inline-block; }
```

- 金星可写作 `{☆}` 或 `{STAR}`，棱柱之星可写作 `{◇}` 或 `{PRISMSTAR}`。使用原文时，只对卡片标志开启 `dlig`。`◇ Draw cards…` 中表示选项的菱形应沿用正文字体。
- `dlig` 默认关闭。按[标志清单](/docs/guide/changelog-pokemon)精确匹配大小写和标点。`TAG TEAM` 和 `ACE SPEC` 中间使用一个普通空格，`LV.X` 使用英文句点。
- 字体不会判断词界。普通词和未标记的正文应保留原字体，否则可能触发局部替换或出现空白。试排区的开关只演示拼写匹配，实际卡文由调用方判断语义。
- 标准连字 `liga` 支持 `{V-UNION}` 等标记，复制时保留括号。紧邻汉字时可用 `inline-block` 包裹完整标记。能量用 `{W}`，旧写法 `[W]` 仍可用。

## 支持的游戏

- **万智牌（Magic: The Gathering）** —— 导入 `@sigilora/fonts/magic.css`，字体族 `Sigilora Magic`。符号如 `{W}`、`{U}`、`{B}`、`{R}`、`{G}`、`{T}`、`[+1]`……
- **洛卡纳（Lorcana）** —— 导入 `@sigilora/fonts/lorcana.css`，字体族 `Sigilora Lorcana`。符号如 `{S}`、`{W}`、`{L}`、`{M}`、`{I}`、`{C}`、`{E}`……
- **符文战场（Riftbound）** —— 导入 `@sigilora/fonts/riftbound.css`，字体族 `Sigilora Riftbound`。符号如 `[E]`、`[M]`、`[R]`、`[A]`、`[2]`……
- **宝可梦卡牌（Pokémon TCG）** —— 导入 `@sigilora/fonts/pokemon.css`，字体族 `Sigilora Pokemon`。能量符号如 `[G]`、`[R]`、`[W]`、`[L]`、`[P]`、`[C]`……
- **赤魂战纪（Flesh and Blood）** —— 导入 `@sigilora/fonts/fab.css`，字体族 `Sigilora Fab`。符号包括 `{d}`、`{i}`、`{h}`、`{p}`、`{r}`、`{c}`、`{t}`、`{u}`。

## 字体族

每个游戏提供两个字体族：

- **Sigilora <Game>** —— 全量字体。Magic 另有阴影与扁平样式，用 `font-feature-settings: 'ss01'`（阴影）或 `'ss02'`（扁平）切换；符文战场另有反色样式，用 `'ss01'` 切换。宝可梦卡牌的 `ss01` 显示光泽能量球和完整彩色标志，`ss02` 显示扁平版。
- **Sigilora <Game> Lite** —— 仅默认样式，体积更小。

宝可梦卡牌与符文战场的全量字体，以及符文战场 Lite，使用 COLRv1。它们的 CSS 也会向不支持 COLRv1 的引擎（如 Safari）提供 COLRv0 回退 flavor，需要 COLRv1 的效果（光泽能量球、符文战场 `[A]` 彩虹）在这些引擎上自动降级为平涂或文字色。宝可梦卡牌 Lite 直接以 COLRv0 构建，无需回退即可在任何引擎渲染。无需任何操作。

> 另见：[npm 包](/docs/guide/install-npm) · [桌面安装](/docs/guide/install-desktop) · [已知限制](/docs/guide/known-limitations)
