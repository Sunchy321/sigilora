# 许可记录 —— Pokémon TCG

本文件记录 `fonts/pokemon/` 的素材来源与许可依据。

## 1. 基础能量符号 SVG

- 位置：`fonts/pokemon/raw/{default,orb,flat}/`（每种样式 11 枚图标）。
- 来源与依据：
  - 球形 SVG 参照 [XY 官方规则书第 4 页](https://assets.pokemon.com/assets/cms2/pdf/trading-card-game/rulebook/xy1-rulebook-en.pdf#page=4)的位图重建配色、明暗和高光。提取的 PNG 存于 `design/assets/xy_rulebook_png/`，内符号使用下述《朱／紫》矢量路径调整比例和位置。
  - 扁平版 SVG 取自[《朱／紫》官方规则书第 4 页](https://assets.pokemon.com/assets/cms2/pdf/trading-card-game/rulebook/par_rulebook_en.pdf#page=4)各能量类型标题旁的矢量图标。SVG 保留原始路径，填色使用 sRGB。默认样式采用相同的符号路径和位置，填色跟随文字颜色（`currentColor`）。
- 许可：宝可梦能量美术归 Nintendo / Creatures / GAME FREAK / The Pokémon
  Company（及相关 IP 权利人）所有。
  尚未核实这些来源是否允许将图形转换为字形、随字体二进制分发、
  安装/嵌入/再分发或重新许可。在该逐素材审计完成之前，本字体**不**声明为
  OFL，且不假设这些素材具有任何再分发权利。

## 2. 卡片标志（1.1.0）

- 文件位于 `raw/{default,orb,flat}/mark-*.svg`。EX、ex、GX、TAG TEAM、V、
  VMAX、VSTAR、V-UNION、BREAK、LEGEND、LV.X 的轮廓改编自 Philippe Van Lieu
  （Nick15，© 2026）的 [EssentiarumTCG v1.00](https://pokemonaaah.net/art/fonts/)，
  使用作者压缩包内的 EssentiarumTCG v1-COLR.otf 和 v1-SVG.otf。
  调整了比例、间距、轮廓组合、描边和填色。正文 V-UNION 组合了正文 V 与重新缩放、
  倾斜的后缀。ACE SPEC 单独参照 Prime Catcher（TEF 157/162）侧边标志横向绘制。
- 本机卡图参考包括英文皮卡丘 V-UNION（SWSH139–142）、谜拟丘、烈空坐 EX、
  皮卡丘 ex、Greninja BREAK、Lugia LEGEND、Lucario LV.X 和 Spiritomb。
  另参考 Pokémon TCG API 的 [Lapras GX](https://images.pokemontcg.io/sm1/35_hires.png)、
  [Pikachu & Zekrom GX](https://images.pokemontcg.io/sm9/33_hires.png)、
  [Pikachu VMAX](https://images.pokemontcg.io/swsh4/44_hires.png) 和
  [Arceus VSTAR](https://images.pokemontcg.io/swsh9/123_hires.png)。
- **仅供本地评估。**[作者声明第 6 节](https://pokemonaaah.net/about/legal/)限定个人非商业用途，
  再分发或用于商业项目须取得许可。下载页提及非商业 Creative Commons 许可，
  未明确授予本衍生字体所需权利。字形轮廓和宝可梦原始美术的改编、嵌入与分发权
  尚未核实。本字体不声明为 OFL，权利核实前请勿发布 SVG 或字体文件。

## 3. 金星与棱柱之星（1.2.0）

- 六份 `raw/{default,orb,flat}/mark-{gold,prism}-star.svg` 改编自
  EssentiarumTCG v1-SVG.otf 中 Star 与 Prism Star 的轮廓和配色
  （字形编号 107、94，署名和条款见第 2 节）。调整了缩放和对齐，
  正文采用前景色，扁平棱柱使用分段色带。
- 核对了 Espeon（POP5 16/17）、Charizard（EX Dragon Frontiers 100/101）、
  Jirachi（Celestial Storm 97/168）和达克莱伊（日版 SM5S 031/066）。
  Giovanni’s Scheme（BREAKthrough 162/162）使用普通选项菱形。
- **仅供本地评估。** 沿用第 2 节限制，不声明 OFL，未确认发布、嵌入或再分发许可。
