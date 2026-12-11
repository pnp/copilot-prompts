# activities.json schema

One entry per **de-duplicated** activity. Input to `scripts/compute_totals.py`.

```json
{
  "year": 2026,
  "home_city": "Milan",
  "activities": [
    {
      "id": "build-2026-session-1",
      "category": "conference_sessions",
      "title": "Building Copilot agents with ...",
      "date": "2026-05-19",
      "event": "Microsoft Build 2026",
      "event_public": true,
      "event_flagship": true,
      "role": "speaker",
      "mode": "in_person",
      "channel": "conference_session",
      "audience": 350,
      "audience_is_floor": false,
      "sensitivity": "General",
      "city": "Seattle",
      "country": "USA",
      "lat": 47.61,
      "lon": -122.33,
      "city_source": "agenda",
      "included_as": "named",
      "sources": ["Email 'Your session attendance' 2026-05-22", "Teams chat with event PM"]
    }
  ],
  "trips": [
    {
      "id": "trip-sea-may",
      "source_type": "flight",
      "airport": "SEA",
      "city": "Seattle",
      "country": "USA",
      "start_date": "2026-05-17",
      "end_date": "2026-05-17",
      "start_month": "2026-05",
      "end_month": "2026-05",
      "status": "confirmed",
      "matched_activity_id": "build-2026-session-1",
      "private": {"confirmation_code": "ABC123", "flight_numbers": ["XX 123"]},
      "sources": ["Email 'Your e-ticket' 2026-03-02", "Calendar 'Flight to Seattle'"]
    }
  ]
}
```

- `category`: one of `community_demos`, `community_calls_hosted`, `conference_sessions`, `conference_labs`,
  `community_events`, `mvp_activities`, `youtube_videos`, `reactor_series`. Each activity has exactly one
  category: an MVP-specific activity (MVP call, MVP Summit session, PGI, MVP meetup/webinar) is `mvp_activities`,
  never also a community call, demo or conference session.
  (People met in person / online are **derived** from `mode` + `audience`; do not add them as activities.)
- `mode`: `in_person` or `online`.
- `channel`: free label for the per-channel breakdown (e.g. `conference_session`, `breakout_session`, `lab`,
  `meetup`, `community_call`, `community_demo`, `livestream`, `youtube`, `reactor`; for MVP activities
  `mvp_call`, `mvp_summit`, `mvp_session`, `mvp_pgi`, `mvp_meetup`, `mvp_webinar`).
- `audience`: integer from a real source, or `null` if unknown (activity still counts, audience total becomes a floor).
- `audience_is_floor`: true when the source gives only a lower bound.
- `duplicate_of`: optional id — the activity is then ignored for counts and audience (it is the same activity).
- `sources`: at least one concrete source per activity.
- `city`, `country`: required for every **in-person** activity (the city where the content was delivered;
  not travel stops). `lat`/`lon` optional — `render_world_map.py` falls back to `references/city_coords.json`;
  add coordinates from a public source for cities not in that list.
- `city_source`: `agenda` / `venue` when the city comes from the event agenda, invite or venue (needed to pin a
  city that has no flight/hotel booking, e.g. reached by train or car); a matched booking backs it otherwise.
- `sensitivity`: the source's label/classification (`Public`, `General`, `Confidential`, `Highly Confidential`,
  `Internal`, `NDA`, `Private meeting`, ...) or `Unknown` (treated as sensitive). MVP Summit and PGI items are
  `NDA` unless the source shows they are public.
- `included_as`: `named` (only for Public/General or clearly public sources), `aggregate` (counts toward totals,
  never named) or `excluded` (not counted, not shown). Missing → `aggregate` when sensitivity is not
  Public/General, else `named`. Keep the `title` of a sensitive item out of every public output.

## YouTube fields (on `youtube_videos` activities)

- `video_id`: the 11-character YouTube id (or give `video_url`; the id is parsed from `v=`, `youtu.be/`, `/shorts/`,
  `/live/`). Required: `compute_totals.py` de-duplicates videos by it, so a video found both as the user's own and
  by the last-name description search counts once.
- `match`: how it was found — `"presenter"` (user is presenter/publisher/author), `"description_last_name"` (the
  video description contains the profile last name) or both as a list.
- `published`: publish date (must be inside the window). `audience`: the video's view count from its page;
  `views_source`: URL + date read. `mode: "online"`, `channel: "youtube"`.
- Derived `youtube` block: `videos`, `views`, `views_floor`, `videos_display`, `views_display`, `by_match`
  (`presenter` / `description_last_name` / `both`), `duplicates_merged`.

## Display fields (derived)

`compute_totals.py` adds display strings for public outputs (`scripts/number_format.py`: ≥ 100 rounded UP to the
next hundred + "+", under 100 exact): `count_display` / `audience_display` per category, `audience_display` for
people met in person/online, `people_reached_display` (exact value in `people_reached_total` /
`people_reached_exact`), `total_activities_display`, `cities_total_display`, `countries_total_display`.
The summary table keeps the exact values.

## Event fields (on conference/community-event activities)

- `event`: the **official event name + edition** exactly as on the public site/agenda (e.g. `ESPC 2026`,
  `Microsoft Build 2026`; city optional, e.g. `Global Azure 2026 Milan`). The same event must be spelled
  identically on every activity — `compute_totals.py` groups by it and warns on spelling variants or a missing year.
- `event_public`: `true` only with a published agenda or public announcement; missing/false → the event is never named.
- `event_flagship`: `true` for flagship conferences (ranked first).
- Derived by `compute_totals.py --events-out events.json`: one record per event — `name`, `months`, `city`,
  `country`, `roles`, `contributions`, `audience`, `audience_floor`, `flagship`, `public`, `sensitivity`,
  `included_as` (`named` only if public AND at least one Public/General activity there, else `aggregate`), `rank`
  (flagship → audience → contributions → name), plus `top_events` (top named events, default 10, `--top-events N`).
  Events come from `conference_sessions`, `conference_labs`, `community_events` and `mvp_activities`
  (e.g. `Microsoft MVP Summit 2026` — named only when public and at least one Public/General activity there).

## Trip records (`trips`, from flight and hotel bookings in calendar + mailbox)

- `id`: any unique id. `source_type`: `flight` or `hotel` (in-person activities without a booking set
  `city_source: "agenda"` or `"venue"` on the activity instead).
- `city`, `country`: the **hotel city**, or the flight's **final destination** (never a connecting/layover airport).
  Or give `airport` (IATA) and the city is taken from `references/airports.json`.
- `start_date` / `end_date`: used **only** for de-duplication and matching inside the working file; never written to
  any output. `start_month` / `end_month` (`YYYY-MM`) are derived when missing and are what the summary shows.
- `status`: `confirmed` (default), `cancelled` or `refunded` (dropped), `rebooked` (kept; duplicates merge).
- `matched_activity_id`: optional id of the in-person community activity this trip was for; otherwise
  `compute_totals.py` matches by city (incl. the airport's served cities) and dates ±2 days.
- `duplicate_of`: optional id of the trip this booking repeats (reminder, re-sent confirmation).
- `private`: booking details needed only for de-duplication (`confirmation_code`/`pnr`, `flight_numbers`,
  `hotel_name`, ...). **Never** put them at top level and never copy them into any output. `--private-terms-out`
  writes them to a scratch file that `check_outputs.py --private-terms` uses to prove no output leaks them.
- `home_city` (top level): the profile office location; trips there are excluded unless matched to a community activity.
- Output (`--trips-out trips.json`, summary table): `city`, `country`, `start_month`, `end_month`, `source_type`,
  `matched_activity_ids`, `status` = `matched` | `unmatched_excluded` (travel without a matched community
  activity — confirm with the user) | `home_excluded` | `cancelled_excluded`.
- Cities (`--cities-out cities.json`) gain `source` (`flight` / `hotel` / `agenda`, joined with `+`) and
  `matched_activity_ids`. A city is pinned (`included_as: named`) only when it has a source AND a Public/General
  community activity; a city with no booking and no agenda source is counted only.
