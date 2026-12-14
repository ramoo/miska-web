#!/usr/bin/env python3
"""Puts each screenshot of the base and of the pull request side by side (before | after)
and lists which ones changed. Usage: compare.py <base dir> <head dir> <out dir>
Writes <out dir>/<name>.png and <out dir>/changed.txt, unchanged.txt."""
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

base, head, out = (Path(a) for a in sys.argv[1:4])
out.mkdir(parents=True, exist_ok=True)
GAP, LABEL = 24, 40
changed, same = [], []
for after_file in sorted(head.glob("*.png")):
    name = after_file.stem
    after = Image.open(after_file).convert("RGB")
    before_file = base / after_file.name
    before = Image.open(before_file).convert("RGB") if before_file.exists() else None
    if before is not None and before.size == after.size and ImageChops.difference(before, after).getbbox() is None:
        same.append(name)
        continue
    changed.append(name)
    # Each side at most 720 px wide (phone shots are 780 px at 2x) and 2600 px tall.
    def fit(img):
        if img is None:
            return None
        scale = min(1, 720 / img.width, 2600 / img.height)
        return img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    a, b = fit(before), fit(after)
    w = (a.width if a else b.width) + GAP + b.width
    h = LABEL + max(a.height if a else 0, b.height)
    sheet = Image.new("RGB", (w, h), (236, 236, 232))
    draw = ImageDraw.Draw(sheet)
    draw.text((8, 12), "before" if a else "before: page did not exist", fill=(60, 60, 60))
    draw.text(((a.width if a else b.width) + GAP + 8, 12), "after", fill=(60, 60, 60))
    if a:
        sheet.paste(a, (0, LABEL))
    sheet.paste(b, ((a.width if a else b.width) + GAP, LABEL))
    sheet.save(out / f"{name}.png", optimize=True)
(out / "changed.txt").write_text("".join(f"{n}\n" for n in changed))
(out / "unchanged.txt").write_text("".join(f"{n}\n" for n in same))
print(f"{len(changed)} changed, {len(same)} unchanged")
