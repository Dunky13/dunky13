#!/usr/bin/env python3
"""Write -light.svg and -dark.svg from every prototypes/*/src/*.svg.

A source SVG holds both palettes in its <style>, each wrapped in markers:
  /*@light*/ svg { --bg: #fff; } /*@end*/
  /*@dark*/  svg { --bg: #0d1117; } /*@end*/
Each output keeps one palette. READMEs pick a file with <picture>, which
follows the viewer's GitHub theme (an @media rule inside an <img> SVG may
follow the OS instead). Sources without markers are copied once as-is.
"""
import re
import sys
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent
BLOCK = re.compile(r"/\*@(light|dark)\*/(.*?)/\*@end\*/", re.S)


def render(src: str, theme: str) -> str:
    return BLOCK.sub(lambda m: m.group(2) if m.group(1) == theme else "", src)


def main() -> int:
    written = 0
    for src_path in sorted(ROOT.glob("*/src/*.svg")):
        src = src_path.read_text()
        out_dir = src_path.parent.parent / "assets"
        out_dir.mkdir(exist_ok=True)
        themes = sorted({m.group(1) for m in BLOCK.finditer(src)})
        if themes and themes != ["dark", "light"]:
            sys.exit(f"{src_path}: needs both @light and @dark blocks, found {themes}")
        outputs = {f"{src_path.stem}-{t}.svg": render(src, t) for t in themes} or {src_path.name: src}
        for name, svg in outputs.items():
            assert "/*@" not in svg, f"{src_path}: unclosed theme marker"
            ElementTree.fromstring(svg)  # fail on malformed XML before GitHub shows a broken image
            (out_dir / name).write_text(svg)
            written += 1
    print(f"wrote {written} SVG files")
    return 0


if __name__ == "__main__":
    # self-check: each theme keeps only its own palette
    sample = "<svg><style>/*@light*/a{}/*@end*//*@dark*/b{}/*@end*/</style></svg>"
    assert render(sample, "light") == "<svg><style>a{}</style></svg>"
    assert render(sample, "dark") == "<svg><style>b{}</style></svg>"
    sys.exit(main())
