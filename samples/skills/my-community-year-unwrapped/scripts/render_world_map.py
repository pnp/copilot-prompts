#!/usr/bin/env python3
"""Render the "World tour" map: a stylised dotted world map with glowing city pins, labels,
chronological route arcs and a big "[N] cities · [M] countries" count.

Usage:
  python render_world_map.py --cities cities.json --year 2026 --frame out_frame.png --slide out_slide.png
  python render_world_map.py --cities cities.json --year 2026 --frames-dir frames/ --seconds 4 --fps 30

cities.json (written by compute_totals.py --cities-out):
  {"cities": [{"city", "country", "lat"?, "lon"?, "first_date", "activities", "included_as"}],
   "cities_total": N, "countries_total": M}
Only cities with included_as == "named" get a pin and label; N/M are taken from the file
(they already include "aggregate" cities, which are counted but never shown).
Coordinates: lat/lon in the file, else the bundled ../references/city_coords.json lookup.
Base map: ../references/world_land.json (original simplified outlines, no third-party imagery).
"""
import argparse
import json
import math
import os
import sys

import numpy as np
from matplotlib.path import Path as MplPath
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from number_format import display_count, display_value  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "references")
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


def load_land():
    d = json.load(open(os.path.join(REF, "world_land.json"), encoding="utf-8"))
    land = [MplPath(np.array(v)) for v in d["land"].values()]
    holes = [MplPath(np.array(v)) for v in d["holes"].values()]
    return land, holes


def geocode(cities):
    lookup = json.load(open(os.path.join(REF, "city_coords.json"), encoding="utf-8"))["cities"]
    low = {k.lower(): v for k, v in lookup.items()}
    out, missing = [], []
    for c in cities:
        if c.get("lat") is None or c.get("lon") is None:
            hit = low.get(c["city"].strip().lower())
            if not hit:
                missing.append(c["city"])
                continue
            c = dict(c, lat=hit["lat"], lon=hit["lon"])
        out.append(c)
    return out, missing


def fit_view(pins, w, h):
    """Return (lon0, lat1, scale) for an equirectangular view fitting the pins into w x h."""
    if not pins:
        lons, lats = [-170, 180], [-55, 75]
    else:
        lons = [p["lon"] for p in pins]
        lats = [p["lat"] for p in pins]
    lo0, lo1 = min(lons), max(lons)
    la0, la1 = min(lats), max(lats)
    span_lon = max(lo1 - lo0, 40) * 1.35
    span_lat = max(la1 - la0, 20) * 1.35
    cx, cy = (lo0 + lo1) / 2, (la0 + la1) / 2
    scale = min(w / span_lon, h / span_lat)
    scale = max(scale, w / 360.0)
    vis_lon, vis_lat = w / scale, h / scale
    cx = min(max(cx, -180 + vis_lon / 2), 180 - vis_lon / 2) if vis_lon < 360 else 0
    cy = min(max(cy, -58 + vis_lat / 2), 82 - vis_lat / 2) if vis_lat < 140 else 12
    return cx - vis_lon / 2, cy + vis_lat / 2, scale


def draw_map(size, box, pins, progress, land, holes):
    """Draw dotted map + pins/routes into an RGBA layer of `size`; map occupies `box`."""
    W, H = size
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    lon0, lat1, s = fit_view(pins, bw, bh)
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    step = 11 if s < 6 else 14
    xs = np.arange(x0 + step / 2, x1, step)
    ys = np.arange(y0 + step / 2, y1, step)
    gx, gy = np.meshgrid(xs, ys)
    lon = lon0 + (gx - x0) / s
    lat = lat1 - (gy - y0) / s
    pts = np.column_stack([lon.ravel(), lat.ravel()])
    inside = np.zeros(len(pts), bool)
    for p in land:
        inside |= p.contains_points(pts)
    for p in holes:
        inside &= ~p.contains_points(pts)
    r = step * 0.30
    for (px, py), ok in zip(np.column_stack([gx.ravel(), gy.ravel()]), inside):
        if ok:
            d.ellipse([px - r, py - r, px + r, py + r], fill=PURPLE + (200,))

    def proj(p):
        return x0 + (p["lon"] - lon0) * s, y0 + (lat1 - p["lat"]) * s

    ordered = sorted(pins, key=lambda c: c.get("first_date") or "")
    n = len(ordered)
    shown = n if progress >= 1 else int(math.floor(progress * n + 1e-9))
    partial = progress * n - shown if progress < 1 else 0
    # route arcs (chronological)
    for i in range(1, n):
        if i > shown:
            break
        a, b = proj(ordered[i - 1]), proj(ordered[i])
        frac = 1.0 if i < shown else min(1.0, partial * 1.0) if i == shown else 0
        if i == shown and progress >= 1:
            frac = 1.0
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 0.18 * math.dist(a, b) - 10
        prev = a
        steps = 40
        for k in range(1, int(steps * frac) + 1):
            t = k / steps
            q = ((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * mx + t * t * b[0],
                 (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * my + t * t * b[1])
            d.line([prev, q], fill=GOLD + (170,), width=3)
            prev = q
    # glow + pins
    glow = Image.new("RGBA", size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for c in ordered[:max(shown, 0)]:
        x, y = proj(c)
        gd.ellipse([x - 26, y - 26, x + 26, y + 26], fill=GOLD + (150,))
    glow = glow.filter(ImageFilter.GaussianBlur(12))
    layer = Image.alpha_composite(layer, glow)
    d = ImageDraw.Draw(layer)
    f = font(34 if n <= 12 else 28)
    taken = [(proj(c)[0] - 14, proj(c)[1] - 14, proj(c)[0] + 14, proj(c)[1] + 14) for c in ordered[:max(shown, 0)]]
    for c in ordered[:max(shown, 0)]:
        x, y = proj(c)
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=GOLD + (255,), outline=WHITE + (255,), width=4)
        label = c["city"]
        tw = d.textlength(label, font=f)
        th = f.size
        cands = []
        for dist in (18, 60, 110, 160):
            cands += [(dist, -th - 6 - dist / 3), (dist, 8 + dist / 3), (-tw - dist, -th - 6 - dist / 3),
                      (-tw - dist, 8 + dist / 3), (-tw / 2, -th - 8 - dist), (-tw / 2, dist)]
        pad = 6
        rect = None
        for dx, dy in cands:
            r0 = (x + dx - pad, y + dy - pad, x + dx + tw + pad, y + dy + th + pad)
            if (r0[0] >= x0 and r0[2] <= x1 and r0[1] >= y0 and r0[3] <= y1
                    and not any(not (r0[2] < r[0] or r0[0] > r[2] or r0[3] < r[1] or r0[1] > r[3]) for r in taken)):
                rect = r0
                break
        if rect is None:
            rect = (x + 18 - pad, y + 8 - pad, x + 18 + tw + pad, y + 8 + th + pad)
        taken.append(rect)
        taken.append((x - 14, y - 14, x + 14, y + 14))
        lx = min(max(x, rect[0]), rect[2])
        ly = min(max(y, rect[1]), rect[3])
        if math.dist((lx, ly), (x, y)) > 24:  # leader line for labels pushed away from their pin
            d.line([(x, y), (lx, ly)], fill=WHITE + (200,), width=2)
        d.text((rect[0] + pad, rect[1] + pad), label, font=f, fill=WHITE + (255,), stroke_width=4,
               stroke_fill=NAVY + (255,))
    return layer


def background(size):
    W, H = size
    grad = np.linspace(0, 1, H)[:, None, None]
    top = np.array(NAVY)[None, None, :]
    bot = np.array((48, 36, 120))[None, None, :]
    arr = (top * (1 - grad) + bot * grad) * np.ones((1, W, 1))
    return Image.fromarray(arr.astype("uint8"), "RGB").convert("RGBA")


def compose(size, pins, n_cities, n_countries, year, progress, land, holes):
    W, H = size
    img = background(size)
    vertical = H > 1500
    if vertical:
        box = (20, 420, W - 20, 1360)
        title_y, count_y, sub_y = 240, 1400, 1640
        big = 150
    else:
        box = (40, 230, W - 40, 900)
        title_y, count_y, sub_y = 90, 960, 1170
        big = 120
    img = Image.alpha_composite(img, draw_map(size, box, pins, progress, land, holes))
    d = ImageDraw.Draw(img)
    ft = font(84 if vertical else 72)
    t = "World tour " + str(year)
    d.text(((W - d.textlength(t, font=ft)) / 2, title_y), t, font=ft, fill=WHITE)
    ease = 1 - (1 - min(1.0, progress * 1.25)) ** 3
    if ease >= 1:  # final value in the public display style (< 100 exact; >= 100 rounded up to the hundred + "+")
        line = f"{display_count(n_cities)} cities · {display_count(n_countries)} countries"
    else:
        c1 = int(round(display_value(n_cities) * ease))
        c2 = int(round(display_value(n_countries) * ease))
        line = f"{c1:,} cities · {c2:,} countries"
    fb = font(big)
    while d.textlength(line, font=fb) > W - 100 and fb.size > 60:
        fb = font(fb.size - 6)
    d.text(((W - d.textlength(line, font=fb)) / 2, count_y), line, font=fb, fill=GOLD,
           stroke_width=2, stroke_fill=NAVY)
    fs = font(54 if vertical else 46)
    sub = "in person with the community"
    d.text(((W - d.textlength(sub, font=fs)) / 2, sub_y), sub, font=fs, fill=WHITE)
    return img.convert("RGB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cities", required=True)
    ap.add_argument("--year", required=True)
    ap.add_argument("--frame", help="still 1080x1920 PNG (final state)")
    ap.add_argument("--slide", help="still 1080x1350 carousel PNG (final state)")
    ap.add_argument("--frames-dir", help="write an animated 1080x1920 frame sequence here")
    ap.add_argument("--seconds", type=float, default=4.0)
    ap.add_argument("--fps", type=int, default=30)
    a = ap.parse_args()
    data = json.load(open(a.cities, encoding="utf-8"))
    cities = data.get("cities", [])
    named = [c for c in cities if c.get("included_as", "aggregate") == "named"]
    pins, missing = geocode(named)
    if missing:
        sys.exit("No coordinates for: " + ", ".join(missing) + " - add lat/lon to the cities JSON.")
    n_cities = data.get("cities_total", len([c for c in cities if c.get("included_as") != "excluded"]))
    n_countries = data.get("countries_total", len({c["country"] for c in cities if c.get("included_as") != "excluded"}))
    if n_cities == 0:
        sys.exit("No in-person cities: omit the World tour scene/slide and tell the user.")
    land, holes = load_land()
    if a.frame:
        compose((1080, 1920), pins, n_cities, n_countries, a.year, 1.0, land, holes).save(a.frame)
    if a.slide:
        compose((1080, 1350), pins, n_cities, n_countries, a.year, 1.0, land, holes).save(a.slide)
    if a.frames_dir:
        os.makedirs(a.frames_dir, exist_ok=True)
        total = int(round(a.seconds * a.fps))
        anim = max(1, int(total * 0.7))  # pins/routes/count animate for 70%, then hold
        for i in range(total):
            p = min(1.0, (i + 1) / anim)
            compose((1080, 1920), pins, n_cities, n_countries, a.year, p, land, holes).save(
                os.path.join(a.frames_dir, f"world_{i:04d}.png"))
    print(f"pins shown: {len(pins)} · cities counted: {n_cities} · countries: {n_countries}")


if __name__ == "__main__":
    main()
