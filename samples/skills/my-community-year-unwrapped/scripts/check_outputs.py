#!/usr/bin/env python3
"""Check the unwrapped deliverables against the spec.

Usage: python check_outputs.py --video V.mp4 --carousel-dir DIR --post post.txt --total N --audio yes|no
       [--cities-json cities.json --expected-cities N]
       [--events-json events.json --shown-events shown_events.json] [--summary Unwrapped_Data_Summary.md]
       [--private-terms booking_terms.json] [--text FILE ...]
Checks: video 1080x1920, 30 fps, H.264, 60 s (+/-0.1); audio: with --audio yes an AAC track of 60 s
(+/-0.15), with --audio no NO audio track; carousel PNGs 1080x1350 (or 1080x1080) and a PDF present;
post < 1300 chars and contains the people-reached total in its display form (number_format.display_count:
>= 100 rounded UP to the next hundred + "+", e.g. 535 -> "600+"; < 100 exact) and no raw "N+" count
such as "535+" or "1234+" appears in the post or any --text file; every pinned city is backed by a booking or an
event agenda AND matched to a community activity; every event name shown (video/carousel badges, post) is a
named/public event from events.json, spelled exactly as there, and no non-named event appears; the post names
at least one top event; no booking details (confirmation codes/PNRs, flight numbers, hotel names, prices,
seats, loyalty numbers) appear in the post, the summary, the shown-events list or any --text file.
"""
import argparse
import glob
import json
import os
import re
import shutil
import subprocess  # nosec B404 - only runs ffprobe, resolved to an absolute path, with fixed list args (no shell)
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from number_format import bad_plus_tokens, display_count  # noqa: E402

_FFPROBE = None


def ffprobe_path():
    """Absolute path of ffprobe, resolved once (on first use); exit with a clear message if it is missing."""
    global _FFPROBE
    if _FFPROBE is None:
        found = shutil.which("ffprobe")
        if not found:
            sys.exit("check_outputs: ffprobe was not found on PATH; install ffmpeg (which provides ffprobe) "
                     "to check the video and audio.")
        _FFPROBE = os.path.abspath(found)
    return _FFPROBE


def run_ffprobe(args, path):
    """Run ffprobe by absolute path with fixed arguments plus the file path; shell=False, no string command."""
    cmd = [ffprobe_path(), *args, os.path.abspath(path)]
    return subprocess.run(cmd, shell=False, capture_output=True, text=True, check=True).stdout  # nosec B603


def check_video(path):
    out = run_ffprobe(["-v", "error", "-select_streams", "v:0", "-show_entries",
                       "stream=codec_name,width,height,r_frame_rate:format=duration", "-of", "json"], path)
    info = json.loads(out)
    s = info["streams"][0]
    num, den = s["r_frame_rate"].split("/")
    fps = float(num) / float(den)
    dur = float(info["format"]["duration"])
    return [
        ("codec h264", s["codec_name"] == "h264", s["codec_name"]),
        ("size 1080x1920", (s["width"], s["height"]) == (1080, 1920), f"{s['width']}x{s['height']}"),
        ("30 fps", abs(fps - 30) < 0.01, f"{fps:.2f}"),
        ("duration 60 s", abs(dur - 60) <= 0.1, f"{dur:.2f}"),
    ]


def check_audio(path, enabled):
    out = run_ffprobe(["-v", "error", "-select_streams", "a", "-show_entries",
                       "stream=codec_name,duration", "-of", "json"], path)
    streams = json.loads(out).get("streams", [])
    if not enabled:
        return [("no audio track (soundtrack disabled)", not streams, f"{len(streams)} audio stream(s)")]
    if not streams:
        return [("audio track present (soundtrack enabled)", False, "none")]
    s = streams[0]
    dur = float(s.get("duration") or 0)
    return [
        ("audio track present (soundtrack enabled)", True, s["codec_name"]),
        ("audio codec AAC", s["codec_name"] == "aac", s["codec_name"]),
        ("audio duration 60 s", abs(dur - 60) <= 0.15, f"{dur:.2f}"),
    ]


def check_carousel(d):
    pngs = sorted(glob.glob(os.path.join(d, "*.png")))
    pdfs = glob.glob(os.path.join(d, "*.pdf")) + glob.glob(os.path.join(os.path.dirname(d.rstrip("/")), "*.pdf"))
    bad = [p for p in pngs if Image.open(p).size not in ((1080, 1350), (1080, 1080))]
    return [
        ("carousel 8-15 slides", 8 <= len(pngs) <= 15, str(len(pngs))),
        ("slide sizes", not bad, ", ".join(os.path.basename(b) for b in bad) or "ok"),
        ("carousel PDF present", bool(pdfs), pdfs[0] if pdfs else "missing"),
    ]


def check_cities(path, expected):
    d = json.load(open(path, encoding="utf-8"))
    cities = d.get("cities", [])
    total = d.get("cities_total", 0)
    bad = [c.get("city") for c in cities if c.get("included_as") not in ("named", "aggregate", "excluded")]
    rows = [("cities: valid included_as on every city", not bad, ", ".join(map(str, bad)) or "ok"),
            ("cities: counted total = non-excluded cities",
             total == len([c for c in cities if c.get("included_as") != "excluded"]), str(total))]
    unbacked = [c.get("city") for c in cities if c.get("included_as") == "named"
                and (not c.get("source") or not c.get("matched_activity_ids"))]
    rows.append(("cities: every pin backed by booking/agenda AND matched to a community activity",
                 not unbacked, ", ".join(map(str, unbacked)) or "ok"))
    leaked = [c.get("city") for c in cities if any(k in c for k in BOOKING_KEYS)]
    rows.append(("cities: no booking fields in cities.json", not leaked, ", ".join(map(str, leaked)) or "ok"))
    if expected is not None:
        rows.append(("cities: map count equals summary table", total == expected, f"{total} vs {expected}"))
    return rows


BOOKING_KEYS = ("confirmation_code", "pnr", "flight_number", "flight_numbers", "hotel_name", "address", "seat",
                "price", "loyalty_number", "ticket_number", "private", "start_date", "end_date")
BOOKING_PATTERNS = [
    (r"\b(PNR|record locator|confirmation (code|number|no\.?)|booking (ref|reference|code|number))\b", "booking reference wording"),
    (r"\b(e-?ticket|ticket number|seat \d{1,2}[A-K]\b|frequent flyer|loyalty (no|number))", "ticket/seat/loyalty detail"),
    (r"(€|\$|£|\bEUR\b|\bUSD\b|\bGBP\b)\s?\d", "price"),
    (r"\bflight\s+[A-Z0-9]{2}\s?\d{1,4}\b", "flight number"),
]


def read(path):
    return open(path, encoding="utf-8").read() if path and os.path.exists(path) else ""


def check_privacy(texts, terms_path):
    terms = json.load(open(terms_path, encoding="utf-8")) if terms_path else []
    rows = []
    for name, text in texts.items():
        hits = [t for t in terms if len(str(t)) >= 3 and str(t).lower() in text.lower()]
        hits += [label for pat, label in BOOKING_PATTERNS if re.search(pat, text, re.I)]
        rows.append((f"privacy: no booking details in {name}", not hits, ", ".join(sorted(set(hits))) or "ok"))
    return rows


def check_events(events_path, shown_path, post_text, other_texts):
    d = json.load(open(events_path, encoding="utf-8"))
    events = d.get("events", [])
    named = {e["name"] for e in events if e.get("included_as") == "named" and e.get("public")}
    hidden = [e["name"] for e in events if e["name"] not in named]
    top = d.get("top_events", [])
    rows = [("events: top events are all named/public", all(t in named for t in top),
             ", ".join(t for t in top if t not in named) or "ok")]
    if shown_path:
        shown = json.load(open(shown_path, encoding="utf-8"))
        shown = shown.get("events", shown) if isinstance(shown, dict) else shown
        bad = [s for s in shown if s not in named]
        rows.append(("events: every shown event is named/public and spelled exactly as in the table",
                     not bad, ", ".join(bad) or f"{len(shown)} ok"))
    texts = dict(other_texts, post=post_text)
    for name, text in texts.items():
        if not text:
            continue
        leak = [h for h in hidden if len(h) >= 4 and h.lower() in text.lower()]
        rows.append((f"events: no non-named event in {name}", not leak, f"{len(leak)} found" if leak else "ok"))
    if post_text and top:
        hit = [t for t in top[:5] if t in post_text]
        rows.append(("events: post names at least one top event (exact spelling)", bool(hit),
                     ", ".join(hit) or "none of " + ", ".join(top[:5])))
    return rows


def check_post(path, total, floor=False):
    """--total is the EXACT grand total from compute_totals.py; the post must show its display form."""
    text = open(path, encoding="utf-8").read()
    shown = display_count(total, floor)
    bad = bad_plus_tokens(text)
    return [
        ("post < 1300 chars", len(text) < 1300, str(len(text))),
        ("post has people-reached total in display form", shown in text, f"{total:,} -> {shown}"),
        ("post: counts use the rounded 'N00+' display style", not bad, ", ".join(bad) or "ok"),
        ("post has hashtags", "#" in text, ""),
    ]


def check_number_style(texts):
    rows = []
    for name, text in texts.items():
        bad = bad_plus_tokens(text)
        rows.append((f"numbers: display style in {name}", not bad, ", ".join(bad) or "ok"))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video")
    ap.add_argument("--carousel-dir")
    ap.add_argument("--post")
    ap.add_argument("--total", type=int, help="EXACT people-reached grand total (people_reached_total)")
    ap.add_argument("--total-is-floor", action="store_true", help="the grand total is a floor")
    ap.add_argument("--cities-json", help="cities.json written by compute_totals.py --cities-out")
    ap.add_argument("--expected-cities", type=int, help="unique in-person cities in the summary table")
    ap.add_argument("--audio", choices=["yes", "no"], help="was the soundtrack enabled by the user?")
    ap.add_argument("--events-json", help="events.json written by compute_totals.py --events-out")
    ap.add_argument("--shown-events", help="JSON list of the event names rendered in the video/carousel")
    ap.add_argument("--summary", help="Unwrapped_Data_Summary.md")
    ap.add_argument("--private-terms", help="booking_terms.json from compute_totals.py --private-terms-out")
    ap.add_argument("--text", nargs="*", default=[], help="other text deliverables to scan")
    a = ap.parse_args()
    rows = []
    if a.video:
        rows += check_video(a.video)
        if a.audio:
            rows += check_audio(a.video, a.audio == "yes")
    if a.carousel_dir:
        rows += check_carousel(a.carousel_dir)
    if a.post and a.total is not None:
        rows += check_post(a.post, a.total, a.total_is_floor)
    if a.cities_json:
        rows += check_cities(a.cities_json, a.expected_cities)
    texts = {}
    if a.post:
        texts["post"] = read(a.post)
    if a.summary:
        texts["summary"] = read(a.summary)
    if a.shown_events:
        texts["shown events"] = read(a.shown_events)
    for t in a.text:
        texts[os.path.basename(t)] = read(t)
    if a.text:  # public text files (slide/scene text); the summary keeps exact values and is not checked here
        rows += check_number_style({os.path.basename(t): read(t) for t in a.text})
    if texts:
        rows += check_privacy(texts, a.private_terms)
    if a.events_json:
        rows += check_events(a.events_json, a.shown_events, texts.get("post", ""),
                             {k: v for k, v in texts.items() if k != "post"})
    ok = True
    for name, passed, detail in rows:
        ok &= passed
        print(f"{'PASS' if passed else 'FAIL'}  {name}  ({detail})")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
