#!/usr/bin/env python3
"""Draw the news-image-20261207 front page: one 1024x1024 PNG summing up
Monday 7 December 2026 in a single newspaper page.

Build-time only: Pillow + DejaVu fonts render entry.png from news.json.
The submitted program (main.ts) only copies the finished entry.png, so the
graded run needs no fonts and no network. Deterministic: same news.json in,
same bytes out.

Layout ("THE MONDAY WORLD"): masthead + dateline, one big lead story with a
drawn scene, a two-story right rail, three cards across the lower page, a
red ticker strip, and a footer naming every story's source and date.

When news.json has "draft": true, a red DRAFT ribbon is drawn and the footer
says so in plain words: the page then holds placeholder stories dated
6 December 2026 and must NOT be submitted until the data file is replaced
with stories first reported on Monday 7 December 2026 (UTC).
"""

import json
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 1024
M = 28                      # outer margin
CW = W - 2 * M              # content width: 968
PAPER = (247, 243, 232)     # newsprint
INK = (24, 24, 24)
RED = (163, 22, 33)
NAVY = (22, 38, 77)
GRAY = (104, 100, 92)
LIGHT = (255, 255, 255)
CARD = (255, 253, 247)
RULE = (24, 24, 24)
GOLD = (201, 162, 39)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_I = lambda s: font("DejaVuSansMono-Oblique.ttf", s)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; returns lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, fnt, max_w, color, leading):
    """Draw wrapped paragraph; return y just below the last line."""
    for line in wrap(d, text, fnt, max_w):
        d.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def kicker(d, x, y, text, color=RED, size=15):
    d.text((x, y), text, font=SANS_B(size), fill=color)
    return y + size + 8


def source_line(d, x, y, text, max_w, size=12):
    fnt = SANS_I(size)
    return para(d, x, y, text, fnt, max_w, GRAY, size + 5)


# ------------------------------------------------------------------ scenes
def scene_skyline(d, x, y, w, h):
    """Night city skyline with a flare burst."""
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    for i in range(14):  # stars
        sx = x + (i * 67) % w
        sy = y + (i * 29) % (h // 3)
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 240, 180))
    # flare burst, upper right
    fx, fy = x + int(w * 0.74), y + int(h * 0.30)
    for ang in range(0, 360, 30):
        import math
        dx = math.cos(math.radians(ang)) * 46
        dy = math.sin(math.radians(ang)) * 46
        d.line([fx, fy, fx + dx, fy + dy], fill=(255, 190, 60), width=3)
    d.ellipse([fx - 12, fy - 12, fx + 12, fy + 12], fill=(255, 220, 120))
    # buildings
    heights = [0.62, 0.45, 0.78, 0.55, 0.88, 0.48, 0.70, 0.58]
    bw = w // len(heights)
    for i, fh in enumerate(heights):
        bx = x + i * bw
        bh = int(h * fh)
        d.rectangle([bx + 3, y + h - bh, bx + bw - 3, y + h], fill=(12, 20, 48))
        for wy in range(y + h - bh + 8, y + h - 6, 16):
            for wx in (bx + 8, bx + bw - 14):
                d.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 214, 110))


def scene_capitol(d, x, y, w, h):
    """Capitol dome on a plinth, scaled to the box."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    cx = x + w // 2
    base = y + h - max(6, h // 12)
    col_h = int(h * 0.30)
    d.rectangle([x + 10, base, x + w - 10, base + max(4, h // 14)],
                fill=(90, 90, 88))
    half = int(w * 0.17)
    stone = (226, 226, 220)
    d.rectangle([cx - half, base - col_h, cx + half, base], fill=stone,
                outline=(150, 150, 145))
    for i in range(-2, 3):
        px = cx + i * (half // 2)
        d.rectangle([px - 2, base - col_h + 3, px + 2, base - 3],
                    fill=(120, 120, 116))
    d.rectangle([cx - half - 4, base - col_h - 5, cx + half + 4,
                 base - col_h], fill=stone)
    dome_r = int(w * 0.15)
    drum_h = max(4, h // 10)
    dome_top = base - col_h - 5 - drum_h - dome_r
    d.rectangle([cx - dome_r + 4, dome_top + dome_r - 2,
                 cx + dome_r - 4, base - col_h - 5], fill=stone,
                outline=(150, 150, 145))
    d.pieslice([cx - dome_r, dome_top, cx + dome_r, dome_top + 2 * dome_r],
               180, 360, fill=stone, outline=(150, 150, 145))
    d.rectangle([cx - 2, dome_top - 6, cx + 2, dome_top], fill=RED)
    d.ellipse([cx - 3, dome_top - 9, cx + 3, dome_top - 3], fill=RED)


def scene_chart(d, x, y, w, h):
    """Falling market line over bars."""
    d.rectangle([x, y, x + w, y + h], fill=(235, 240, 235))
    d.line([x + 8, y + h - 14, x + w - 8, y + h - 14], fill=GRAY, width=2)
    d.line([x + 8, y + 10, x + 8, y + h - 14], fill=GRAY, width=2)
    bars = [0.30, 0.55, 0.42, 0.70, 0.52, 0.86]
    bw = (w - 24) // len(bars)
    for i, bh in enumerate(bars):
        bx = x + 14 + i * bw
        d.rectangle([bx, y + h - 14 - int((h - 34) * bh), bx + bw - 8,
                     y + h - 14], fill=(150, 170, 150))
    pts = [(x + 16 + i * (w - 32) // 5,
            y + 16 + int((h - 40) * f)) for i, f in
           enumerate([0.10, 0.28, 0.22, 0.55, 0.48, 0.82])]
    d.line(pts, fill=RED, width=4, joint="curve")
    for px, py in pts:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)


def scene_coin(d, x, y, w, h):
    """Gold coin with a B."""
    d.rectangle([x, y, x + w, y + h], fill=(247, 236, 205))
    cx, cy = x + w // 2, y + h // 2
    r = h // 2 - 3
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD)
    d.ellipse([cx - r + 8, cy - r + 8, cx + r - 8, cy + r - 8],
              outline=(255, 240, 180), width=3)
    fnt = SERIF_B(int(r * 1.05))
    d.text((cx, cy - fnt.size // 2 - 2), "B", font=fnt, fill=(120, 85, 10),
           anchor="ma")


def scene_ballot(d, x, y, w, h):
    """Ballot box with a paper and a check, scaled to the box."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
    cx = x + w // 2
    box_w = int(w * 0.34)
    box_h = int(h * 0.46)
    box_top = y + h - box_h - max(4, h // 14)
    d.rectangle([cx - box_w, box_top, cx + box_w, box_top + box_h], fill=NAVY)
    d.rectangle([cx - box_w - 4, box_top - 6, cx + box_w + 4, box_top],
                fill=(16, 28, 58))
    d.rectangle([cx - box_w // 3, box_top - 4, cx + box_w // 3,
                 box_top - 2], fill=(10, 10, 10))
    pw, ph = int(w * 0.16), int(h * 0.52)
    px, py = cx - pw // 2, box_top - ph + 2
    d.polygon([(px, py), (px + pw, py), (px + pw, py + ph),
               (px, py + ph)], fill=(255, 255, 255),
              outline=(120, 120, 116))
    d.line([(px + 3, py + ph - 8), (px + pw // 2 - 4, py + ph - 3),
            (px + pw - 3, py + 4)], fill=RED, width=3, joint="curve")


def scene_flag(d, x, y, w, h):
    """Chequered flag on a pole."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 238, 232))
    px = x + 16
    d.line([px, y + 8, px, y + h - 8], fill=(60, 60, 60), width=4)
    fx, fy, fw, fh = px + 4, y + 10, w - 40, h - 20
    cell = max(6, min(fw, fh) // 5)
    for r in range(fh // cell):
        for c in range(fw // cell):
            if (r + c) % 2 == 0:
                d.rectangle([fx + c * cell, fy + r * cell,
                             fx + (c + 1) * cell, fy + (r + 1) * cell],
                            fill=(20, 20, 20))


SCENES = {"skyline": scene_skyline, "capitol": scene_capitol,
          "chart": scene_chart, "coin": scene_coin,
          "ballot": scene_ballot, "flag": scene_flag}


def draw_scene(d, key, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=(180, 175, 165), width=1)
    SCENES.get(key, scene_skyline)(d, x + 1, y + 1, w - 2, h - 2)


# ------------------------------------------------------------------- page
def main():
    with open(os.path.join(HERE, "news.json"), encoding="utf-8") as fh:
        data = json.load(fh)

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead
    y = M
    d.line([M, y + 4, M + CW, y + 4], fill=RULE, width=3)
    y += 16
    name = data["paper"]
    fnt = SERIF_B(66)
    d.text((M + CW // 2, y), name, font=fnt, fill=INK, anchor="ma")
    y += 82
    d.line([M, y, M + CW, y], fill=RULE, width=2)
    y += 8
    fnt = SANS_B(15)
    left = data["date_line"]
    right = "ONE PAGE  •  ONE DAY  •  ALL THE WORLD'S NEWS"
    d.text((M, y), left, font=fnt, fill=INK)
    tw = d.textlength(right, font=fnt)
    d.text((M + CW - tw, y), right, font=fnt, fill=INK)
    y += 24
    d.line([M, y, M + CW, y], fill=RULE, width=3)

    # --- draft ribbon (only when news.json says draft)
    if data.get("draft"):
        y += 8
        rh = 30
        d.rectangle([M, y, M + CW, y + rh], fill=RED)
        note = "DRAFT PREVIEW — STORIES DATED 6 DECEMBER 2026 — FINAL EDITION USES 7 DECEMBER NEWS"
        nf = SANS_B(15)
        d.text((M + CW // 2, y + rh // 2 - 8), note, font=nf,
               fill=(255, 255, 255), anchor="ma")
        y += rh + 10
    else:
        y += 10

    top = y
    lead = data["lead"]
    rail = data["rail"]
    cards = data["cards"]

    # --- lead story (left, wide)
    lx, lw = M, 596
    ly = top
    ly = kicker(d, lx, ly, lead["kicker"])
    ly = para(d, lx, ly, lead["headline"], SERIF_B(36), lw, INK, 44)
    ly += 6
    draw_scene(d, lead["scene"], lx, ly, lw, 140)
    ly += 140 + 10
    ly = para(d, lx, ly, lead["body"], SANS(17), lw, INK, 23)
    ly += 6
    ly = source_line(d, lx, ly, lead["source"], lw)

    # --- right rail (two stories)
    rx, rw = M + lw + 28, CW - lw - 28
    ry = top
    for i, st in enumerate(rail):
        if i:
            d.line([rx, ry + 4, rx + rw, ry + 4], fill=(200, 195, 185), width=1)
            ry += 16
        ry = kicker(d, rx, ry, st["kicker"], size=14)
        ry = para(d, rx, ry, st["headline"], SERIF_B(23), rw, INK, 28)
        ry += 4
        draw_scene(d, st["scene"], rx, ry, rw, 64)
        ry += 64 + 8
        ry = para(d, rx, ry, st["body"], SANS(15), rw, INK, 20)
        ry += 4
        ry = source_line(d, rx, ry, st["source"], rw)

    mid = max(ly, ry) + 12
    d.line([M, mid, M + CW, mid], fill=RULE, width=2)
    mid += 10

    # --- three cards across the lower page; scene strip at each card's foot
    cw = (CW - 2 * 20) // 3
    card_h = 194
    cy = mid
    for i, st in enumerate(cards):
        cx = M + i * (cw + 20)
        d.rectangle([cx, cy, cx + cw, cy + card_h], fill=CARD,
                    outline=(200, 195, 185), width=1)
        ix = cx + 12
        iy = cy + 10
        iy = kicker(d, ix, iy, st["kicker"], size=12)
        iy = para(d, ix, iy, st["headline"], SERIF_B(19), cw - 24, INK, 22)
        iy += 2
        iy = para(d, ix, iy, st["body"], SANS(14), cw - 24, INK, 17)
        iy += 4
        iy = source_line(d, ix, iy, st["source"], cw - 24, size=11)
        draw_scene(d, st["scene"], cx + 1, cy + card_h - 44, cw - 2, 43)

    ty = cy + card_h + 8
    # --- ticker strip
    th = 36
    d.rectangle([M, ty, M + CW, ty + th], fill=RED)
    items = list(data["ticker"])
    size = 14
    tf = SANS_B(size)
    tick = "  •  ".join(items)
    while d.textlength(tick, font=tf) > CW - 24 and size > 12:
        size -= 1
        tf = SANS_B(size)
        tick = "  •  ".join(items)
    while items and d.textlength(tick, font=tf) > CW - 24:
        items.pop()
        tick = "  •  ".join(items)
    d.text((M + 12, ty + th // 2 - 9), tick, font=tf, fill=(255, 255, 255))
    ty += th + 8

    # --- footer (one block: draft note replaces the generic line when draft)
    if data.get("draft"):
        fy = para(d, M, ty, data["draft_note"], SANS_B(12), CW, RED, 17)
    else:
        fy = para(d, M, ty, data["footer"], SANS(12), CW, GRAY, 17)
        fy += 2
        fy = para(d, M, fy,
                  "All stories on this page were first reported on "
                  "Monday 7 December 2026 (UTC).",
                  SANS_B(12), CW, INK, 17)
    if fy > H - M:
        print(f"WARNING: footer ends at y={fy}, past the bottom margin "
              f"{H - M}; shorten copy")
    rule_y = min(H - 10, fy + 8)
    if rule_y > fy + 2:
        d.line([M, rule_y, M + CW, rule_y], fill=RULE, width=2)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
