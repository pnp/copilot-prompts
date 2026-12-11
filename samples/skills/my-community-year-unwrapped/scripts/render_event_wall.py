#!/usr/bin/env python3
"""Render the "Where I contributed" scene: an animated badge grid of the top named/public events.

Usage:
  python render_event_wall.py --events events.json --year 2026 --frame frame.png --slide slide.png
  python render_event_wall.py --events events.json --year 2026 --frames-dir frames/ --seconds 5 --fps 30
  [--logos-dir input/logos] [--max 10] [--shown-out shown_events.json]

events.json is written by compute_totals.py --events-out. Only events with included_as == "named" and
public == true are drawn, in rank order (top_events), max 10 (min 1; <6 is fine, the grid adapts).
Names are drawn exactly as in events.json (official name + edition) so spelling matches the summary table.
Logos: only official logos the user supplied, file named after the event slug (e.g. espc-2026.png) in
--logos-dir; otherwise a styled text badge in the palette. --shown-out writes the list of names drawn,
for check_outputs.py --shown-events.
"""
import argparse
import json
import os
import re
import sys
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

NAVY = (27, 26, 85)
PURPLE = (91, 95, 199)
BLUE = (15, 108, 189)
GOLD = (242, 193, 78)
WHITE = (255, 255, 255)
FONT_CANDIDATES = [
    "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "C:/Windows/Fonts/segoeuib.ttf",
    "/Library/Fonts/Arial Bold.ttf",
]


def font(size):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def background(size):
    W, H = size
    grad = np.linspace(0, 1, H)[:, None, None]
    top = np.array(NAVY)[None, None, :]
    bot = np.array((48, 36, 120))[None, None, :]
    arr = (top * (1 - grad) + bot * grad) * np.ones((1, W, 1))
    return Image.fromarray(arr.astype("uint8"), "RGB").convert("RGBA")


def find_logo(logos_dir, name):
    if not logos_dir:
        return None
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        p = os.path.join(logos_dir, slug(name) + ext)
        if os.path.exists(p):
            return Image.open(p).convert("RGBA")
    return None


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


@lru_cache(maxsize=None)
def fit_size(w, h, name, hi=58, lo=40):
    """Largest font size (lo..hi) at which the name fits the badge in <= 3 lines."""
    d = ImageDraw.Draw(Image.new("RGBA", (w, h)))
    for size in range(hi, lo - 1, -2):
        f = font(size)
        lines = wrap(d, name, f, w - 50)
        if len(lines) <= 3 and len(lines) * size * 1.2 <= h - 24 and \
                max(d.textlength(ln, font=f) for ln in lines) <= w - 40:
            return size
    return lo


def badge(w, h, name, logo, accent, size):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 4, fill=accent + (235,), outline=GOLD + (255,), width=4)
    if logo is not None:
        lg = logo.copy()
        lg.thumbnail((w - 40, h - 30))
        img.alpha_composite(lg, ((w - lg.width) // 2, (h - lg.height) // 2))
        return img
    f = font(size)
    lines = wrap(d, name, f, w - 50)
    y = (h - len(lines) * size * 1.2) / 2
    for ln in lines:
        d.text(((w - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=WHITE)
        y += size * 1.2
    return img


def compose(size, names, logos, year, progress):
    W, H = size
    img = background(size)
    vertical = H > 1500
    d = ImageDraw.Draw(img)
    ft = font(84 if vertical else 70)
    t = "Where I contributed"
    d.text(((W - d.textlength(t, font=ft)) / 2, 240 if vertical else 90), t, font=ft, fill=WHITE)
    fs = font(50 if vertical else 42)
    sub = f"{year} · conferences & community events"
    while d.textlength(sub, font=fs) > W - 120 and fs.size > 34:
        fs = font(fs.size - 2)
    d.text(((W - d.textlength(sub, font=fs)) / 2, 350 if vertical else 185), sub, font=fs, fill=GOLD)
    top, bottom = (470, 1600) if vertical else (280, 1230)
    n = len(names)
    cols = 1 if n <= 3 else 2
    rows = (n + cols - 1) // cols
    gap = 28
    bw = (W - 160 - gap * (cols - 1)) // cols
    bh = min(200, (bottom - top - gap * (rows - 1)) // rows)
    grid_h = rows * bh + (rows - 1) * gap
    y0 = top + (bottom - top - grid_h) // 2
    accents = [BLUE, PURPLE]
    size = min(fit_size(bw, bh, nm, lo=40 if vertical else 32) for nm in names)  # one size for all badges
    for i, name in enumerate(names):
        # staggered pop-in: badge i appears at progress i/n, eases in over 1/n of the animation
        local = min(1.0, max(0.0, (progress - i / max(n, 1) * 0.8) * n / 1.6))
        if local <= 0:
            continue
        e = 1 - (1 - local) ** 3
        r, c = divmod(i, cols)
        if cols == 2 and r == rows - 1 and n % 2 == 1:
            x = (W - bw) // 2
        else:
            x = 80 + c * (bw + gap)
        y = y0 + r * (bh + gap)
        b = badge(bw, bh, name, logos.get(name), accents[(r + c) % 2], size)
        if e < 1:
            sw, sh = max(1, int(bw * (0.7 + 0.3 * e))), max(1, int(bh * (0.7 + 0.3 * e)))
            b = b.resize((sw, sh))
            alpha = b.getchannel("A").point(lambda a: int(a * e))
            b.putalpha(alpha)
            x, y = x + (bw - sw) // 2, y + (bh - sh) // 2
        pad = 30  # soft gold glow drawn on a small patch around the badge (fast)
        glow = Image.new("RGBA", (b.width + 2 * pad, b.height + 2 * pad), (0, 0, 0, 0))
        ImageDraw.Draw(glow).rounded_rectangle((pad - 6, pad - 6, pad + b.width + 6, pad + b.height + 6),
                                               radius=bh // 4, fill=GOLD + (int(70 * e),))
        img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(12)), (x - pad, y - pad))
        img.alpha_composite(b, (x, y))
    return img.convert("RGB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--events", required=True)
    ap.add_argument("--year", required=True)
    ap.add_argument("--frame")
    ap.add_argument("--slide")
    ap.add_argument("--frames-dir")
    ap.add_argument("--seconds", type=float, default=5.0)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--logos-dir")
    ap.add_argument("--max", type=int, default=10)
    ap.add_argument("--shown-out")
    a = ap.parse_args()
    d = json.load(open(a.events, encoding="utf-8"))
    ok = {e["name"] for e in d.get("events", []) if e.get("included_as") == "named" and e.get("public")}
    names = [n for n in d.get("top_events", []) if n in ok][: a.max]
    if not names:
        sys.exit("No named/public events: omit the 'Where I contributed' scene and slide and tell the user.")
    logos = {n: lg for n in names if (lg := find_logo(a.logos_dir, n)) is not None}
    if a.frame:
        compose((1080, 1920), names, logos, a.year, 1.0).save(a.frame)
    if a.slide:
        compose((1080, 1350), names, logos, a.year, 1.0).save(a.slide)
    if a.frames_dir:
        os.makedirs(a.frames_dir, exist_ok=True)
        total = int(round(a.seconds * a.fps))
        anim = max(1, int(total * 0.7))  # badges pop in over 70% of the scene, then hold
        for i in range(total):
            compose((1080, 1920), names, logos, a.year, min(1.0, (i + 1) / anim)).save(
                os.path.join(a.frames_dir, f"events_{i:04d}.png"))
    if a.shown_out:
        with open(a.shown_out, "w", encoding="utf-8") as fh:
            json.dump(names, fh, indent=2)
    print(f"events shown: {len(names)} · logos used: {len(logos)}")


if __name__ == "__main__":
    main()
