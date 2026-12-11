# Storyboard and render spec (60 seconds)

## Technical spec
- Vertical 9:16, **1080 × 1920**, **30 fps**, **H.264** MP4 (`-pix_fmt yuv420p`), exactly **60.0 s** (1800 frames).
- Safe margins for mobile UI: keep text inside x 80–1000, y 220–1620 (avoid top status bar and bottom caption/UI area).
- **No persistent header:** do not draw a "[Firstname] [Lastname] - [Year] Unwrapped" title (or any repeated
  name/year banner) at the top of every frame or carousel slide. Name + year appear only once: in the opening
  title scene (video) and on the cover slide (carousel). Use the top of each scene for that scene's own content.
- Large bold readable text: numbers ≥ 220 px; hero number ≥ 360 px (largest in the video); labels ≥ 64 px; highlights ≥ 44 px.
- Animated count-up numbers: ease-out from 0 to the display value over ~1.2 s, then hold. Every count uses the display format from `scripts/number_format.py` (`display_count`): 100 or more → rounded UP to the next hundred with thousands separator and "+" (535 → "600+", 1,234 → "1,300+", 500 → "500+"); under 100 → exact, no "+" (7 → "7"; "45+" only for a floor). Never show raw values like "535+" or "1234+".
- Soundtrack: **only if the user explicitly said Yes** — an original, code-generated rock-style Christmas track
  (`scripts/generate_soundtrack.py`): drums, overdriven power chords + bass, sleigh bells, original festive melody,
  120–140 BPM, exactly 60 s, short fade-in, 2–3 s fade-out, mixed under the visuals (peak ≈ -3 dBFS, no clipping).
  Mux as AAC 192 kbps and deliver the separate `.m4a`. If the user said No: no audio track at all (`-an`).
  Never use copyrighted songs or recognisable existing melodies.

## Timeline

| Time | Scene | Content |
|------|-------|---------|
| 0–5 s | Title (cartoon) | `ImageGenerate` cartoon image with exact text "[Firstname] [Lastname] [Year] unwrapped with the Community". Festive but tech-community feel, blues/purples. Re-draw the text with Pillow over the image if the model misspells it. |
| 5–7 s | Intro hook | "This year, one goal: helping the community grow and learn." |
| 7–43 s | Stats sequence | ~3.3 s per scene: 11 scenes incl. World tour share 1,080 frames (98 each, the 2 leftover frames to the first scenes). Big count-up number + short label + 1–2 highlight items over one user photo (10–13 different photos requested; 10 stats scenes use one each) with Ken Burns pan/zoom (dark gradient overlay for legibility). In Conference sessions, Labs and In-person community events the highlight items are the top **named event names** from `events.json` (exact spelling, e.g. "ESPC 2026 · Microsoft Build 2026"). MVP community activities: count of MVP sessions/calls delivered (MVP calls, MVP Summit sessions, PGIs, MVP meetups/webinars), label e.g. "MVP calls, Summit sessions & PGIs", highlights = generic program types only (e.g. "MVP calls · PGIs"), never NDA titles or topics. Vary transitions: slide, zoom, wipe, crossfade. Order: Conference sessions → Labs → In-person community events → Community demos → Community calls hosted → **MVP community activities** → YouTube videos → Reactor series → People met in person → **World tour** → People met online. |
| 43–48 s | Where I contributed | 5 s (150 frames). `scripts/render_event_wall.py`: title "Where I contributed", subtitle "[Year] · conferences & community events", badge grid of the top ~6–10 **named/public** events in rank order (one column up to 3 events, two columns above), staggered pop-in with a soft gold glow over ~70% of the scene, then hold. Styled text badges in blue/purple with a gold outline; an official logo replaces the text only when the user supplied it. Names exactly as in `events.json`. |
| (in stats) | World tour | One stats slot (`render_world_map.py --seconds <its frames ÷ 30>`, e.g. 3.2667 for 98 frames). Code-generated stylised dotted world map (`scripts/render_world_map.py`, base outlines in `references/world_land.json`, coordinates from `references/city_coords.json` or lat/lon in the data). Glowing gold pins + white labels only for publicly shown cities, route arcs in chronological order, map auto-zooms to the pinned cities, count-up "[N] cities · [M] countries" + "in person with the community". Pins/routes/count animate for ~70% of the scene, then hold. Pins only for cities backed by a flight/hotel booking or an event agenda AND matched to a community activity; labels show the city name only — never booking details. No third-party map imagery. |
| 48–54 s | Overall impact (hero) | One huge count-up number filling most of the screen: total people reached across all channels. Label "[N] people reached with the community in [Year]" with [N] = `people_reached_display` (e.g. "2,600+"), small secondary line "[A] activities delivered", closing line "Every session, demo and lab: for the community, with the community." On screen ≥ 4 s. |
| 54–60 s | Closing (cartoon Christmas) | `ImageGenerate` cartoon Christmas image rendering the user's face from the supplied photo (pass it as reference image), the user wearing an **ugly Christmas sweater** and **surrounded by community folks standing at the same level** — a group of peers side by side, no stage, pedestal or podium raising the user above the others — "Happy Holiday Season and Happy New Year" to all the community, "Sharing is caring!". See the closing prompt below. Small but readable "Video generated with Work IQ" in the lower-right corner (add with Pillow, ≥ 34 px, inside safe margin). Same cartoon style as the title. |

**Timing rule:** 5 + 2 + 36 + 5 + 6 + 6 = 60 s (1800 frames); the 36 s stats block is 1,080 frames shared by the stats scenes. Omitted scenes (no-evidence categories, no
in-person city, no named public event): spread their frames evenly over the remaining stats scenes so 7–48 s stays
fixed (allocate whole frames with code; give leftover frames to the first scenes). The hero impact scene stays
48–54 s (≥ 4 s, largest number, just before the closing) and is never shortened or moved.

## Closing image prompt (ImageGenerate, with the face photo as reference image)

"Festive cartoon illustration, same cartoon style as the title image. The person from the reference photo —
face clearly recognisable — wears a colourful ugly Christmas sweater (knitted reindeer, snowflakes and tech
motifs). They stand in the middle of a cheerful group of diverse community members, all on the same level,
side by side as peers (no stage, pedestal, podium or spotlight raising anyone above the others); several
community folks also wear ugly Christmas sweaters and Santa hats, smiling, arms around shoulders or waving.
Snowy evening, warm lights, Microsoft-style blue/purple background with festive red and gold accents. Text:
'Happy Holiday Season and Happy New Year' and 'Sharing is caring!'. Leave the lower-right corner clear."
- The other community folks are invented generic characters — never likenesses of real people, never derived from
  the event photos.
- Re-draw the texts with Pillow if the model misspells them; add "Video generated with Work IQ" in the lower-right
  corner with Pillow. Regenerate if the user is shown elevated above the group or without the sweater.
- The carousel closing slide uses the same image (re-composed for 1080 × 1350).

## Palette
- Primary: #0F6CBD (blue), #5B5FC7 (purple), #1B1A55 (deep navy background), #FFFFFF text.
- Closing accents: #C50F1F (festive red), #F2C14E (gold).

## Carousel (1080 × 1350)
Slides: 1 title (cover — the only slide with the name + year) → one per category with data (incl. **MVP community
activities** after Community calls hosted, when there is evidence) → World tour map (after the in-person slides) → People met online →
**Where I contributed** (`render_event_wall.py --slide`; after the in-person / World tour slides, before the impact
slide) → overall impact (just before closing) → closing. ~11–15 slides. No repeated name/year header on the slides after the cover.
Same palette, fonts and cartoon images as the video. Export `slide_NN.png` and merge into one PDF (Pillow `save(..., save_all=True)` or img2pdf).

## Rendering tips
- Render frames with Pillow into a pipe to `ffmpeg -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -pix_fmt yuv420p -t 60`.
- Fonts: use an installed sans-serif (e.g. DejaVu Sans Bold, Inter, Segoe UI if available).
- Verify with `ffprobe` and extract frames at 2 s, 20 s, 40 s (World tour region), 46 s (event wall), 50 s, 57 s to eyeball legibility
  and confirm no name/year header is repeated at the top of any frame after the title.
