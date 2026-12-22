"""Exercise the actual distribution formats, including contextual non-matches."""
from contextlib import chdir
from io import BytesIO
import os
import sys
from pathlib import Path

import pytest
import uharfbuzz as hb
from fontTools.ttLib import TTFont

from sigilora_build.build import build
from sigilora_build.model import load_game
from sigilora_build.normalize import normalize_svg

GAME = Path(__file__).parents[1] / "fonts" / "pokemon"
MARKS = ("EX", "ex", "GX", "TAG TEAM", "V", "VMAX", "VSTAR", "V-UNION",
         "BREAK", "LEGEND", "LV.X", "ACE SPEC")
ENERGY = "GRWLPFDMYNC"


@pytest.fixture(scope="module")
def binaries(tmp_path_factory):
    root = tmp_path_factory.mktemp("pokemon")
    game = load_game(GAME)
    game.path = root
    for sym in game.symbols:
        for style, file in sym.svg.items():
            target = game.svg_dir / style / file
            target.parent.mkdir(parents=True, exist_ok=True)
            normalize_svg(GAME / "raw" / style / file, target)
    # nanoemoji writes intermediate Ninja files relative to the working directory.
    with chdir(root), pytest.MonkeyPatch.context() as env:
        env.setenv("PATH", str(Path(sys.executable).parent), prepend=os.pathsep)
        return build(game, root / "out")


@pytest.mark.parametrize("version", [1, 0])
@pytest.mark.parametrize("fmt", ["ttf", "woff2"])
def test_pokemon_styles(binaries, version, fmt):
    font = TTFont(binaries[1 - version][fmt])
    assert font["COLR"].version == version
    assert font["CPAL"].palettes
    stream = BytesIO()
    font.flavor = None
    font.save(stream)
    face = hb.Font(hb.Face(stream.getvalue()))

    def shape(text, features):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(face, buf, features)
        return [g.codepoint for g in buf.glyph_infos]

    cmap = font.getBestCmap()
    for style in range(3):
        features = {"liga": True, "ss01": style == 1, "ss02": style == 2}
        expected = {}
        for i, code in enumerate((*ENERGY, *MARKS)):
            glyph = cmap[0xE000 + 3 * i + style]
            assert font["hmtx"][glyph][0] > 0
            expected[code] = font.getGlyphID(glyph)
            assert shape("{" + code + "}", features) == [expected[code]]
            both = {**features, "dlig": True}
            assert shape("{" + code + "}", both) == [expected[code]]
            if code in MARKS:
                assert shape(code, both) == [expected[code]]
                assert shape(code, {**both, "liga": False}) == [expected[code]]
                assert shape(code, {**features, "dlig": False}) != [expected[code]]
            else:
                assert shape(code, both) == [font.getGlyphID(cmap[ord(code)])]
                assert shape("[" + code + "]", both) == [expected[code]]
                assert shape("[" + code + "]", features) == [expected[code]]
        assert shape("".join(MARKS), both) == [expected[s] for s in MARKS]
        for sequence in (("W", "W", "V-UNION", "L", "C"), MARKS):
            assert shape("".join("{" + s + "}" for s in sequence), features) == [
                expected[s] for s in sequence
            ]
        for text in (*MARKS, *("[" + s + "]" for s in MARKS),
                     "Pokémon BREAK", "Pokémon LEGEND", "Pokémon LV.X", "ACE SPEC cards",
                     "Victini", "Calyrex", "Pokédex", "V-create", "{Water}", "{Lightning}",
                     "{Ex}", "{VSTAR", "{TAG  TEAM}", "{LVX}", "{V–UNION}"):
            assert shape(text, features) == shape(text, {"liga": False})
