#!/usr/bin/env python3
"""Puts each screenshot of the base and of the pull request side by side (before | after)
and lists which ones changed. Usage: compare.py <base dir> <head dir> <out dir>
Writes <out dir>/<name>.png and <out dir>/changed.txt, unchanged.txt.
Changed places are framed: red on the before side (gone or changed), green on the after side
(new or changed). Rows are matched like lines in a text diff, so a section added in the middle
of a page frames only that section, not everything that moved down below it."""
import difflib
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

RED, GREEN = (214, 48, 49), (23, 150, 60)


def row_keys(img):
    """One key per pixel row; rows that look the same get the same key."""
    small = img.convert("L").resize((max(1, img.width // 2), img.height), Image.BOX)
    data, w = small.tobytes(), small.width
    # Rounding to 8 levels hides tiny antialiasing differences between the two builds.
    return [bytes(v >> 5 for v in data[y * w:(y + 1) * w]) for y in range(small.height)]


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
    # Pieces of one change close together (a blank row between them matches anything) get one frame.
    for top, bottom in bands(rows, gap=48):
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
    # Blurred, an edge that moved by part of a pixel differs only a little; new text still a lot.
    soft = ImageFilter.GaussianBlur(2)
    pa = before.crop((0, rows_a[0], before.width, rows_a[0] + h)).convert("L").filter(soft)
    pb = after.crop((0, rows_b[0], after.width, rows_b[0] + h)).convert("L").filter(soft)
    diff = ImageChops.difference(pa, pb).point(lambda v: 255 if v > 40 else 0)
    # One changed letter leaves 35 or more strongly different pixels; a shifted edge, under 30.
    return sum(diff.histogram()[255:]) < 30


def unchanged_band(src, dst, top, bottom, shifts):
    """True when rows top..bottom of src appear in dst at one of the page's shifts (how far
    matching parts moved between the two screenshots), give or take a few px."""
    h = bottom - top + 1
    for shift in shifts:
        for d in range(-4, 5):
            t = top + shift + d
            if 0 <= t and t + h <= dst.height and looks_same(src, dst, (top, top + h), (t, t + h)):
                return True
    return False


def frame_changes(src, dst, rows, shifts, color):
    """Frames the bands of src rows that changed, leaving out bands found in dst."""
    keep = set()
    for top, bottom in bands(rows):
        # In slices, so a moved section next to a new one is not framed with it.
        for t in range(top, bottom + 1, 32):
            b = min(bottom, t + 31)
            if not unchanged_band(src, dst, t, b, shifts):
                keep.update(range(t, b + 1))
    return frame(src, keep, color)


def main_shifts(moved, most=8):
    """The shifts most rows moved by. A page changed all over matches by chance at hundreds of
    shifts, and trying them all took the check over ten minutes."""
    return [shift for shift, _ in moved.most_common(most)]


def highlight(before, after):
    """The two screenshots with their changed places framed."""
    a, b = row_keys(before), row_keys(after)
    gone, new, moved = set(), set(), Counter()
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal" and i2 - i1 >= 20:
            moved[j1 - i1] += i2 - i1
        if tag in ("replace", "delete"):
            gone.update(range(i1, i2))
        if tag in ("replace", "insert"):
            new.update(range(j1, j2))
    shifts = main_shifts(moved)
    return frame_changes(before, after, gone, shifts, RED), frame_changes(after, before, new, [-s for s in shifts], GREEN)


GAP, LABEL = 24, 40


def fit(img):
    """At most 720 px wide (phone shots are 780 px at 2x) and 2600 px tall."""
    scale = min(1, 720 / img.width, 2600 / img.height)
    return img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)


def compare(before_file, after_file, sheet_file):
    """Writes the two screenshots side by side; False when they are the same."""
    after = Image.open(after_file).convert("RGB")
    before = Image.open(before_file).convert("RGB") if before_file.exists() else None
    if before is not None and before.size == after.size and ImageChops.difference(before, after).getbbox() is None:
        return False
    if before is not None:
        before, after = highlight(before, after)
    a, b = before and fit(before), fit(after)
    w = (a.width if a else b.width) + GAP + b.width
    h = LABEL + max(a.height if a else 0, b.height)
    sheet = Image.new("RGB", (w, h), (236, 236, 232))
    draw = ImageDraw.Draw(sheet)
    draw.text((8, 12), "before" if a else "before: page did not exist", fill=(60, 60, 60))
    draw.text(((a.width if a else b.width) + GAP + 8, 12), "after", fill=(60, 60, 60))
    if a:
        sheet.paste(a, (0, LABEL))
    sheet.paste(b, ((a.width if a else b.width) + GAP, LABEL))
    sheet.save(sheet_file, optimize=True)
    return True


if __name__ == "__main__":
    base, head, out = (Path(a) for a in sys.argv[1:4])
    out.mkdir(parents=True, exist_ok=True)
    files = sorted(head.glob("*.png"))
    # One process per processor: a page changed all over takes about half a minute.
    with ProcessPoolExecutor() as pool:
        results = list(pool.map(compare, [base / f.name for f in files], files, [out / f.name for f in files]))
    changed = [f.stem for f, differs in zip(files, results) if differs]
    same = [f.stem for f, differs in zip(files, results) if not differs]
    (out / "changed.txt").write_text("".join(f"{n}\n" for n in changed))
    (out / "unchanged.txt").write_text("".join(f"{n}\n" for n in same))
    print(f"{len(changed)} changed, {len(same)} unchanged")
