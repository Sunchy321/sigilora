---
title: Pokémon TCG changelog
description: Version history and compatibility notes for the Sigilora Pokemon font.
---

# Pokémon TCG

Version history and compatibility notes for the **Sigilora Pokemon** font.

Sigilora Pokemon ships as the full `Sigilora Pokemon` family (default, orb, and flat styles) and the lite `Sigilora Pokemon Lite` family (the default style only). The current build covers the 11 Pokémon TCG basic energy symbols using COLRv1. Each energy converts through the standard `liga` feature from both a bracket and a brace spelling of the energy's single letter — `[G]` and `{G}` for Grass, for example. The letters follow the community EssentiarumTCG convention: C colorless, D darkness, F fighting, G grass, L lightning, M metal, N dragon, P psychic, R fire, W water, Y fairy.

The local 1.2.0 build includes 14 card marks alongside the energy symbols. Both families render `{V-UNION}` through standard ligatures (`liga`). To preserve the original card name when copying, type `V-UNION` and enable discretionary ligatures (`dlig`) only on that part of the name. This feature is off by default. Energy codes still require brackets or braces.

In the full family, `orb` (`ss01`) displays glossy energy balls and full-color marks, while `flat` (`ss02`) displays flat artwork. The COLRv0 fallback uses flat artwork for `orb` as well. Lite is built directly as COLRv0.

Font versions follow SemVer: a **Major** bump removes ligatures, changes existing text mappings, or removes glyphs; a **Minor** bump adds symbols or compatible aliases; a **Patch** is a visual fix.

## Sigilora Pokemon 1.2.0

- Gold Star accepts `{☆}` and `{STAR}`. Prism Star accepts `{◇}` and `{PRISMSTAR}`.
- Enable `dlig` on the original `☆` or `◇` to preserve the card name when copying. With `dlig` off, both symbols keep their ordinary outlines. Bare `STAR` and `PRISMSTAR` do not trigger these marks.
- Both marks follow the text color by default. In the full family, `ss01` shows the gold trail and the prism gradient. `ss02` uses solid colors. Gold Star is larger in both color styles than in running text.
- This build is for local evaluation only. Redistribution permission remains unverified.

## Sigilora Pokemon 1.1.0

- Eight inline marks follow the text color by default. They are `EX`, `ex`, `GX`, `TAG TEAM`, `V`, `VMAX`, `VSTAR` and `V-UNION`. The title marks `BREAK`, `LEGEND`, `LV.X` and the standalone `ACE SPEC` mark default to flat color.
- All 12 marks accept braces, as in `{V-UNION}`. Enable discretionary ligatures (`dlig`) to render the original text `V-UNION`. Both inputs support `ss01` and `ss02`.
- All 22 energy inputs and their styles still work. A bare `W` never becomes Water Energy.
- This unpublished build is for local evaluation only. Permission to redistribute the outlines adapted from EssentiarumTCG remains unverified.

See [web usage](/docs/guide/install) or [try a card name](/game/pokemon).

## Sigilora Pokemon 1.0.0

- Reconstruct all 11 `orb` (`ss01`) icons as COLRv1 artwork based on [page 4 of the official XY rulebook](https://assets.pokemon.com/assets/cms2/pdf/trading-card-game/rulebook/xy1-rulebook-en.pdf#page=4), including curved highlights and type-specific shading.
- Use the `flat` style's symbol paths and placement for `default`, including in the Lite family. The bare symbols follow the text color.
- The COLRv0 fallback continues to render `orb` using the `flat` artwork. Ligatures and stylistic set assignments carry over.

## Sigilora Pokemon 0.4.0

- Replace all 11 `flat` (`ss02`) icons with the vector artwork beside the Energy Types headings on [page 4 of the official Scarlet & Violet rulebook](https://assets.pokemon.com/assets/cms2/pdf/trading-card-game/rulebook/par_rulebook_en.pdf#page=4), preserving the rulebook's outlines, proportions, and colors.
- The COLRv0 fallback uses the updated artwork for both `flat` and `orb` (`ss01`). The existing ligatures and stylistic set assignments still apply.

## Sigilora Pokemon 0.3.0

- Add a COLRv0 fallback flavor of the full font, identical in glyphs, ligatures, and version. Engines without COLRv1 — Safari/WebKit, native CoreText, Windows 10 DirectWrite, Android 13 and below — receive it automatically through the game CSS on the web (or by installing the bundled `… V0` desktop font), so symbols render instead of blank space.
- In that v0 fallback the `orb` (`ss01`) style is drawn from the `flat` style's art, so the glossy energy ball renders as the flat disc where COLRv1 is unavailable. The default text-color bare symbol and the flat badges are unchanged.
- The Lite family (default style only) is built as COLRv0 directly — its bare `currentColor` symbols need no COLRv1 — so it has no v1/fallback split and renders everywhere.

## Sigilora Pokemon 0.2.0

- Add two styles per energy: `orb` (`ss01`, the glossy energy ball) and `flat` (`ss02`, a flat round badge).
- Change the `default` style to a bare energy symbol in the text color (`currentColor`) for inline use.

## Sigilora Pokemon 0.1.0

- Add the Pokémon TCG basic energy set: `[G]`/`{G}` Grass, `[R]`/`{R}` Fire, `[W]`/`{W}` Water, `[L]`/`{L}` Lightning, `[P]`/`{P}` Psychic, `[F]`/`{F}` Fighting, `[D]`/`{D}` Darkness, `[M]`/`{M}` Metal, `[Y]`/`{Y}` Fairy, `[N]`/`{N}` Dragon, `[C]`/`{C}` Colorless.
- Each energy is registered under both a bracket (`[G]`) and a brace (`{G}`) spelling so established game text is matched either way.
- COLRv1 with a single default style; no stylistic-set variants yet.
