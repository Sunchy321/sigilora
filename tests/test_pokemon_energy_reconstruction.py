from pathlib import Path
import re
from shutil import copy2
import struct
import subprocess
import sys
from xml.etree import ElementTree as ET


GAME = Path(__file__).parents[1] / "fonts" / "pokemon"
NS = "{http://www.w3.org/2000/svg}"


def test_xy_references_cover_the_orb_symbols():
    pngs = sorted((GAME / "design" / "assets" / "xy_rulebook_png").glob("*.png"))
    orbs = {p.stem for p in (GAME / "raw" / "orb").glob("*.svg") if not p.name.startswith("mark-")}
    assert len(pngs) == 11
    assert {p.stem.lower() for p in pngs} == orbs
    for png in pngs:
        header = png.read_bytes()[:26]
        assert header[:16] == b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"
        assert struct.unpack(">IIBB", header[16:26]) == (42, 42, 8, 6)


def test_orb_sources_use_self_contained_colrv1_artwork():
    for path in sorted((GAME / "raw" / "orb").glob("*.svg")):
        svg = ET.parse(path).getroot()
        ids = [element.get("id") for element in svg.iter() if "id" in element.attrib]
        refs = re.findall(r"url\(#([^)]+)\)", path.read_text())
        assert len(ids) == len(set(ids))
        assert set(refs) <= set(ids)
        if path.name == "mark-gold-star.svg":
            assert svg.find(f".//{NS}path").get("fill") == "#EAC835"
        else:
            assert refs
        if not path.name.startswith("mark-"):
            assert svg.find(f".//{NS}radialGradient[@id='specular']") is not None
        assert all(svg.find(f".//{NS}{name}") is None for name in ("filter", "mask", "image"))


def test_default_generator_preserves_the_other_style_sources(tmp_path):
    scripts = tmp_path / "design" / "scripts"
    scripts.mkdir(parents=True)
    script = scripts / "build_svgs.py"
    copy2(GAME / "design" / "scripts" / script.name, script)
    flat = tmp_path / "raw" / "flat"
    flat.mkdir(parents=True)
    for svg in (GAME / "raw" / "flat").glob("*.svg"):
        copy2(svg, flat)
    orb = tmp_path / "raw" / "orb"
    orb.mkdir()
    copy2(GAME / "raw" / "orb" / "grass.svg", orb)
    subprocess.run([sys.executable, str(script)], check=True, capture_output=True)
    defaults = list((tmp_path / "raw" / "default").glob("*.svg"))
    assert len(defaults) == 11
    for path in defaults:
        assert path.read_bytes() == (GAME / "raw" / "default" / path.name).read_bytes()
        badge = ET.parse(flat / path.name).getroot()
        symbol = ET.parse(path).getroot()
        assert symbol.get("viewBox") == badge.get("viewBox")
        badge_art, symbol_art = (svg.find(f"{NS}g") for svg in (badge, symbol))
        assert symbol_art.attrib == badge_art.attrib
        assert len(symbol_art) == len(badge_art) - 1
        for old_path, new_path in zip(list(badge_art)[1:], symbol_art, strict=True):
            assert new_path.attrib == {**old_path.attrib, "fill": "currentColor"}
    assert list(orb.iterdir()) == [orb / "grass.svg"]
    assert (orb / "grass.svg").read_bytes() == (GAME / "raw" / "orb" / "grass.svg").read_bytes()
    assert all(svg.read_bytes() == (GAME / "raw" / "flat" / svg.name).read_bytes() for svg in flat.glob("*.svg"))
