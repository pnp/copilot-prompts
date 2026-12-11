#!/usr/bin/env python3
"""Display format for every count shown in the public outputs (video, carousel, LinkedIn post, headline
counters such as people reached, views or sessions).

Rule (the ONLY rounding the skill does, and only for display):
- n >= 100: round UP to the next hundred (an exact multiple of 100 stays as it is), thousands separator,
  trailing "+".  535 -> "600+", 1,234 -> "1,300+", 500 -> "500+", 15,001 -> "15,100+".
- n < 100: the exact number, no rounding and no "+" (7 cities -> "7"); only when the value is a floor
  (partially known total) a "+" is added (45 known, more unknown -> "45+").
- 0 / None: never displayed (a category with no evidence is left out).
The sourced data summary keeps the exact, unrounded values (see exact()).

Usage: python number_format.py 535 1234 500 7   -> prints each value's display form
"""
import re
import sys

ROUND_FROM = 100  # counts at or above this are shown rounded up to the next hundred with "+"


def display_count(n, floor=False):
    """Public display string for a count. Raises on negatives; returns '' for None."""
    if n is None:
        return ""
    n = int(n)
    if n < 0:
        raise ValueError(f"negative count: {n}")
    if n < ROUND_FROM:
        return f"{n}+" if floor else f"{n}"
    up = -(-n // 100) * 100  # ceiling to the next multiple of 100 (exact multiples stay)
    return f"{up:,}+"


def display_value(n, floor=False):
    """Integer the count-up animation ends on (the rounded value for n >= 100, else n)."""
    n = int(n)
    return n if n < ROUND_FROM else -(-n // 100) * 100


def exact(n, floor=False):
    """Exact value for the sourced data summary: thousands separator, '+' only for floors."""
    return f"{int(n):,}+" if floor else f"{int(n):,}"


# a "<number>+" token in public text: 1,300+ or 1300+ or 45+
_PLUS_TOKEN = re.compile(r"(?<![\d.,])(\d{1,3}(?:,\d{3})+|\d+)\+")


def bad_plus_tokens(text):
    """Number tokens in public text that break the display rule (e.g. '535+', '1234+', '1,234+')."""
    bad = []
    for m in _PLUS_TOKEN.finditer(text or ""):
        raw = m.group(1)
        v = int(raw.replace(",", ""))
        if v >= ROUND_FROM and (v % 100 or ("," not in raw and v >= 1000)):
            bad.append(m.group(0))
    return bad


if __name__ == "__main__":
    for x in sys.argv[1:]:
        print(f"{x} -> {display_count(int(x.replace(',', '')))}")
