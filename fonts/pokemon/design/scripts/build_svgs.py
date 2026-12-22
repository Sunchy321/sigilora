#!/usr/bin/env python3
"""Derive the bare Pokémon energy SVGs from the flat rulebook artwork."""
from __future__ import annotations

import sys
from pathlib import Path
from xml.etree import ElementTree as ET

RAW_DIR = Path(__file__).resolve().parents[2] / "raw"
FLAT_DIR = RAW_DIR / "flat"
DEFAULT_DIR = RAW_DIR / "default"
SVG = "{http://www.w3.org/2000/svg}"

ET.register_namespace("", SVG[1:-1])


def default_svg(source: Path) -> str:
    root = ET.parse(source).getroot()
    artwork = root.find(f"{SVG}g")
    if artwork is None or len(artwork) < 2 or any(path.tag != f"{SVG}path" for path in artwork):
        raise ValueError(f"Expected a disc path followed by the symbol paths in {source}")
    artwork.remove(artwork[0])
    for path in artwork:
        path.set("fill", "currentColor")
    ET.indent(root, space="  ")
    return ET.tostring(root, encoding="unicode") + "\n"


def main() -> None:
    sources = [FLAT_DIR / f"{name.lower()}.svg" for name in sys.argv[1:]]
    if not sources:
        sources = sorted(p for p in FLAT_DIR.glob("*.svg") if not p.name.startswith("mark-"))
    DEFAULT_DIR.mkdir(parents=True, exist_ok=True)
    for source in sources:
        target = DEFAULT_DIR / source.name
        target.write_text(default_svg(source), encoding="utf-8")
        print(f"wrote raw/default/{target.name}")


if __name__ == "__main__":
    main()
