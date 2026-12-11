---
name: my-community-year-unwrapped
description: |
  Builds a 60-second vertical "year unwrapped with the community" video
  (1080x1920 MP4) from real mail, calendar, Teams and file data: conference sessions, labs,
  meetups, community demos and calls, MVP community activities (MVP calls, MVP Summit, PGIs), YouTube and
  Reactor videos, cities visited, people reached; plus a
  LinkedIn carousel (PNGs + PDF), a suggested LinkedIn post and a sourced data summary table.
  Use when the user asks to "create my community year unwrapped video", "year unwrapped with
  the community", "community unwrapped LinkedIn carousel" or "my year in review with the community".
  Do NOT use for the monthly activity report (use monthly-activity-report), the advocates
  newsletter (use advocates-newsletter) or a single generic image (use image-operations).
metadata:
  category: productivity
  icon: VideoClip
---

# My Community Year Unwrapped

## Overview

A personal community-impact storyteller. It mines the user's Microsoft 365 work data (Work IQ) for
everything delivered **with the community, for the community** in the current calendar year, and
turns it into a 60-second "year unwrapped" vertical video, a matching LinkedIn carousel, a suggested
LinkedIn post and a sourced data summary table. The core message of the whole piece:
**helping the community grow and learn was the main focus of the year.**

**Read-only data access.** The skill only **reads** the user's mailbox, calendar, Teams chats and files. It never
sends, deletes, moves, modifies or replies to anything in Microsoft 365, never posts to LinkedIn or anywhere else on
the user's behalf, and writes only its own generated deliverables (video, carousel, post text, summary) to `output/`.

## When to Use

- "Create my community year unwrapped video" / "year unwrapped with the community"
- "Build my community unwrapped LinkedIn carousel"
- "Make a year-in-review video of my community activities"
- End-of-year recap of talks, labs, demos, calls, MVP community activities, videos and people reached

## When NOT to Use

- A single generic image, logo or poster — use `image-operations`
- A slide deck to present — use `pptx`

## Quick Start

```
User: "Create my community year unwrapped video"
1. Resolve identity (profile first/last name) and window (1 Jan → today, current year)
2. Gather + de-duplicate activities across mail, calendar, Teams, files (10 categories, incl. MVP community
   activities) and the year's flight/hotel bookings (calendar + mailbox); check each source's sensitivity label
3. Compute totals, trips → matched in-person cities, and the ranked main events with scripts/compute_totals.py
   → show the summary table (with Cities, Trips and Events) and sources; wait for OK
4. Ask ONCE for face photo, 10–13 different event photos, optional logos (incl. official event logos) AND an explicit Yes/No on the upbeat piano soundtrack
5. Generate cartoon title + Christmas closing images (closing: the user in an ugly Christmas sweater among
   community peers at the same level), the World tour map (scripts/render_world_map.py) and the
   "Where I contributed" event wall (scripts/render_event_wall.py); render the 60 s video (references/storyboard.md)
6. Build carousel PNGs + PDF, LinkedIn post; run quality checks (scripts/check_outputs.py)
7. Deliver the four outputs
```

## Core Instructions

### Step 1 – Resolve identity and time window

1. Call `GetMyDetails` (me_profile) and take **first name** and **last name** exactly as they appear. The last
   name (profile `surname`) is also the YouTube description search term (see "YouTube videos and views") —
   always read it from the profile, never hard-code it.
2. Year = current year from today's date. Window = **1 January → today** of that year.
3. Output file name: `[Firstname]_[Lastname]_[Year]_Unwrapped.mp4` (e.g. `John_White_2026_Unwrapped.mp4`).

### Step 2 – Gather the facts

Search **mailbox, calendar, Teams chats and meeting chats, and OneDrive/SharePoint files** inside the
window. Use `ExecuteSql` (`messages` with `MATCH(...)` + `receivedDateTime` range, `calendarView` for the
window, `chat_messages`), `SearchM365` for content search, `SearchDrive` / `ReadFileContent` for decks and
reports, and `web_fetch` on the public YouTube channel pages for titles and view counts when needed.

For each category list every item found (title, date, event/channel, role, attendees or views, source,
**sensitivity label / classification of the source**, for conference and community-event items the **official
event name + edition** (e.g. "ESPC 2026"), and for **in-person** activities the **city + country**
taken from event agendas, invites or venue addresses — cross-checked against the travel bookings below),
then **de-duplicate**: the same activity often shows up as an invite, a confirmation email and a
chat thread — count it once.

| # | Category | What counts | Where to look / signals |
|---|----------|-------------|-------------------------|
| 1 | **Community demos** | Demos delivered as the **demo presenter** on community calls | Demo invites, "presenter" confirmations, call agendas, Teams chats with call hosts |
| 2 | **Community calls hosted** | Community calls where the user was **host / presenter** | Recurring call invites organised, recordings, follow-up emails |
| 3 | **Conference sessions** | Sessions/talks delivered at conferences | Speaker acceptance emails, session schedules, travel bookings, slide decks in files |
| 4 | **Conference labs** | Hands-on labs **delivered or proctored** | Lab/proctor assignments, workshop schedules, lab guides |
| 5 | **In-person community events & meetups** | Talks at user groups, meetups, community days | Meetup invites, organiser emails, event agendas |
| 6 | **YouTube videos** | Videos published in the window on https://www.youtube.com/@Microsoft365Developer, https://www.youtube.com/@MicrosoftCommunityLearning, and https://www.youtube.com/@MicrosoftReactor where the user is **presenter / publisher / author** OR whose **description contains the user's last name** (from the profile); each video counted once | Publishing notifications, recording sessions, producer emails; the public channel video lists, channel search for the last name and each video's own page (description + view count) — see "YouTube videos and views" below |
| 7 | **Reactor video series** | Microsoft Reactor series presented on technical topics | Reactor booking/recording emails, series episode lists |
| 8 | **MVP community activities** | Activities delivered **for the Microsoft MVP (Most Valuable Professional) community** as presenter, host, speaker or proctor: MVP community calls / MVP calls, MVP Summit sessions, MVP-focused sessions, MVP PGIs (product group interactions), MVP meetups and webinars | MVP program/PGI invites and confirmations, MVP Summit speaker or session emails, MVP call agendas, attendance reports, Teams chats with MVP program managers (see "MVP community activities" below) |
| 9 | **People met in person** | **Total attendees** of sessions, labs and talks at in-person conferences, community events and in-person MVP activities | Organiser emails, session scans, room counts, post-event reports |
| 10 | **People met online** | **Total attendees / viewers** of online demos, calls (incl. MVP calls and PGIs), livestreams, videos, online presentations | Attendance reports, recording view counts, YouTube views, Reactor registrations/views |

### MVP community activities (category 8)

Find the year's activities with the **Microsoft MVP community** in every source, inside the window:
- **Mailbox** (`ExecuteSql` on `messages` with `MATCH(...)` + a `receivedDateTime` range for the year, or
  `SearchM365`) and **calendar** (`calendarView` for the year, matching subjects/bodies): search terms such as
  "MVP", "Most Valuable Professional", "MVP Summit", "MVP community call", "MVP call", "MVP PGI", "PGI",
  "product group interaction", "MVP webinar", "MVP meetup", "MVP Connect", "MVP program", "MVPBuzz",
  "mvp.microsoft.com".
- **Teams** (`chat_messages`, meeting chats of the calendar items found): the same terms, chats with MVP program
  managers, PGI and MVP call hosts.
- **Files** (`SearchDrive` / `ReadFileContent`): decks and attendance reports named or titled "MVP Summit",
  "PGI", "MVP call", "MVP webinar".
- **Filter false positives:** "MVP" also means "minimum viable product" — keep an item only when the context is the
  Microsoft MVP program/community (MVP program emails, MVP Summit, PGI, MVP audience).
- **Count only what the user delivered** (presenter, host, speaker, proctor, demo presenter) — not sessions merely
  attended. Record per item the type in `channel` (`mvp_call`, `mvp_summit`, `mvp_session`, `mvp_pgi`, `mvp_meetup`,
  `mvp_webinar`), `mode`, and the audience **only from a real source** (attendance report, registration count,
  organiser email); unknown → `audience: null` (the total becomes a floor).
- **De-duplicate against the other categories:** each activity belongs to **exactly one** category. An activity
  whose audience/program is MVP-specific (MVP calls, MVP Summit, PGIs, MVP-only sessions, meetups or webinars)
  goes to `mvp_activities`, not to community calls, community demos or conference sessions; a general community
  call or conference session that MVPs merely attend stays in its original category. The invite, confirmation,
  attendance report and chat thread of the same MVP call or PGI count **once** (mark repeats with `duplicate_of`).
- **Sensitivity:** MVP Summit and PGI content is normally under **NDA** — record `sensitivity: "NDA"` unless the
  source shows it is public, so titles, topics, product names and roadmap details are **never named**; such items
  count only in the aggregate numbers. Highlights for this category use generic program types only
  (e.g. "MVP calls · PGIs"); an MVP event is named (e.g. on the event wall) only under the event rules below.

### YouTube videos and views (category 6)

Count **every** video of the year on the two channels that involves the user — not only the ones where the user
is the publisher or author. Two ways of finding a video, one count per video:

1. **Last name:** take it from `GetMyDetails` (Step 1, profile `surname`, e.g. "White" for John White).
   Never hard-code a name; if the profile has no last name, ask the user for it.
2. **Way A — the user as presenter / publisher / author:** videos evidenced in the user's data (publishing
   notifications, recording-session invites, producer emails, Teams chats) or listing the user as presenter.
3. **Way B — last name in the description:** for **each** channel
   (`https://www.youtube.com/@Microsoft365Developer`, `https://www.youtube.com/@MicrosoftCommunityLearning`, `https://www.youtube.com/@MicrosoftReactor`):
   - `web_fetch` the channel search `https://www.youtube.com/@<channel>/search?query=<LastName>` and the channel's
     `/videos` (and `/streams`) list to collect candidate videos published in the window (1 Jan → today);
   - `web_fetch` **each candidate's own page** (`https://www.youtube.com/watch?v=<id>`) and read its **full
     description** (not the truncated snippet in a list) and its publish date;
   - keep the video when the description contains the last name — case-insensitive, whole word (e.g. "White",
     "WHITE", "John White"; not as part of a longer word) — and the publish date is in the window.
4. **Merge and de-duplicate by video id** (the 11-character `v=` id; `youtu.be/`, `/shorts/` and `/live/` links
   give the same id): a video found both ways counts **once**, with `match: ["presenter", "description_last_name"]`.
   Re-uploads with a different id are different videos — flag them in the table if they look like duplicates.
5. **Views:** read the view count from each kept video's own page (the same fetch as step 3), record it as the
   activity's `audience` with `views_source` (the URL and the date read). Unknown views → `audience: null` (the
   total becomes a floor).
6. Write one `youtube_videos` activity per video into `activities.json` with `video_id`, `video_url`, `channel`
   (`youtube`), `mode: "online"`, `match`, `published` and `audience` (see `references/data-schema.md`).
   `compute_totals.py` de-duplicates by `video_id` again with code and returns the `youtube` block: the **video
   count** and **total views** — both include the videos found by the last-name search — plus the split by
   `match`. The YouTube counter, the YouTube views and the people-reached total all use these numbers.
7. In the summary table's YouTube row show the video count, total views, how many were found as presenter/author,
   by last name in the description only, and by both, and list each video (title, channel, date, views, match).

### Travel bookings → places visited (World tour source)

The **primary source** for the places the user travelled to in the current year is the **flight and hotel
bookings in their calendar and mailbox** (1 Jan → today):
- **Mailbox** (`ExecuteSql` on `messages` with `MATCH(...)` + a `receivedDateTime` range for the year, or
  `SearchM365`): airline and travel-agency confirmations, e-tickets, itineraries, hotel reservation
  confirmations, booking-tool emails. Example terms: "flight confirmation", "e-ticket", "itinerary",
  "booking confirmation", "reservation", "hotel", airline names (e.g. Lufthansa, ITA Airways, KLM, Delta),
  hotel chains (e.g. Marriott, Hilton, Hyatt, Accor), travel tools (e.g. Concur, Egencia, Booking.com, Expedia).
- **Calendar** (`calendarView` for the year): flight and hotel-stay entries, including events auto-added from
  travel emails (subjects like "Flight to …", "Stay at …", airport codes).

Turn the bookings into **trip records** under `trips` in `activities.json` (schema in `references/data-schema.md`):
1. **Destination per trip:** the **hotel city** when there is a stay; for flights the **final destination** —
   ignore connecting/layover airports. Map airport codes to the city they serve with `references/airports.json`
   (e.g. SEA → Seattle, also serving Redmond/Bellevue); add `city`/`country` yourself for airports not listed.
2. **Exclude** cancelled or refunded bookings (`status`), and the **home/base city** (the profile office location
   from `GetMyDetails`, set as `home_city`) unless a community activity was delivered there.
3. **De-duplicate with code**, never by eye: repeated confirmations, reminders, changes and rebookings of the same
   trip count **once** — `compute_totals.py` merges trips with the same confirmation code or the same city with
   overlapping dates (flight + hotel for one trip = one trip).
4. **Cross-match** each trip's dates and city with the **in-person community activities** (conference sessions,
   labs, community events/meetups): `compute_totals.py` matches same city (incl. the airport's served cities) and
   dates within the trip ±2 days, or use `matched_activity_id` when you matched it from the evidence.
   - **Matched to a community activity** → the city is eligible for a pin (still subject to the sensitivity rules).
   - **Travel without a matched community activity** → **excluded by default** (it may be personal or internal
     travel) and listed in the summary table for the user to confirm.
5. In-person activities with **no booking** (train, car, local) still count: take the city from the event agenda,
   invite or venue and set `city_source: "agenda"` (or `"venue"`).

**Booking privacy (always):** never put booking details in any output — no flight numbers, confirmation codes/PNRs,
ticket numbers, seats, prices, hotel names, addresses, exact stay dates or loyalty numbers. Keep the booking data needed
for de-duplication (e.g. the confirmation code) only under `private` in the working `activities.json`, which is
never delivered. Only **city + country** appear in the video, carousel and post; the summary table may show city,
country, month, source type (flight / hotel / agenda) and the matched activity — no codes or prices.

### Main conferences and community events contributed to

Identify the **main conferences and community events** the user contributed to this year — sessions, labs,
keynotes, meetups, community days, MVP events (e.g. the MVP Summit, a public MVP meetup) — and give each activity the **official event name + edition** in `event`
(e.g. "ESPC 2026", "Microsoft Build 2026"; city optional, e.g. "Global Azure 2026 Milan"), spelled exactly as on
the event's public site/agenda, plus `event_public` (true only with a published agenda or public announcement) and
`event_flagship` (true for the event's flagship conferences, e.g. Build, Ignite, ESPC). `compute_totals.py`
de-duplicates events by name and **ranks them by significance with code** (flagship first, then total audience,
then number of contributions) and writes `events.json` (`--events-out`) with the top named events (`top_events`,
default 10). Use them:
- as **highlight items** in the Conference sessions, Labs and In-person community events scenes and slides;
- in a dedicated **"Where I contributed"** scene and carousel slide with the top ~6–10 event names
  (`scripts/render_event_wall.py`);
- in the **LinkedIn post** (the top 3–5 events by name).

Sensitivity applies: an event is **named** only if it is public (published agenda / public announcement) **and**
its label permits (at least one Public/General activity there). Confidential, internal or unannounced events are
never named — they count only in aggregate numbers or are excluded. Unknown → treated as sensitive.

### Sensitivity and confidentiality (always, before anything is shown)

The video, carousel and LinkedIn post are **public**. Before any item — title, name, number, quote, image or
event detail — goes into the summary table, video, carousel or post, check the **sensitivity label /
classification of its source** (email, meeting, file, chat) wherever it is available:
- Microsoft Purview sensitivity labels on files and mail (e.g. `SearchDrive`/`ReadFileContent` metadata, message labels);
- meeting sensitivity on calendar events (`events`/`calendarView` `sensitivity`: normal / personal / private / confidential);
- text markers in the content: "Confidential", "Highly Confidential", "Internal only", "Microsoft Confidential",
  "NDA", "Embargoed", "Do not share", "Restricted", and any unannounced product, roadmap or pre-release info.

Decide how each item may appear (`Included as`):

| Source classification | Included as |
|---|---|
| **Public / General**, or unlabelled but clearly public (published sessions, public YouTube/Reactor pages, public conference agendas) | **named** — title/event may be shown |
| **Confidential / Highly Confidential / Internal / NDA / Restricted / Embargoed**, private or confidential meetings, unreleased product info | **aggregate only** — counts toward totals, nothing named; or **excluded** if even the count could reveal something sensitive |
| **Label cannot be determined** | treated as **sensitive by default** → aggregate only or excluded, never named |

Rules:
- For sensitive items, never show titles, details, customer or partner names, unreleased product info, internal
  metrics or quotes — anywhere (table highlights, video, carousel, post).
- Never show other people's names, faces or personal data (email addresses, attendee lists) unless they are public
  speakers/co-presenters on public material. Attendees appear only as **aggregate counts**. The community folks
  around the user in the closing image are **invented, generic cartoon characters** — never likenesses of real
  people and never generated from the event photos.
- Never include screenshots of internal documents, emails, chats or Teams.
- Record the decision per activity in `activities.json` (`sensitivity`, `included_as`; see `references/data-schema.md`).

### Step 3 – Number rules (non-negotiable)

- Every number must come from a **real source** in the user's data or on the public channel pages. **Never invent figures.**
- **Compute totals with code**, not mental arithmetic: write the de-duplicated activities to
  `working/unwrapped/activities.json` (schema in `references/data-schema.md`) and run
  `python scripts/compute_totals.py working/unwrapped/activities.json --cities-out working/unwrapped/cities.json
  --events-out working/unwrapped/events.json --trips-out working/unwrapped/trips.json
  --private-terms-out working/unwrapped/booking_terms.json`.
- Partially known counts are shown as a **floor**; in public outputs they follow the display format below.
- **Display format for counts (video, carousel, LinkedIn post and every headline counter — people reached,
  views, sessions, videos, cities):** use `display_count` from `scripts/number_format.py` (or the `*_display`
  fields `compute_totals.py` writes), never format by hand:
  - **100 or more:** round the true count **UP** to the next hundred, thousands separator, trailing "+":
    535 → "600+", 1,234 → "1,300+", 15,001 → "15,100+". An exact multiple of 100 stays and gets "+": 500 → "500+".
    Never show a raw value such as "535+", "1234+" or "1,234+".
  - **Under 100:** the **exact number**, no rounding and no "+": 7 cities → "7", 12 sessions → "12". Only a
    partially known (floor) count under 100 gets "+" ("45+").
  - Count-up animations end on the display value (e.g. count up to 600, final frame "600+").
  - The **sourced data summary** (chat table and `Unwrapped_Data_Summary.md`) keeps the **exact, unrounded**
    values so every number can be checked; it may add a "Shown as" column with the display form.
- A category with **no evidence is left out** of the video and carousel (never shown as zero) — tell the user which ones.
- **Total people reached (headline impact number):** sum attendees/viewers from **every channel** — in-person
  conference sessions, breakout sessions, labs, community events and meetups, plus online community calls,
  community demos, livestreams, YouTube videos and Reactor series, plus MVP community activities (in person or
  online). Count each audience once per activity and
  never double-count an activity that appears in more than one category. Show the **breakdown by channel**.
- **In-person cities (World tour):** for every in-person activity (conference sessions, labs, community
  events/meetups, in-person MVP activities) record `city` and `country` in `activities.json`, and add the year's flight/hotel bookings as
  `trips` (see "Travel bookings"). Only cities where the user **delivered community content in person** count —
  not pure travel, transit, layovers or internal meetings. A city gets a pin only when it is **backed by a booking
  or an event agenda AND matched to a community activity**. `compute_totals.py` de-duplicates trips and cities
  into unique cities and countries **with code** and writes `cities.json` (`--cities-out`), `trips.json`
  (`--trips-out`, no booking details) and a scratch `booking_terms.json` (`--private-terms-out`, used only by
  `check_outputs.py`, never delivered).
  Sensitivity rules apply: a city tied only to confidential/private/unannounced activities (or unknown labels)
  gets **no pin and no label**; it may still count in the totals only if that count reveals nothing sensitive,
  otherwise mark its activities `excluded`. If no in-person city is found, omit the World tour scene and slide and tell the user.
- **Before producing anything**, show the **summary table**: per category the count, total audience, 2–3
  headline items and the sources behind each number (including an **MVP community activities** row with its
  sessions/calls count, people reached where real numbers exist and the items moved there from other categories
  during de-duplication), plus the per-channel breakdown and grand total.
  Add a **Sensitivity** column (the label, or "Unknown → treated as sensitive") and an **Included as** column
  (named / aggregate only / excluded), and **list every excluded item** (by a neutral description, not its
  sensitive title) so the user can confirm. Add a **Cities** section: city, country, number of activities,
  **Source** (flight / hotel / agenda), **Match** (the matched community activity), sensitivity and included as
  (pinned on map / counted only / excluded), plus the unique city and country totals; then the **trips** list
  (city, country, month, source type, matched activity, status) with every **travel without a matched community
  activity** called out for the user to confirm — no codes, prices, hotel names or exact dates. Add an **Events**
  section: event name (neutral description for non-named events), dates/month, city, role, contributions,
  audience, sensitivity and included as (named / aggregate only / excluded), in rank order, marking the top events
  that will be shown. Ask the user to check it — including event spelling — and wait for confirmation or corrections.

### Step 4 – Ask for visual assets (one request)

Ask once, in a single message, for:
1. **A clear face photo** (front-facing, good light) for the cartoon closing image — skip if already attached.
2. **10–13 different event photos** (no duplicates or near-duplicates): on stage, at labs, at meetups, with community
   members, at MVP events, at booths, during livestreams. Explain briefly why and what works best:
   - The 10 statistics scenes use one photo each (the World tour map, title, closing and "Where I contributed" scenes
     don't need event photos); the extras can back the opening line / impact scene and let you drop weak shots.
   - Vertical or subject-centred photos (the video is 9:16), at least ~1080 px on the short side, in focus.
   - Variety (on stage, lab, meetup, with the community, booth, livestream), ideally one per main event.
   - No confidential slides, screens or badges visible. Prefer group shots where others are comfortable appearing publicly.
   - Plus one clear, front-facing, well-lit face photo for the Christmas closing image (item 1).
   Remind the user **not to supply photos showing confidential slides, screens or internal content**.
3. Optionally: event logos or banners to include — and, for the top events that will be named (list them),
   **official event logos** if the user has them (PNG, named after the event, e.g. `espc-2026.png`, in
   `input/logos/`). Use official logos **only if the user supplies them**; otherwise the event wall uses styled
   text badges. Never download or recreate an event logo yourself.
4. **Soundtrack — explicit Yes/No question (mandatory):** "Do you want a generated soundtrack on the video —
   an original, happy and energizing stride-style solo piano piece? **Yes** = original upbeat piano soundtrack /
   **No** = silent video."

**Soundtrack consent rule:** never assume. If the user does not answer the soundtrack question (or the answer
is unclear), ask again — only that question — before rendering. Never add audio without an explicit **Yes**.

If no event photos are supplied, use clean branded motion-graphic backgrounds instead and **say so**.
If fewer than 10 are supplied, proceed: reuse photos sparingly or use branded motion-graphic backgrounds for the
remaining scenes, and **tell the user**. If more than 13 are supplied, pick the best 13 by quality and variety and
**tell the user which were not used**.
Inspect every supplied photo: if it shows legible confidential text (slides, screens, badges with personal data),
crop or blur that area or do not use that photo, and tell the user.
Look for attachments in `input/` first.

### Step 5 – Produce the video

Follow `references/storyboard.md` exactly. Summary (60 s total, 9:16, 1080×1920, 30 fps, H.264 MP4).

**No persistent header:** never draw a "[Firstname] [Lastname] - [Year] Unwrapped" title (e.g. "John White -
2026 Unwrapped") — or any other repeated name/year banner — as a header or overlay at the top of every frame or
carousel slide. The name and year appear **only once**, in the opening cartoon title (video) and on the cover
slide (carousel); every other scene and slide carries only its own content (number, label, highlights, photo).

| Time | Scene |
|------|-------|
| 0–5 s | **Cartoon title** (`ImageGenerate` with no people, just a gift box open and shining lights and the smiling face photo exiting from the box): "**[Firstname] [Lastname] [Year] unwrapped with the Community**" — festive tech-community feel |
| 5–7 s | Hook: "This year, one goal: helping the community grow and learn." |
| 7–43 s | One scene per category with data (~3.3 s each): big count-up number + short label + 1–2 highlights over a user photo with Ken Burns pan/zoom; vary transitions (slide, zoom, wipe, crossfade). In the Conference sessions, Labs and In-person community events scenes the highlights are the **top named event names** (e.g. "ESPC 2026 · Microsoft Build 2026"). The **MVP community activities** scene shows the count of MVP sessions/calls (label e.g. "MVP calls, Summit sessions & PGIs") with generic program types as highlights (e.g. "MVP calls · PGIs"), never NDA titles or topics. Order: Conference sessions → Labs → In-person community events → Community demos → Community calls hosted → **MVP community activities** → YouTube videos → Reactor series → People met in person → **World tour** → People met online |
| (within 7–43 s) | **World tour** (one stats slot, right after "People met in person"): stylised dotted world map generated by code, glowing pins + labels on each publicly shown city, route arcs drawn in chronological order, big count-up "**[N] cities · [M] countries** in person with the community" — `python scripts/render_world_map.py --cities working/unwrapped/cities.json --year <Year> --frames-dir working/unwrapped/world --seconds <its frames ÷ 30, e.g. 3.2667 for 98 frames>` |
| 43–48 s | **Where I contributed** (5 s): animated badge grid of the top ~6–10 named events in rank order, styled text badges in the palette (official logos only if supplied) — `python scripts/render_event_wall.py --events working/unwrapped/events.json --year <Year> --frames-dir working/unwrapped/events --seconds 5 --logos-dir input/logos --shown-out working/unwrapped/shown_events.json` |
| 48–54 s | **Hero impact scene**: total people reached (see Impact rule) |
| 54–60 s | **Cartoon Christmas closing** (`ImageGenerate` with the face photo as reference): the user's face recognisable, wearing an **ugly Christmas sweater**, standing **among a group of community folks at the same level** (peers side by side, no stage, pedestal or podium raising the user above the others; the others are invented generic cartoon characters with diversity and inclusivity in mind, also festive), "**Happy Holiday Season and Happy New Year**" to all the community, "**Sharing is caring!**", and small readable "**Video generated with Work IQ**" in the **lower-right corner** |

11 stats scenes (10 categories with data + World tour) share 7–43 s (1,080 frames: 98 each, the 2 leftover frames
to the first scenes) and the event wall fills 43–48 s exactly (150 frames); allocate whole frames with code. If categories, the World tour or the event wall (no named public events) are omitted,
redistribute their seconds across the remaining stats scenes so 7–48 s stays fixed and the total stays exactly
60 s; the hero impact scene (48–54 s, ≥ 4 s, largest number, just before closing) is never shortened or moved.
Render with Python (Pillow frames + `ffmpeg`/`moviepy`), safe margins for mobile UI, large bold text.

**Soundtrack (only if the user said Yes):** generate an **original, happy, funny and energizing
solo piano soundtrack with code** —
`python scripts/generate_soundtrack.py --out working/unwrapped/soundtrack.wav --bpm 144 --seed <n>`. It synthesizes
(numpy, additive-synthesis piano tone with short decay and light reverb) a playful stride-style piece in bright
F major: an original progression F – D7 – Gm7 – C7 / F – A7 – Bb – C7, a stride left hand (bass on beats 1 and 3,
short chords on 2 and 4), a lightly swung, syncopated original melody, sparkly high runs every 4th bar, the
melody up an octave in the second half and a cheerful final arpeggio flourish; 132–150 BPM (default 144);
exactly 60 s with a 0.5 s fade-in and a 2.5 s final fade-out; peak -3 dBFS so it sits under the visuals. Never
use copyrighted songs or recognisable existing melodies (no carols, no pop hits, no well-known ragtime tunes).
Mux it into the MP4 as **AAC 192 kbps** (`ffmpeg -i video.mp4 -i soundtrack.wav -c:v copy -c:a aac -b:a 192k -shortest`)
and also export it as a separate file. **If the user said No:** the MP4 has **no audio track at all**
(render with `-an`).

### Impact rule (always)

Just before the closing image, highlight the **overall number of people reached through all channels** as
**the single headline indicator of impact** for the year. It must:
- be the **largest, most prominent number** in the whole video;
- stay on screen **≥ 4 seconds**;
- **equal the grand total** in the summary table (in-person + online, all categories, de-duplicated), shown in the
  display format (`people_reached_display`, e.g. exact 2,569 → "2,600+");
- have its **own carousel slide just before the closing slide**, and appear in the **LinkedIn post text**.

Label e.g. "**[N] people reached with the community in [Year]**" with [N] in the display format (e.g. "2,600+"), a small secondary line with total
activities delivered, and a line such as "Every session, demo and lab: for the community, with the community."

### Step 6 – Carousel, post, checks

1. **LinkedIn carousel**: 1080×1350 (4:5) PNGs, ~11–15 slides — title (cover: the only slide carrying the
   name + year; no repeated name/year header on the other slides), one per category with data (including an
   **MVP community activities** slide after Community calls hosted, when there is evidence), a
   **World tour map slide** after the in-person slides (`render_world_map.py --slide`), a **"Where I contributed"
   slide** after the in-person / World tour slides and before the impact slide (`render_event_wall.py --slide`),
   overall impact (just before closing), closing — same style as the video; also merged into **one PDF** for a
   LinkedIn document post.
2. **LinkedIn post**: under **1,300 characters**, warm and grateful, includes the people-reached total, **names the
   top 3–5 events** exactly as in the Events table (e.g. "from ESPC 2026 to Microsoft Build 2026"), mentions the
   **MVP community activities** with their real count when there is evidence (e.g. "[N] MVP calls, Summit sessions
   and PGIs with the amazing MVP community" — no NDA titles or topics), a few
   hashtags (e.g. #Microsoft365 #CommunityFirst #SharingIsCaring #M365Dev #MVPBuzz #WorkIQ). Only city + country for places,
   never booking details.
3. Run `python scripts/check_outputs.py --video <mp4> --carousel-dir <dir> --post <post.txt> --total <exact people_reached_total> [--total-is-floor] [--text <slide/scene text files>] --audio yes|no --cities-json working/unwrapped/cities.json --expected-cities <cities in summary table> --events-json working/unwrapped/events.json --shown-events working/unwrapped/shown_events.json --summary <Unwrapped_Data_Summary.md> --private-terms working/unwrapped/booking_terms.json`
   (`yes` if the soundtrack was enabled, `no` if not) and fix any FAIL. If you typed event names into other
   scenes/slides by hand, add them to `shown_events.json` so they are checked too.
4. Do the visual quality checks below by looking at frames (extract with `ffmpeg`) and slides.

## Style

- **Tone:** warm, grateful, community-first. Credit the community ("thanks to every attendee, organiser and contributor"), not just personal achievements.
- **Palette:** Microsoft-style blues/purples throughout; festive red and gold accents in the closing.
- **Type:** modern sans-serif, large bold, legible on a phone.
- **Cartoon look:** the same cartoon style for opening and closing images.
- **No repeated header:** no persistent "[Firstname] [Lastname] - [Year] Unwrapped" banner on frames or slides;
  name + year only on the opening title / cover slide.

## Output

Deliver into `output/`:
1. `[Firstname]_[Lastname]_[Year]_Unwrapped.mp4` — 1080×1920, exactly 60 s, 30 fps, H.264.
2. Carousel: `carousel/slide_01.png` … and `[Firstname]_[Lastname]_[Year]_Unwrapped_Carousel.pdf`.
3. `LinkedIn_post.txt` — suggested post (< 1,300 chars).
4. The data summary table with sources (in chat and as `Unwrapped_Data_Summary.md`).
5. Only if the soundtrack was enabled: `[Firstname]_[Lastname]_[Year]_Unwrapped_Soundtrack.m4a` (AAC 192 kbps, 60 s).

Then a short chat summary: headline total, categories included/omitted (incl. MVP community activities), cities pinned vs travel left out for
confirmation, top events named, soundtrack on or off, photos vs backgrounds.

## Quality checks before delivery

- Name and year on the title card match the profile and the current year.
- Every number on screen, in the carousel and in the post is the display form of the data summary table's exact value
  (≥ 100 rounded up to the next hundred + "+", under 100 exact); no raw "535+"/"1234+" style number anywhere.
- YouTube: the video count and views include the videos found by the last-name description search, each video
  counted once (by video id), and equal the summary table's YouTube row.
- The people-reached total appears near the end as the most prominent number in video and carousel and equals the summary grand total.
- Video is 60 s, 1080×1920, plays correctly, all text legible on a phone screen.
- Name and year appear only on the opening title frame and the cover slide: no persistent "[Firstname] [Lastname] - [Year] Unwrapped" header or overlay at the top of any other video frame or carousel slide (check the extracted frames and every slide).
- Closing image shows the user's face recognisably in cartoon Christmas style, wearing an ugly Christmas sweater, surrounded by community folks standing at the same level (no stage, pedestal or podium raising the user), with "Sharing is caring!" and the Work IQ credit in the lower-right corner.
- MVP community activities: the count and audience on screen, in the carousel and in the post equal the summary table's MVP row; each MVP item is counted once across all categories; no NDA MVP Summit/PGI title, topic or product detail appears anywhere.
- Carousel slides match the video content and style.
- World tour: the city and country counts on the map equal the summary table; every pinned city is confirmed by the user and allowed by the sensitivity rules (no pin for counted-only cities); labels are legible on a phone and none overlaps another pin; the map slide sits after the in-person slides and before the impact slide.
- World tour sources: every pinned city is backed by a flight/hotel booking or an event agenda AND matched to a community activity; travel without a matched community activity is not pinned and was listed for the user to confirm; the home city appears only if a community activity was delivered there; cancelled/refunded bookings and layover airports never appear.
- No booking details anywhere in the video, carousel, post or summary: no flight numbers, confirmation codes/PNRs, seats, prices, hotel names, addresses, exact stay dates or loyalty numbers — places appear only as city + country.
- Events: every event named in the video, carousel or post is in the summary table's Events section as named/public and is spelled exactly as there (official name + edition); no confidential, internal, unannounced or unknown-label event is named; the "Where I contributed" slide sits after the in-person / World tour slides and before the impact slide; official logos appear only if the user supplied them.
- Soundtrack enabled: the MP4 has an AAC audio track lasting 60 s, the separate soundtrack file is delivered, and it is audible but sits under the visuals (no clipping).
- Soundtrack disabled: the MP4 has **no** audio track.
- No item labelled sensitive (or with an unknown label) is named in the video, carousel or post; such items appear only inside aggregate numbers.
- Every name, title and event shown traces to a Public/General or clearly public source in the summary table.
- No other person's name, face or personal data appears unless they are a public speaker/co-presenter on public material.
- No screenshot of internal documents, emails, chats or Teams, and no legible confidential text in any photo or frame.

## Guardrails

- Read-only data access: the skill only reads mail, calendar, Teams chats and files; it never sends, deletes, moves,
  modifies or replies to anything in Microsoft 365, never posts to LinkedIn or anywhere on the user's behalf, and
  writes only its own generated deliverables to `output/`.
- Never invent or estimate numbers; the only rounding is the public display format (≥ 100 rounded up to the next
  hundred + "+", under 100 exact) applied to real totals, and the summary keeps the exact values.
- Do not render anything until the user has seen the summary table with sources.
- Do not post to LinkedIn or send anything — only produce files and suggested text.
- Never disclose sensitive or classified information: check each source's sensitivity label first; only Public/General
  or clearly public items are named; unknown labels are treated as sensitive; confidential items count only as aggregates or are excluded.
- Use only photos the user supplied (or their profile photo with consent) for the face; never generate a likeness from anything else. The community folks in the closing image are invented generic characters, never real people's likenesses.
- MVP Summit and PGI content is NDA by default: count it, never name its titles, topics or product details.
- Soundtrack only after an explicit **Yes**; ask again if unanswered, never assume.
- The soundtrack is an original, upbeat stride-style solo piano composition generated by code; never use or imitate copyrighted songs or recognisable melodies (no carols, no pop hits, no well-known ragtime tunes).
- If a source is ambiguous (role unclear, duplicate suspected), flag it in the table rather than counting it silently.
- Travel bookings only locate in-person community activities: never pin or mention travel without a matched community activity unless the user confirms it, and never expose booking details (codes, flight numbers, hotel names, prices, seats, exact dates, loyalty numbers) in any output.
- Name only public events whose label permits; never name confidential, internal or unannounced events; use official event logos only when the user supplied them.
