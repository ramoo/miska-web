#!/usr/bin/env python3
"""Puts each screenshot of the base and of the pull request side by side (before | after)
and lists which ones changed. Usage: compare.py <base dir> <head dir> <out dir>
Writes <out dir>/<name>.png and <out dir>/changed.txt, unchanged.txt.
Changed places are framed: red on the before side (gone or changed), green on the after side
(new or changed). Rows are matched like lines in a text diff, so a section added in the middle
of a page frames only that section, not everything that moved down below it."""
import difflib
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

RED, GREEN = (214, 48, 49), (23, 150, 60)


def row_keys(img):
    """One key per pixel row; rows that look the same get the same key."""
    small = img.convert("L").resize((max(1, img.width // 8), img.height), Image.BOX)
    data, w = small.tobytes(), small.width
    # Rounding to 4 levels hides tiny antialiasing differences between the two builds.
    return [bytes(v >> 6 for v in data[y * w:(y + 1) * w]) for y in range(small.height)]


def bands(rows, gap=16, least=8):
    """Groups row numbers into (top, bottom) bands, joining bands less than `gap` rows apart.
    Bands under `least` rows are dropped: a page that moves by a fraction of a pixel redraws
    the edges of text and pictures slightly differently, which shows up as thin bands."""
    out = []
    for y in sorted(rows):
        if out and y - out[-1][1] <= gap:
            out[-1][1] = y
        else:
            out.append([y, y])
    return [b for b in out if b[1] - b[0] + 1 >= least]


def columns(img, top, bottom):
    """Left and right edge of what differs from the background in rows top..bottom."""
    strip = img.crop((0, top, img.width, bottom + 1)).convert("RGB")
    bg = Image.new("RGB", strip.size, strip.getpixel((2, 0)))
    box = ImageChops.difference(strip, bg).getbbox()
    return (box[0], box[2]) if box else (0, img.width)


def frame(img, rows, color):
    """Draws a frame around each band of changed rows, with a light tint inside."""
    img = img.convert("RGB")
    over = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(over)
    pad, stroke = 6, max(3, img.width // 360)
    for top, bottom in bands(rows):
        left, right = columns(img, top, bottom)
        box = (max(0, left - pad), max(0, top - pad), min(img.width - 1, right + pad), min(img.height - 1, bottom + pad))
        draw.rectangle(box, fill=color + (28,), outline=color + (255,), width=stroke)
    return Image.alpha_composite(img.convert("RGBA"), over).convert("RGB")


def looks_same(before, after, rows_a, rows_b):
    """True when two bands of about the same height differ only in how edges are drawn: the page
    moved by a fraction of a pixel, so no row matches exactly, but nothing changed."""
    ha, hb = rows_a[1] - rows_a[0], rows_b[1] - rows_b[0]
    if abs(ha - hb) > 3 or before.width != after.width:
        return False
    h = min(ha, hb)
    pa = before.crop((0, rows_a[0], before.width, rows_a[0] + h)).convert("L")
    pb = after.crop((0, rows_b[0], after.width, rows_b[0] + h)).convert("L")
    diff = ImageChops.difference(pa, pb).point(lambda v: 255 if v > 60 else 0)
    # Changed text or pictures leave many strongly different pixels; a shifted edge leaves few.
    return sum(diff.histogram()[255:]) < pa.width * h * 0.004


def unchanged_band(src, dst, top, bottom, shift):
    """True when rows top..bottom of src appear in dst a few px from top + shift."""
    h = bottom - top + 1
    for d in range(-4, 5):
        t = top + shift + d
        if t < 0 or t + h > dst.height:
            continue
        if looks_same(src, dst, (top, top + h), (t, t + h)):
            return True
    return False


def frame_changes(src, dst, rows, shifts, color):
    """Frames the bands of src rows that changed, leaving out bands found in dst nearby."""
    keep = set()
    for top, bottom in bands(rows):
        # How far src rows had moved in dst just above this band.
        shift = next((sh for start, sh in reversed(shifts) if start <= top), 0)
        if not unchanged_band(src, dst, top, bottom, shift):
            keep.update(range(top, bottom + 1))
    return frame(src, keep, color)


def highlight(before, after):
    """The two screenshots with their changed places framed."""
    a, b = row_keys(before), row_keys(after)
    gone, new, shift_a, shift_b = set(), set(), [], []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            shift_a.append((i1, j1 - i1))
            shift_b.append((j1, i1 - j1))
        if tag in ("replace", "delete"):
            gone.update(range(i1, i2))
        if tag in ("replace", "insert"):
            new.update(range(j1, j2))
    return frame_changes(before, after, gone, shift_a, RED), frame_changes(after, before, new, shift_b, GREEN)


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
    if before is not None:
        before, after = highlight(before, after)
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
