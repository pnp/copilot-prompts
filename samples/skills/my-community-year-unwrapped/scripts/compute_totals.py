#!/usr/bin/env python3
"""Compute de-duplicated counts, audiences, the people-reached grand total, the World tour cities
(backed by travel bookings or event agendas) and the ranked list of main events contributed to.
Categories include MVP community activities (`mvp_activities`: MVP calls, MVP Summit sessions, PGIs, MVP
meetups/webinars); each activity belongs to exactly one category, so nothing is counted twice.

Usage:
  python compute_totals.py activities.json [--json] [--cities-out cities.json] [--events-out events.json]
                           [--trips-out trips.json] [--private-terms-out booking_terms.json] [--top-events 10]
Schema: references/data-schema.md. Numbers come only from the input; nothing is estimated.
Sensitivity: `included_as` = named | aggregate | excluded. Excluded items are not counted; aggregate items
count toward totals but are never listed by title. Unknown/non-public labels default to aggregate.
Trips: flight/hotel bookings are de-duplicated (one trip per confirmation code / city + overlapping dates),
cancelled/refunded bookings and the home city are dropped, and each trip is matched to an in-person community
activity in the same city and dates. Only matched cities can be pinned. Booking details (codes, flight numbers,
hotel names, prices, exact dates) are NEVER written to any output file of this script.
Display: every public count gets a `*_display` string from scripts/number_format.py (>= 100 rounded UP to the
next hundred + "+", e.g. 535 -> "600+"; < 100 exact, e.g. 7 -> "7"). The summary table keeps the exact values.
YouTube: `youtube_videos` items are de-duplicated by `video_id` (a video found both as the user's own and by
the last-name description search counts once); the `youtube` block gives the video count and total views,
split by how each video was found (`match`: presenter / description_last_name / both).
"""
import json
import os
import re
import sys
from collections import OrderedDict
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from number_format import display_count  # noqa: E402  (public display rule; summary stays exact)

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "references")

CATEGORY_ORDER = [
    ("conference_sessions", "Conference sessions"),
    ("conference_labs", "Labs delivered or proctored"),
    ("community_events", "In-person community events & meetups"),
    ("community_demos", "Community demos"),
    ("community_calls_hosted", "Community calls hosted"),
    ("mvp_activities", "MVP community activities"),
    ("youtube_videos", "YouTube videos"),
    ("reactor_series", "Reactor video series"),
]
EVENT_CATEGORIES = {"conference_sessions", "conference_labs", "community_events", "mvp_activities"}
PUBLIC_LABELS = {"public", "general"}
INACTIVE_STATUS = {"cancelled", "canceled", "refunded", "voided", "void"}
TRIP_SOURCES = {"flight", "hotel"}
AGENDA_SOURCES = {"agenda", "venue", "event_agenda", "event"}
MATCH_SLACK_DAYS = 2  # a trip matches an activity held up to 2 days outside the stay/flight dates
PRIVATE_KEYS = ("confirmation_code", "pnr", "flight_numbers", "flight_number", "hotel_name", "address",
                "seat", "price", "loyalty_number", "ticket_number")


def inclusion(a):
    inc = (a.get("included_as") or "").lower()
    label = (a.get("sensitivity") or "unknown").strip().lower()
    if inc not in ("named", "aggregate", "excluded"):
        inc = "named" if label in PUBLIC_LABELS else "aggregate"
    if inc == "named" and label not in PUBLIC_LABELS:
        inc = "aggregate"  # only Public/General may be named; unknown = sensitive
    return inc


def fmt(n, floor):
    return f"{n:,}+" if floor else f"{n:,}"


YT_ID = re.compile(r"(?:v=|youtu\.be/|/shorts/|/live/|/embed/)([A-Za-z0-9_-]{11})")


def youtube_id(a):
    """The 11-character YouTube video id from `video_id` or `video_url`."""
    if a.get("video_id"):
        return str(a["video_id"]).strip()
    m = YT_ID.search(a.get("video_url") or "")
    return m.group(1) if m else None


def match_list(a):
    m = a.get("match") or []
    return [m] if isinstance(m, str) else list(m)


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def pdate(s):
    try:
        return date.fromisoformat(str(s)[:10]) if s else None
    except ValueError:
        return None


def month(d):
    return d.strftime("%Y-%m") if d else None


def load_airports():
    p = os.path.join(REF, "airports.json")
    if not os.path.exists(p):
        return {}
    return json.load(open(p, encoding="utf-8")).get("airports", {})


def city_aliases(city, airports):
    """Names that count as the same place (city + cities its airports also serve)."""
    names = {norm(city)}
    for ap in airports.values():
        if norm(ap["city"]) == norm(city):
            names |= {norm(x) for x in ap.get("also_serves", [])}
    return names


def resolve_trip_city(t, airports):
    if t.get("city"):
        return t["city"].strip(), (t.get("country") or "").strip()
    code = (t.get("airport") or t.get("to_airport") or "").strip().upper()
    ap = airports.get(code)
    if ap:
        return ap["city"], ap["country"]
    return None, None


def dedupe_trips(raw, airports, home, warnings, private_terms):
    trips, dup, dropped = [], 0, []
    by_code = {}
    for t in raw:
        priv = t.get("private") or {}
        for k in PRIVATE_KEYS:
            v = priv.get(k) if k in priv else t.get(k)
            if k in t:
                warnings.append(f"trip {t.get('id')}: booking detail '{k}' must sit under 'private', never at top level")
            for x in (v if isinstance(v, list) else [v]):
                if x not in (None, "") and not isinstance(x, (int, float)):
                    private_terms.add(str(x))
        if t.get("duplicate_of"):
            dup += 1
            continue
        status = (t.get("status") or "confirmed").lower()
        city, country = resolve_trip_city(t, airports)
        src = (t.get("source_type") or "").lower()
        if src not in TRIP_SOURCES:
            warnings.append(f"trip {t.get('id')}: source_type must be flight or hotel (got '{src}')")
        if not city:
            warnings.append(f"trip {t.get('id')}: no destination city (add city/country or a known airport)")
            continue
        start, end = pdate(t.get("start_date")), pdate(t.get("end_date") or t.get("start_date"))
        rec = {"id": t.get("id"), "city": city, "country": country, "start": start, "end": end,
               "start_month": t.get("start_month") or month(start), "end_month": t.get("end_month") or month(end),
               "source_types": {src} if src else set(), "sources": list(t.get("sources", [])),
               "matched_activity_ids": list(filter(None, [t.get("matched_activity_id")])), "_status_in": status}
        if status in INACTIVE_STATUS:
            rec["status"] = "cancelled_excluded"
            dropped.append(rec)
            continue
        code = str(priv.get("confirmation_code") or priv.get("pnr") or "").strip().upper()
        merged = None
        if code and code in by_code:
            merged = by_code[code]
        else:
            for o in trips:  # same city + overlapping dates (or same month without dates) = same trip
                if city_aliases(o["city"], airports) & city_aliases(city, airports):
                    if o["start"] and start:
                        if start <= (o["end"] or o["start"]) + timedelta(days=1) and \
                                (end or start) >= o["start"] - timedelta(days=1):
                            merged = o
                            break
                    elif o["start_month"] and o["start_month"] == rec["start_month"]:
                        merged = o
                        break
        if merged:
            dup += 1
            merged["source_types"] |= rec["source_types"]
            merged["sources"] += rec["sources"]
            merged["matched_activity_ids"] += rec["matched_activity_ids"]
            if start and (not merged["start"] or start < merged["start"]):
                merged["start"], merged["start_month"] = start, month(start)
            if end and (not merged["end"] or end > merged["end"]):
                merged["end"], merged["end_month"] = end, month(end)
            if code:
                by_code[code] = merged
            continue
        if code:
            by_code[code] = rec
        trips.append(rec)
    if home:
        for t in trips:
            if norm(t["city"]) in city_aliases(home, airports):
                t["_home"] = True
    return trips, dropped, dup


def match_trips(trips, acts, airports):
    in_person = [a for a in acts if a.get("mode") == "in_person" and a.get("city")]
    for t in trips:
        names = city_aliases(t["city"], airports)
        ids = set(t["matched_activity_ids"])
        for a in in_person:
            if norm(a["city"]) not in names and not (city_aliases(a["city"], airports) & {norm(t["city"])}):
                continue
            d = pdate(a.get("date"))
            if t["start"] and d:
                lo = t["start"] - timedelta(days=MATCH_SLACK_DAYS)
                hi = (t["end"] or t["start"]) + timedelta(days=MATCH_SLACK_DAYS)
                if lo <= d <= hi:
                    ids.add(a.get("id"))
            elif d and t["start_month"] and month(d) in {t["start_month"], t["end_month"]}:
                ids.add(a.get("id"))
        valid = {a.get("id") for a in acts}
        t["matched_activity_ids"] = sorted(i for i in ids if i in valid)
        if t["matched_activity_ids"]:
            t["status"] = "matched"
        elif t.get("_home"):
            t["status"] = "home_excluded"
        else:
            t["status"] = "unmatched_excluded"  # travel without a community activity: user confirms
    return trips


def public_trip(t):
    """Trip record safe for output: city, country, months, source, match, status. No booking details."""
    return {"id": t.get("id"), "city": t["city"], "country": t["country"], "start_month": t["start_month"],
            "end_month": t["end_month"], "source_type": "+".join(sorted(t["source_types"])) or "unknown",
            "matched_activity_ids": t["matched_activity_ids"], "status": t["status"]}


def build_events(acts, top_n):
    ev = OrderedDict()
    for a in acts:
        if a.get("category") not in EVENT_CATEGORIES or not a.get("event"):
            continue
        key = norm(a["event"])
        e = ev.setdefault(key, {"name": a["event"].strip(), "spellings": set(), "months": set(), "cities": set(),
                                "countries": set(), "roles": set(), "contributions": 0, "audience": 0,
                                "audience_floor": False, "flagship": False, "public_flags": [], "labels": set(),
                                "named_activities": 0, "activity_ids": [], "modes": set()})
        e["spellings"].add(a["event"].strip())
        d = pdate(a.get("date"))
        if d:
            e["months"].add(month(d))
        if a.get("city"):
            e["cities"].add(a["city"].strip())
        if a.get("country"):
            e["countries"].add(a["country"].strip())
        if a.get("role"):
            e["roles"].add(a["role"])
        e["modes"].add(a.get("mode") or "unknown")
        e["contributions"] += 1
        e["activity_ids"].append(a.get("id"))
        if a.get("audience") is not None:
            e["audience"] += int(a["audience"])
        if a.get("audience") is None or a.get("audience_is_floor"):
            e["audience_floor"] = True
        e["flagship"] |= bool(a.get("event_flagship"))
        e["public_flags"].append(a.get("event_public") is True)
        e["labels"].add(a.get("sensitivity") or "Unknown")
        if a["_inc"] == "named":
            e["named_activities"] += 1
    events, warnings = [], []
    for e in ev.values():
        public = all(e.pop("public_flags"))
        named = public and e.pop("named_activities") > 0
        if len(e["spellings"]) > 1:
            warnings.append(f"event spelled differently across activities: {sorted(e['spellings'])} "
                            f"- use one official name + edition")
        if not re.search(r"\b(19|20)\d{2}\b", e["name"]):
            warnings.append(f"event name without edition/year: '{e['name']}' - use the official name + edition")
        events.append({
            "name": e["name"], "months": sorted(e["months"]), "city": ", ".join(sorted(e["cities"])),
            "country": ", ".join(sorted(e["countries"])), "roles": sorted(e["roles"]),
            "contributions": e["contributions"], "audience": e["audience"], "audience_floor": e["audience_floor"],
            "flagship": e["flagship"], "public": public, "sensitivity": ", ".join(sorted(e["labels"])),
            "included_as": "named" if named else "aggregate", "activity_ids": e["activity_ids"],
            "online_only": e["modes"] == {"online"}})
    # significance with code: flagship first, then total audience, then number of contributions, then name
    events.sort(key=lambda x: (not x["flagship"], -x["audience"], -x["contributions"], x["name"].lower()))
    for i, e in enumerate(events, 1):
        e["rank"] = i
    top = [e["name"] for e in events if e["included_as"] == "named"][:top_n]
    return events, top, warnings


def arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    with open(sys.argv[1], encoding="utf-8") as fh:
        data = json.load(fh)
    warnings = []
    airports = load_airports()
    seen = set()
    acts = []
    excluded = []
    seen_videos = {}
    yt_dupes = []
    for a in data.get("activities", []):
        if a.get("duplicate_of") or a.get("id") in seen:
            continue
        seen.add(a.get("id"))
        if a.get("category") == "youtube_videos":
            vid = youtube_id(a)
            if not vid:
                warnings.append(f"YouTube activity without video_id/video_url (cannot de-duplicate): {a.get('id')}")
            elif vid in seen_videos:  # same video found twice (e.g. as presenter AND by last name): count once
                first = seen_videos[vid]
                first["match"] = sorted(set(match_list(first)) | set(match_list(a)))
                if first.get("audience") is None and a.get("audience") is not None:
                    first["audience"] = a["audience"]
                elif a.get("audience") is not None and int(a["audience"]) > int(first["audience"]):
                    first["audience"] = a["audience"]  # same video: keep the latest (highest) view count
                yt_dupes.append(a.get("id"))
                continue
            else:
                seen_videos[vid] = a
        a["_inc"] = inclusion(a)
        if a["_inc"] == "excluded":
            excluded.append(a.get("id"))
            continue
        acts.append(a)
    named = [a.get("id") for a in acts if a["_inc"] == "named"]
    aggregate_only = [a.get("id") for a in acts if a["_inc"] == "aggregate"]

    cats = OrderedDict()
    for key, label in CATEGORY_ORDER:
        items = [a for a in acts if a.get("category") == key]
        if not items:
            continue
        aud = sum(int(a["audience"]) for a in items if a.get("audience") is not None)
        floor = any(a.get("audience") is None or a.get("audience_is_floor") for a in items)
        cats[key] = {"label": label, "count": len(items), "audience": aud, "audience_floor": floor,
                     "count_display": display_count(len(items)), "audience_display": display_count(aud, floor)}
    omitted = [label for key, label in CATEGORY_ORDER if key not in cats]
    known = {key for key, _ in CATEGORY_ORDER}
    warnings += [f"activity with unknown category (not in any category row): {a.get('id')} ({a.get('category')})"
                 for a in acts if a.get("category") not in known]

    def mode_total(mode):
        items = [a for a in acts if a.get("mode") == mode]
        aud = sum(int(a["audience"]) for a in items if a.get("audience") is not None)
        floor = any(a.get("audience") is None or a.get("audience_is_floor") for a in items)
        return {"audience": aud, "audience_floor": floor, "activities": len(items),
                "audience_display": display_count(aud, floor)}

    in_person = mode_total("in_person")
    online = mode_total("online")

    channels = OrderedDict()
    for a in acts:
        ch = a.get("channel") or a.get("category")
        c = channels.setdefault(ch, {"activities": 0, "audience": 0, "audience_floor": False})
        c["activities"] += 1
        if a.get("audience") is not None:
            c["audience"] += int(a["audience"])
        if a.get("audience") is None or a.get("audience_is_floor"):
            c["audience_floor"] = True

    # travel bookings (flights + hotels) -> de-duplicated trips matched to in-person community activities
    private_terms = set()
    trips, dropped_trips, dup_trips = dedupe_trips(data.get("trips", []), airports, data.get("home_city"),
                                                  warnings, private_terms)
    trips = match_trips(trips, acts, airports)
    trip_by_act = {}
    for t in trips:
        if t["status"] == "matched":
            for i in t["matched_activity_ids"]:
                trip_by_act.setdefault(i, set()).update(t["source_types"])

    # unique in-person delivery cities (in-person activities with a city; excluded items already dropped)
    city_map = OrderedDict()
    for a in sorted(acts, key=lambda x: x.get("date") or ""):
        if a.get("mode") != "in_person" or not a.get("city"):
            continue
        key = (a["city"].strip().lower(), (a.get("country") or "").strip().lower())
        c = city_map.setdefault(key, {"city": a["city"].strip(), "country": (a.get("country") or "").strip(),
                                      "first_date": a.get("date"), "activities": 0, "activity_ids": [],
                                      "named_activities": 0, "_src": set()})
        c["activities"] += 1
        c["activity_ids"].append(a.get("id"))
        if a["_inc"] == "named":
            c["named_activities"] += 1
        c["_src"] |= trip_by_act.get(a.get("id"), set())
        if (a.get("city_source") or "").lower() in AGENDA_SOURCES:
            c["_src"].add("agenda")
        if a.get("lat") is not None and a.get("lon") is not None:
            c["lat"], c["lon"] = a["lat"], a["lon"]
    cities = []
    for c in city_map.values():
        src = c.pop("_src")
        c["source"] = "+".join(s for s in ("flight", "hotel", "agenda") if s in src)
        c["matched_activity_ids"] = list(c["activity_ids"])  # every city here comes from a community activity
        # a city is pinned only if it is backed by a booking or an event agenda AND has a public/general activity
        if not c["source"]:
            c["included_as"] = "aggregate"
            warnings.append(f"city {c['city']}: not backed by a flight/hotel booking or an event agenda - "
                            f"counted only, no pin (add city_source or the booking)")
        else:
            c["included_as"] = "named" if c["named_activities"] else "aggregate"
        c.pop("named_activities")
        cities.append(c)
    missing_city = [a.get("id") for a in acts if a.get("mode") == "in_person" and not a.get("city")]
    countries = sorted({c["country"].lower() for c in cities if c["country"]})

    events, top_events, ev_warn = build_events(acts, int(arg("--top-events", 10)))
    warnings += ev_warn

    yt_items = [a for a in acts if a.get("category") == "youtube_videos"]
    yt_views = sum(int(a["audience"]) for a in yt_items if a.get("audience") is not None)
    yt_floor = any(a.get("audience") is None or a.get("audience_is_floor") for a in yt_items)

    def yt_kind(a):
        m = set(match_list(a))
        if {"presenter", "description_last_name"} <= m:
            return "both"
        return "description_last_name" if m == {"description_last_name"} else "presenter"

    youtube = {"videos": len(yt_items), "views": yt_views, "views_floor": yt_floor,
               "videos_display": display_count(len(yt_items)), "views_display": display_count(yt_views, yt_floor),
               "by_match": {k: sum(1 for a in yt_items if yt_kind(a) == k)
                            for k in ("presenter", "description_last_name", "both")},
               "duplicates_merged": yt_dupes}
    warnings += [f"YouTube video {a.get('id')}: no view count (audience) - views total is a floor"
                 for a in yt_items if a.get("audience") is None]

    grand = in_person["audience"] + online["audience"]
    grand_floor = in_person["audience_floor"] or online["audience_floor"]
    unmoded = [a.get("id") for a in acts if a.get("mode") not in ("in_person", "online")]
    out_trips = [public_trip(t) for t in trips] + [public_trip(t) for t in dropped_trips]

    result = {
        "categories": cats,
        "omitted_categories": omitted,
        "people_met_in_person": in_person,
        "people_met_online": online,
        "channels": channels,
        "total_activities": len(acts),
        "people_reached_total": grand,
        "people_reached_is_floor": grand_floor,
        "people_reached_exact": fmt(grand, grand_floor),
        "people_reached_display": display_count(grand, grand_floor),
        "total_activities_display": display_count(len(acts)),
        "youtube": youtube,
        "cities": cities,
        "cities_total": len(cities),
        "countries_total": len(countries),
        "cities_total_display": display_count(len(cities)),
        "countries_total_display": display_count(len(countries)),
        "trips": out_trips,
        "trips_duplicates_merged": dup_trips,
        "unmatched_trips": [public_trip(t) for t in trips if t["status"] == "unmatched_excluded"],
        "events": events,
        "top_events": top_events,
        "named_ids": named,
        "aggregate_only_ids": aggregate_only,
        "excluded_ids": excluded,
        "warnings": [f"activity without mode (not in people totals): {i}" for i in unmoded]
        + [f"in-person activity without city (not on the map): {i}" for i in missing_city] + warnings,
    }
    if arg("--cities-out"):
        with open(arg("--cities-out"), "w", encoding="utf-8") as fh:
            json.dump({"year": data.get("year"), "cities": cities, "cities_total": len(cities),
                       "countries_total": len(countries)}, fh, indent=2)
    if arg("--events-out"):
        with open(arg("--events-out"), "w", encoding="utf-8") as fh:
            json.dump({"year": data.get("year"), "events": events, "top_events": top_events}, fh, indent=2)
    if arg("--trips-out"):
        with open(arg("--trips-out"), "w", encoding="utf-8") as fh:
            json.dump({"year": data.get("year"), "trips": out_trips}, fh, indent=2)
    if arg("--private-terms-out"):  # scratch list for check_outputs.py; never deliver this file
        with open(arg("--private-terms-out"), "w", encoding="utf-8") as fh:
            json.dump(sorted(private_terms), fh)
    if "--json" in sys.argv:
        print(json.dumps(result, indent=2, default=list))
        return
    print("| Category | Count (exact) | Audience (exact) | Shown as (count · audience) |\n|---|---:|---:|---|")
    for c in cats.values():
        print(f"| {c['label']} | {c['count']} | {fmt(c['audience'], c['audience_floor'])} | "
              f"{c['count_display']} · {c['audience_display']} |")
    print(f"| People met in person | – | {fmt(in_person['audience'], in_person['audience_floor'])} | "
          f"{in_person['audience_display']} |")
    print(f"| People met online | – | {fmt(online['audience'], online['audience_floor'])} | "
          f"{online['audience_display']} |")
    if yt_items:
        bm = youtube["by_match"]
        print(f"\nYouTube: {youtube['videos']} videos (exact) · {fmt(yt_views, yt_floor)} views (exact) · shown as "
              f"{youtube['videos_display']} videos · {youtube['views_display']} views — found as presenter/author: "
              f"{bm['presenter']}, by last name in description only: {bm['description_last_name']}, both: {bm['both']}"
              f" · duplicates merged: {len(yt_dupes)}")
    print("\n| Channel | Activities | Audience |\n|---|---:|---:|")
    for ch, c in channels.items():
        print(f"| {ch} | {c['activities']} | {fmt(c['audience'], c['audience_floor'])} |")
    named_set = set(named)

    def act_label(ids):  # activity ids are shown only for named (public) activities
        return ", ".join(i if i in named_set else "(not named)" for i in ids) or "—"

    if cities:
        print("\n| City | Country | Activities | Source | Match | Included as |\n|---|---|---:|---|---|---|")
        for c in cities:
            shown = c["included_as"] == "named"
            print(f"| {c['city'] if shown else '(not shown)'} | {c['country']} | {c['activities']} | "
                  f"{c['source'] or 'none'} | {act_label(c['matched_activity_ids']) if shown else 'community activity'} | "
                  f"{'pinned on map' if shown else 'counted only'} |")
        print(f"In-person cities: {len(cities)} · countries: {len(countries)}")
    else:
        print("\nNo in-person cities found: omit the World tour scene and slide.")
    if out_trips:
        print("\n| Trip city | Country | Month(s) | Source | Matched activity | Status |\n|---|---|---|---|---|---|")
        for t in out_trips:
            m = t["start_month"] if t["start_month"] == t["end_month"] else f"{t['start_month']}–{t['end_month']}"
            print(f"| {t['city']} | {t['country']} | {m} | {t['source_type']} | "
                  f"{act_label(t['matched_activity_ids'])} | {t['status']} |")
        print(f"Duplicate confirmations/rebookings merged: {dup_trips}")
        if result["unmatched_trips"]:
            print("Travel without a matched community activity (excluded by default — confirm with the user): "
                  + ", ".join(f"{t['city']} ({t['start_month']})" for t in result["unmatched_trips"]))
    if events:
        print("\n| # | Event | Month(s) | City | Role | Contributions | Audience | Sensitivity | Included as |"
              "\n|---:|---|---|---|---|---:|---:|---|---|")
        for e in events:
            shown = e["included_as"] == "named"
            print(f"| {e['rank']} | {e['name'] if shown else '(not named — sensitive or unannounced event)'} | "
                  f"{', '.join(e['months'])} | {e['city'] if shown else '—'} | {', '.join(e['roles'])} | "
                  f"{e['contributions']} | {fmt(e['audience'], e['audience_floor'])} | {e['sensitivity']} | "
                  f"{'named' if shown else 'aggregate only'} |")
        print("Top events to highlight: " + (", ".join(top_events) or "none named — omit the 'Where I contributed' scene"))
    print(f"\nTotal activities: {len(acts)} (shown as {result['total_activities_display']})")
    print(f"PEOPLE REACHED (grand total, exact): {result['people_reached_exact']} · "
          f"shown in video/carousel/post as: {result['people_reached_display']}")
    if omitted:
        print("Omitted (no evidence): " + ", ".join(omitted))
    print(f"Named (public/general): {len(named)} · aggregate only (sensitive/unknown): {len(aggregate_only)}"
          f" · excluded: {len(excluded)}")
    if aggregate_only:
        print("Aggregate only — never name: " + ", ".join(map(str, aggregate_only)))
    if excluded:
        print("Excluded — confirm with the user: " + ", ".join(map(str, excluded)))
    for w in result["warnings"]:
        print("WARNING: " + w)


if __name__ == "__main__":
    main()
