---
title: Installation
description: How to use Sigilora fonts in your web project.
---

# Installation

Sigilora fonts are distributed as the npm package `@sigilora/fonts`. Each game ships its own CSS, WOFF2, and font family.

## Quick start

Install the package:

```bash
npm install @sigilora/fonts
```

Import the CSS for your game and apply its font family. For Magic:

```js
import '@sigilora/fonts/magic.css'
```

```css
.sigilora-magic {
  font-family: 'Sigilora Magic', serif;
}
```

For Lorcana:

```js
import '@sigilora/fonts/lorcana.css'
```

```css
.sigilora-lorcana {
  font-family: 'Sigilora Lorcana', serif;
}
```

For Riftbound:

```js
import '@sigilora/fonts/riftbound.css'
```

```css
.sigilora-riftbound {
  font-family: 'Sigilora Riftbound', serif;
}
```

For Pokémon TCG:

```js
import '@sigilora/fonts/pokemon.css'
```

```css
.sigilora-pokemon {
  font-family: 'Sigilora Pokemon', serif;
}
```

For Flesh and Blood:

```js
import '@sigilora/fonts/fab.css'
```

```css
.sigilora-fab {
  font-family: 'Sigilora Fab', serif;
}
```

Matching game text is converted to color symbols automatically through the standard `liga` feature — for example `{W}{U}{B}{R}{G}` in Magic, `{S}{W}{L}{I}` in Lorcana, `[R][M]` in Riftbound, `[G]`/`{G}` in Pokémon TCG, or `{r}{r}{p}` in Flesh and Blood.

## Pokémon card names and energy

In the [Pokémon playground](/game/pokemon), enable “Plain-text marks (dlig)” and type `Pikachu V-UNION`. Select and copy the rendered name to get the original `Pikachu V-UNION`. Version 1.2.0 is an unpublished build for local evaluation.

On your page, enable `dlig` only on the mark itself. Keep any spaces or hyphens outside the mark in the surrounding text.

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

- Use `{☆}` or `{STAR}` for Gold Star and `{◇}` or `{PRISMSTAR}` for Prism Star. For plain text, enable `dlig` only on the card mark. Leave an option bullet such as `◇ Draw cards…` in the surrounding text font.
- `dlig` is off by default. Match the case and punctuation in the [mark list](/docs/guide/changelog-pokemon). Use one ordinary space in `TAG TEAM` and `ACE SPEC`, and an ASCII period in `LV.X`.
- The font has no word-boundary logic. Keep ordinary words in your text font to avoid partial replacements or blank characters. The playground matches spelling. Your application decides which terms in a sentence represent marks.
- Standard ligatures (`liga`) accept `{V-UNION}` and retain the braces when copied. Wrap a braced token in an `inline-block` next to CJK text. Use `{W}` for energy. The older `[W]` spelling still works.

## Supported games

- **Magic: The Gathering** — import `@sigilora/fonts/magic.css`, font family `Sigilora Magic`. Symbols such as `{W}`, `{U}`, `{B}`, `{R}`, `{G}`, `{T}`, `[+1]`…
- **Lorcana** — import `@sigilora/fonts/lorcana.css`, font family `Sigilora Lorcana`. Symbols such as `{S}`, `{W}`, `{L}`, `{M}`, `{I}`, `{C}`, `{E}`…
- **Riftbound** — import `@sigilora/fonts/riftbound.css`, font family `Sigilora Riftbound`. Symbols such as `[E]`, `[M]`, `[R]`, `[A]`, `[2]`…
- **Pokémon TCG** — import `@sigilora/fonts/pokemon.css`, font family `Sigilora Pokemon`. Energy symbols such as `[G]`, `[R]`, `[W]`, `[L]`, `[P]`, `[C]`…
- **Flesh and Blood** — import `@sigilora/fonts/fab.css`, font family `Sigilora Fab`. Symbols such as `{d}`, `{i}`, `{h}`, `{p}`, `{r}`, `{c}`, `{t}`, `{u}`.

## Font families

Each game provides two families:

- **Sigilora <Game>** — the full font. Magic additionally ships shadow and flat styles, switched via `font-feature-settings: 'ss01'` (shadow) or `'ss02'` (flat). Riftbound ships an inverted (反色) style via `'ss01'`. Pokémon TCG uses `ss01` for glossy energy balls and full-color marks, and `ss02` for flat artwork.
- **Sigilora <Game> Lite** — the default style only; smaller.

The full Pokémon TCG and Riftbound fonts — and Riftbound Lite — are COLRv1. Their CSS also serves a COLRv0 fallback flavor to engines without COLRv1 — such as Safari — where the effects that need COLRv1 (the glossy orb, the Riftbound `[A]` rainbow) degrade to flat or text-color art automatically. Pokémon TCG Lite is built as COLRv0 directly, so it renders everywhere without a fallback. No action is needed.

> See also: [npm package](/docs/guide/install-npm) · [desktop](/docs/guide/install-desktop) · [known limitations](/docs/guide/known-limitations)
