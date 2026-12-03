#!/usr/bin/env python3
"""Audit rendered course fronts and write a viewport contact sheet to /tmp."""
import argparse
import re
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
VIEWPORTS = ((1440, 900), (1280, 800), (1000, 650), (390, 844))
THEMES = ("light", "dark")


def stitch(slug, directory):
    gutter = 24
    sheet = Image.new("RGB", (2 * (1440 + gutter), sum(h + gutter for _, h in VIEWPORTS)), "#aaaaaa")
    draw = ImageDraw.Draw(sheet)
    top = 0
    for width, height in VIEWPORTS:
        for column, theme in enumerate(THEMES):
            left = column * (1440 + gutter)
            draw.text((left + 6, top + 5), f"{slug}   {width} × {height}   {theme}", fill="black")
            with Image.open(directory / f"{slug}-{width}-{theme}.png") as shot:
                sheet.paste(shot, (left, top + gutter))
        top += height + gutter
    sheet.save(f"/tmp/front-lint-{slug}.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slugs", nargs="+")
    slugs = parser.parse_args().slugs
    for slug in slugs:
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
            parser.error(f"invalid course slug: {slug}")
        if not (ROOT / "courses" / slug / "index.html").is_file():
            parser.error(f"course front missing: {slug}")

    with tempfile.TemporaryDirectory() as temp:
        result = subprocess.run([
            "node", str(HERE / "front_lint.mjs"), str(ROOT),
            temp, *(f"{w}x{h}" for w, h in VIEWPORTS), *THEMES, "--", *slugs,
        ])
        for slug in slugs:
            directory = Path(temp)
            if all((directory / f"{slug}-{w}-{t}.png").is_file() for w, _ in VIEWPORTS for t in THEMES):
                stitch(slug, directory)
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
