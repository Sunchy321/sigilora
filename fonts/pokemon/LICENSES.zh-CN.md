# 许可记录 —— Pokémon TCG

本文件记录 `fonts/pokemon/` 的素材来源与许可依据。

## 1. 基础能量符号 SVG

- 位置：`fonts/pokemon/raw/{default,orb,flat}/`（每种样式 11 枚图标）。
- 来源与依据：
  - 符号（字母）轮廓从社区字体 **EssentiarumTCG v1-COLR.otf**（存放于
    `design/assets/font_src/`，作者 Nick15）矢量提取。该字体**仅**作为提取
    来源使用，**不**随字体二进制分发。
  - 配色与光泽取自官方宝可梦能量 PNG 参考图（`design/assets/energy_png/`）
    并经作者重绘；SVG 构建逻辑见 `design/scripts/build_svgs.py`。
  - 扁平版 SVG 取自[《朱／紫》官方规则书第 4 页](https://assets.pokemon.com/assets/cms2/pdf/trading-card-game/rulebook/par_rulebook_en.pdf#page=4)各能量类型标题旁的矢量图标。SVG 保留原始路径，填色使用 sRGB。
- 许可：宝可梦能量美术归 Nintendo / Creatures / GAME FREAK / The Pokémon
  Company（及相关 IP 权利人）所有。EssentiarumTCG 社区字体为非官方粉丝作品。
  尚未核实这些来源是否允许将图形转换为字形、随字体二进制分发、
  安装/嵌入/再分发或重新许可。在该逐素材审计完成之前，本字体**不**声明为
  OFL，且不假设这些素材具有任何再分发权利。
