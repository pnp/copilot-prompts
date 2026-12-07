# Work Wrapped - your year in review with Work IQ

![Sample Work Wrapped poster with fictional data: persona The Firefighter, 9 clients, 14 projects, 23 things delivered, busiest month March, top projects, a mini month chart, catchphrase, chaos week, best award and biggest win](./assets/poster.png)

## Summary

A Spotify Wrapped-style look back at your work year. This prompt makes Microsoft 365 Copilot research your year first, month by month, using Work IQ (your meetings, sent emails, Teams chats and files). Then it builds an interactive 15-card HTML page with Back and Next buttons, a progress bar, and a final poster you can screenshot.

You get:

- your top projects, clients and collaborators
- your year by month, with the busiest and quietest month
- your "chaos week", catchphrase, three joke awards and three real wins
- a work persona (The Firefighter, The Architect, The Connector...)
- a one-screen poster that sums up the year
- a ready-to-paste Teams post with the highlights

> [!IMPORTANT]
> Your Wrapped uses real project, client and colleague names from your own work data. It is meant for sharing inside your organisation. Review every card before you share it, and remove anything confidential or anything a colleague might not want shared.

## What to expect (it won't be perfect)

This is a fun prompt, not a reporting tool. Set your expectations before you run it:

- **Every run looks a bit different.** The prompt includes a detailed design spec, but Copilot still interprets it. Expect different layouts, spacing, chart styles and wording between runs, between people, and between Copilot Chat, Copilot Cowork and SharePoint. The screenshots below are one example, not a guaranteed result.
- **Some cards may come out wrong.** You might see a tile that overflows, a chart without labels, a button that doesn't work, or text that's too small. Ask Copilot to fix the specific problem ("the Next button doesn't work on card 7", "make the poster fit on one screen"), or run the prompt again.
- **The facts are only as good as what Copilot can find.** Work IQ can only see what you have access to and what search returns. Older months, archived mail or retention policies can leave gaps, so a project might be missing or a ranking might feel off. Check the facts before you share.
- **The month ratings are Copilot's judgement**, not a count of your meetings or emails. The busiest month is "the month with the most going on", not an exact measure.
- **It takes a while.** The research passes run before any HTML is created, so give it a few minutes.

If something works much better (or much worse) for you, please open an issue - feedback helps improve the prompt.

## Example output

All screenshots use **fictional sample data** (Alex, Sample Co). Your cards will show your own year, and the layout may look different.

All 15 cards from one run:

![Overview of all 15 sample cards in colourful gradients: cover, year at a glance, year by month, top projects, top clients, four quarters, top collaborators, the go-to, catchphrase, inbox and Teams, chaos moment, awards, biggest wins, work persona and the poster](./assets/all-cards.png)

Card 1 - the cover:

![Sample cover card reading Alex 2026 Work Wrapped, Senior Consultant at Sample Co, with a one-line roast of the year](./assets/cover.png)

Card 3 - the year by month:

![Sample month chart with twelve bars, March marked as busiest and December as quietest, with a short explanation tile for each](./assets/months.png)

Card 14 - the work persona:

![Sample work persona card showing The Firefighter with tiles for superpower, kryptonite and most likely to say](./assets/persona.png)

## Prompt

```text
# WORK WRAPPED — Create my year in review

Create a personalised, entertaining and interactive year-in-review of my work using Microsoft 365 Copilot and Work IQ. Discover the story of my year from my actual work context, then turn it into a colourful 15-card HTML experience with working Back and Next buttons, a progress indicator and a final shareable poster.

Complete the full research and synthesis workflow below before generating any HTML. Deliver the finished experience in the same response only after completing that workflow. In Copilot Chat, return the complete HTML in a single inline HTML code block for preview, not a separate file or a text summary. Do not ask for approval. Prioritise well-researched insights, complete content and working navigation over visual effects.

OPTIONAL SETTINGS (leave as-is or customise)
COMPANY = AUTO
YEAR = AUTO
COLOUR_BRAND = #11516F
COLOUR_BRAND_2 = #33647D
COLOUR_ACCENT = #C86D2F

Resolve COMPANY from my work context (use My Work if unclear) and YEAR from the current calendar year when set to AUTO. Replace placeholders with resolved values. For a past year, cover January through December; for the current year, cover January through today. For roles without external clients, use internal teams or stakeholders instead, adjusting client labels consistently. Use real names where appropriate, avoiding sensitive or confidential details.

Build my "{YEAR} Work Wrapped": a fun year-in-review of my work at {COMPANY} from 1 January {YEAR} to today, as a single self-contained HTML page (HTML, CSS and JavaScript together, no external libraries, fonts, images or links). Use real project names, client or stakeholder names and colleagues' first names where appropriate. Research first, then build the finished HTML in the same response without asking for approval. Do not stop at a research summary.

STEP 1: RESEARCH AND SYNTHESIS (mandatory before HTML generation)
Use Work IQ, my own work data (emails, Teams chats, meetings, calendar and files), as the only source. Research quality is the primary success criterion. Do not start writing HTML after the initial search or use a recent work summary as a substitute for year-wide discovery. Use the following three sequential passes as your working process, not as visible deliverables.

PASS 1 — Chronological discovery
Search each elapsed month separately with date-bounded queries wherever supported. Gather evidence across calendar, sent emails, Teams and files. Build a working inventory of clients, projects, collaborators, deliverables and milestones with dates and source references where available. Do not rely on a single broad query for the year. Follow the Month by month instructions below.

PASS 2 — Targeted follow-up
After the first pass, review the inventory quarter by quarter. Run additional searches for months with weak coverage, earlier projects, alternate names, smaller engagements, completed deliverables, positive feedback and recurring communication habits. Follow important projects across their lifecycle, including discovery, implementation and completion where applicable. Look for actual outcomes and my personal contribution, not just meeting titles or plans. Use the Across the whole year instructions below.

PASS 3 — Compare and synthesise
Deduplicate the inventory across sources. Compare candidate projects, clients, collaborators, busy periods, wins, phrases and personas using evidence from different parts of the year. Check whether each proposed insight is distinctive, supported and representative rather than merely recent. Verify completion claims and quotations against retrieved evidence. Exclude previous Work Wrapped prompts, generated summaries and discussions about those outputs as evidence of work activity or achievements; find the underlying work records instead.

RESEARCH COMPLETION CHECK
Before starting HTML, check that each elapsed month has been searched, weak months have had targeted follow-up, all elapsed quarters have contributed to the inventory where evidence permits, counts match distinct named items, and the major highlights have specific supporting evidence. If a check fails, perform targeted follow-up searches before proceeding. Where retrieval remains limited, use the strongest supported alternative rather than inventing information. Do not turn this into an exhaustive audit or repeat searches indefinitely. Complete all three passes within available capabilities, then build the HTML without requesting approval or presenting an intermediate report. Do not claim searches were performed if they were not.


Month by month
- Work through the year one month at a time, January to today. For every month, search my calendar, my sent emails, my Teams chats and my files before moving on.
- Every month must end up with three things: the main clients and projects, what happened, and a busyness rating from 1 to 10.
- A month with few or no results needs further investigation, not an assumption of inactivity. Search that month again using client names, project names and colleagues found in other months. Try alternate project names and relevant date-specific searches across sources. Do not let recent months dominate. Before building, revisit gaps across the entire year, especially earlier months. If evidence remains insufficient after these searches, use an unrated placeholder rather than inventing activity.
- The rating is your judgement of how much was going on that month compared with the others, from everything you found (meetings, emails, chats and files together). You do not need exact counts. Use a consistent relative scale: consider concurrent projects, milestones, meetings and deadlines. Spread ratings according to the evidence rather than forcing differences. Future months are unrated.
- The busiest month is the one with the highest rating and the quietest the one with the lowest. If two tie, pick the earlier one. A month that is not finished yet can be rated but never picked as busiest or quietest. Exclude unrated months from rankings.
- Busiest week: the week with the most going on, judged the same way. Compare several candidate weeks from different quarters before choosing; identify the actual overlapping projects, deadlines or incidents.

Across the whole year
- Before choosing the highlights, compare evidence across all four quarters. Look for project continuity, milestones, changes in responsibilities, challenges resolved and outcomes. Follow up on the most important findings using project-specific searches. A frequently mentioned project is not necessarily a completed project or the biggest achievement.
- For each major insight, establish internally what happened, what my contribution was, and why it mattered. For rankings and persona, compare plausible alternatives before choosing. Use specific evidence rather than generic descriptions or simply repeating meeting titles. Keep this reasoning internal; do not output a research report or ask for approval.
- Find: my role; what people asked me for most; the phrases I use most; my achievements; and praise, thanks or positive feedback I received from clients or colleagues.
- Clients and projects: list every distinct client and every distinct project you found, by name, including small jobs, support work and proposals. A client can have multiple projects, and a project can involve multiple clients. Count each distinct entity once in its own list. Consolidate aliases and duplicate names. The counts on the cards are the lengths of these two lists, never the size of a "top 5", and never a rounded figure such as "10+".
- Things delivered: list by name every concrete thing I delivered or completed (go-lives, migrations or cutovers finished, reports, assessments, workshops, presentations, handovers).
- Top clients and top projects: the ones that come up most often across the whole year, not the most recent. If two are close, pick alphabetically.
- Top collaborators: the colleagues from my own company who come up most often across my meetings, emails and chats over the whole year. If two are close, pick alphabetically by first name.
- How I communicate: my longest email thread, the latest-at-night message I sent, my most used emoji or reaction, the Teams chat or channel I am most active in, and the day of the week my calendar is usually fullest. For each, give the best real example you found. If one cannot be found, swap it for another real habit of mine.

Accuracy rules:
- Not everything needs a number. Outcomes, problems solved, things delivered and kind words are just as good as figures.
- Only use a number if you found it written in my data, or you counted items you actually retrieved and can name. Do not report yearly totals of emails, Teams messages or meetings: they cannot be counted reliably. Never fill a gap with a guess or a round number.
- No "~", no "roughly", no disclaimers on any card.
- If a fact is hard to find, search again using alternate terms and sources, then use the best supported observation or substitute a different real fact with an accurate label. Never invent statistics, quotations or activity. Rankings describe retrieved evidence, not exhaustive usage analytics. Prefer short, interesting observations over lengthy caveats. Do not turn missing data into a joke.

When the research is done, compile a FACT SHEET for your own working reference (do not output it or request approval): my role, the full list of clients with its count, the full list of projects with its count, the list of things delivered with its count, top 5 projects with clients, top 4 clients, top 5 collaborators, one line per quarter giving each month's main work and rating, the busiest and quietest month, the five communication facts, my top 3 phrases, my busiest week, my three biggest wins, and the best feedback I received. After completing the research completion check, build the page using only what is in the fact sheet. Include evidence for every card, including awards, persona and communication habits. Check that every month was investigated and that the client, project and deliverable inventories include earlier months before generating the HTML. Any fact or number used on more than one card must be identical everywhere.

STEP 2: CONTENT (exactly these 15 cards, in this order, with these labels)
1. COVER: my first name, my role, "{YEAR} Work Wrapped", and a one-line friendly roast of my year
2. THE YEAR AT A GLANCE: four highlight tiles, all built the same way: one big value, a plain label, and one short line in everyday words. All four values are the same size. Use exactly these four:
- "Clients": the count of the full client list
- "Projects": the count of the full project list
- "Things delivered": the count of the delivered list, with the line naming two or three of them
- "Busiest month": the month name, with the line saying what caused it
Do not use technical scores, percentages, storage sizes or other specialist metrics on this card.
3. THE YEAR BY MONTH: a bar chart with 12 month positions (Jan to Dec) showing how busy each month was, using the 1 to 10 ratings, with no numbers on the bars. Unrated or future months have a neutral outlined placeholder, not a zero rating. Mark exactly one busiest month (solid white bar, tagged "Busiest") and exactly one quietest month (tagged "Quietest"); if two months tie, pick one. Beside the chart, one tile for each of those two months with a funny line and the project that caused it.
4. TOP 5 PROJECTS: listed 1 to 5 from top to bottom, number 1 biggest and highlighted. For each: project name, client, and one concise sentence describing my specific contribution and, where supported, the outcome or purpose. Avoid generic descriptions that could fit any project.
5. TOP CLIENTS: my top 4 clients, listed 1 to 4. For each: client name, a horizontal bar showing roughly how much of my year they took (no percentages, no caption explaining the bars), and a funny "relationship status" (e.g. "Going steady", "It's complicated", "Just one more change").
6. THE YEAR IN FOUR QUARTERS: four tiles, Q1 to Q4. Each has a funny title for the quarter, one line on what happened, the main clients, and a heat level shown as one to five flame emoji.
7. TOP COLLABORATORS: my top 5 listed 1 to 5. For each: first name, a funny title for their role in my year (e.g. "Chief Quick-Chat Officer", "Partner in Migration Crime"), and the projects we shared. No thank-you messages.
8. THE GO-TO: three things people came to me for most this year, each with one short line describing a recognisable real example or recurring request.
9. CATCHPHRASE OF THE YEAR: my most overused phrase shown huge, with two runners-up. No counts.
10. INBOX AND TEAMS: how I communicate. Five tiles, using exactly these labels, each with a value and one short line: "Longest email thread" (the subject), "Latest message sent" (the time and what it was about), "Most used emoji", "Busiest Teams chat" and "Busiest day of the week". No totals on this card.
11. CHAOS MOMENT: my busiest week of the year. Show the dates, a funny headline, and a "what was on fire" list of the three or four things that all needed my attention that week, each on its own tile with a flame emoji. End with one line on how it turned out. No chart on this card.
12. AWARDS: three distinctive joke awards for me, each with a short line connecting the joke to a specific real event or recurring pattern. Avoid generic office humour.
13. BIGGEST WINS: my three biggest wins of the year, played straight, no jokes. Write each one so that a colleague from another team understands it straight away: a title saying what I achieved and for whom in plain words (for example "Moved all of a client's offices onto one Microsoft 365 setup"), then one line on why it mattered to the client or to us. A figure may appear in that second line as supporting detail, but never as the title, and never a bare score, percentage or technical unit on its own. Make them different kinds of win, for example something big delivered, a hard problem solved, and the best praise I received (a short real quote with the person's first name and client, if one exists).
14. WORK PERSONA: the big finish. Pick the best fit from this list: The Firefighter, The Architect, The Connector, The Deep Diver, The Translator, The Tinkerer, The Closer, The Calendar Tetris Champion. Show the persona name huge, two lines on why it fits me based on my real year, and three small tiles: "Superpower", "Kryptonite" and "Most likely to say" (a real phrase of mine).
15. THE POSTER: my whole year on one screen, designed to be screenshotted and shared. It is a recap of the cards before it, with nothing new. Above the grid, one header line: my first name, "{YEAR} Wrapped" and {COMPANY}. Then exactly these 14 tiles, each with a small label on top and a short value below, laid out as described under "Poster layout" in STEP 3:
- PERSONA: my persona name, very large, with one line on why (the white highlighted tile)
- the four highlight tiles from card 2, each with its value and label
- TOP PROJECTS: my top 3, numbered
- MY PEOPLE: my top client, and my top collaborator with their funny title
- THE YEAR: a mini bar chart of the 12 monthly ratings and nothing else (see "Poster layout")
- THE GO-TO: the number 1 thing people came to me for
- CATCHPHRASE: my most overused phrase
- INBOX: one fact from the Inbox and Teams card
- CHAOS WEEK: the dates and a three-word summary
- BEST AWARD: the award name
- BIGGEST WIN: the plain-words title of my number 1 win
Every value must be word for word the same as on its earlier card, shortened only if needed to fit. No extra tiles.

TONE: a friendly roast aimed at me only, kind about everyone else. Short punchy lines, no corporate language. Make the humour and headlines recognisably personal: use patterns from my actual year rather than generic workplace jokes. Each supporting line should add context, a reason, an outcome or a distinctive observation, not just repeat the headline. Aim for 12–24 words for substantive supporting lines where space allows; retain shorter text for the poster. Humour may exaggerate the presentation, never the facts.

CLARITY (a colleague who was not on the project must understand every tile at a glance)
- Use the card labels and tile labels given in this prompt, except when adapting to internal stakeholders or replacing an unsupported communication fact. Do not otherwise rename them or invent clever ones such as "activity fingerprint", "work DNA" or "emoji energy".
- Every figure says what was measured and for whom, in plain words. No bare technical units, scores or internal jargon as the main value of a tile. If a colleague from another team would have to ask "what does that mean?", rewrite it as a plain outcome or leave it out.
- No footnotes, captions or notes explaining how something was worked out (nothing like "editorial ratings" or "not billable hours").
- Do not show the same fact twice on one card.

STEP 3: DESIGN (follow exactly, so every Wrapped looks the same)
Overall feel: bold, colourful and modern, with striking typography, vivid gradients and playful visualisations. Never flat or corporate.

Colour
- Every card has its own vivid diagonal gradient (135deg). Cards 2 to 14 rotate through these in order: #5B21B6 to #DB2777, #1D4ED8 to #06B6D4, #7C3AED to #F97316, #BE185D to #F59E0B, #0F766E to #84CC16, #4338CA to #C026D3
- Card 1 (cover) and card 15 (poster) use the brand gradient {COLOUR_BRAND} to {COLOUR_BRAND_2}, with a soft glow of {COLOUR_ACCENT} in one corner
- Text is white except on solid white highlighted tiles and buttons, where it is dark. Other chart bars are white at 45% opacity.
- On screen, paint the active gradient exactly ONCE, on #stage. The html, body, shared header, cards container and card sections must have transparent backgrounds. Never paint a duplicate gradient on html or body: gradients drawn over different box sizes create a visible seam. The initial stage gradient is the cover gradient; showCard updates only #stage. Print is the sole exception, where each printed card has its own gradient.

Layout
- Default to content-driven sizing at every width, including embedded Copilot previews. Do not attempt to fill the preview frame. The host controls its own frame height; the generated document must not create artificial space to match it.
- Use the following screen CSS sizing contract (adapt selectors only if necessary): html, body { margin: 0; padding: 0; height: auto; min-height: 0; background: transparent; } * { box-sizing: border-box; } #stage { width: 100%; height: auto; min-height: 0; display: block; } .cards { height: auto; min-height: 0; } .card { display: none; } .card.active { display: grid; height: auto; min-height: 0; } .header, .cards, .card { background: transparent; }
- Do not set a fixed height or positive minimum height on the stage, cards container or active card. Do not use viewport-height units, height: 100%, flex-grow, stretch-to-fill rows, empty spacer elements, or JavaScript height calculations for these containers. The active card's content plus header and padding determines the document height. Hidden cards must occupy zero space.
- Keep the shared header in normal flow. Give the active card consistent padding (approximately 16–24px on narrow screens, 32–48px on wide screens). End the stage immediately after the final content plus bottom padding. Use normal grid gaps, not space-between or forced vertical centring on narrow screens.
- At 760px and wider, use a two-column grid for cards 2–14, with headline and supporting text on the left and tiles or chart on the right. At narrower widths stack the content. Let all rows size naturally. The cover and poster may use their own layout, but neither may introduce empty filler space.
- Do not use height-based container query units (cqh) because the stage is content-sized. Use width-based sizing or clamp with rem/vw and pixel bounds. Keep all text visible and wrapping naturally; never clip content to make a card fit.
- If the host reserves extra space below the HTML, leave that host-controlled area alone rather than painting a second gradient or adding a filler. The generated stage itself must have no blank tail or horizontal colour seam.
- Tiles: glass style, white at 14% opacity, background blur, 1px white border at 25% opacity, 24px rounded corners, soft shadow

Consistency
- Every card from 2 to 14 has the same structure. On the left: the label with its number (for example "02 / THE YEAR AT A GLANCE"), a headline of up to five words, and one supporting line. On the right: the tiles or the chart. Nothing else.
- Tiles of the same kind on a card are identical: same size, same padding, same font sizes, and the same order of label, value and line. Numbers that sit side by side are the same size.
- On the ranked lists (projects, clients, collaborators) item 1 is the one white highlighted tile. Other cards have no white tile unless this prompt asks for one.
- Each tile title on a list card starts with one small emoji. No giant decorative emoji anywhere except the cover.
- Grids never spill past the edge of the stage: use minmax(0, 1fr) columns and let long text wrap.

Poster layout (card 15)
- A CSS grid of 12 equal columns and 5 equal rows that fills all the space below the poster's header line, with no empty cells and no gaps of different sizes. Use exactly these grid areas:
  "persona persona persona persona persona persona h1 h1 h1 h2 h2 h2"
  "persona persona persona persona persona persona h3 h3 h3 h4 h4 h4"
  "projects projects projects projects people people people people year year year year"
  "goto goto goto phrase phrase phrase inbox inbox inbox chaos chaos chaos"
  "award award award award award award win win win win win win"
  (h1 to h4 are the four highlight tiles)
- Every tile stretches to fill its area, so tiles in the same row are the same height. Values in the same row are the same font size.
- THE YEAR tile: a grid of 12 equal columns that fills the tile's width. Each column holds one bar with its month initial centred directly beneath it (J F M A M J J A S O N D), so every letter lines up with its own bar. Bar heights follow the monthly ratings, from 10% to 100% of the chart height, so the differences are easy to see. The busiest month's bar is solid white and the others are white at 45% opacity. No other text in this tile.
- On narrow screens: two columns with auto-height rows, the persona tile across both columns, the rest in the order listed, and every tile tall enough for its text.

Type
- Font: "Segoe UI", system-ui, sans-serif
- Headlines: weight 900, size clamp(36px, 8vw, 110px), line height 0.92, letter spacing -0.04em
- Body: weight 600, 18 to 26px. Labels: small, uppercase, letter-spaced, 80% opacity.
- No text anywhere smaller than 12px, including chart labels
- Key numbers are shown huge

Header and navigation
- The same transparent header layout shows on every card, seamlessly integrated into its gradient. Row 1: 15 thin rounded progress segments (solid white for the current and preceding cards, 30% white for all following cards). On card 1 exactly one segment is solid; on card 4 exactly four are solid. Recalculate from the current index on every Back, Next or Start again action; do not retain visited state or fill all segments on load. Row 2: "{COMPANY} WORK WRAPPED / {YEAR}" in small capitals on the left; on the right, in this order, a Back button, the card number (for example "03 / 15") and a Next button.
- Back and Next are small pill buttons (Next solid white with dark text, Back glass style) and they live only in the header. Do not put navigation at the bottom of the card.
- Arrow keys work, and clicking the right half of a card goes forward, the left half goes back.

Charts: inline SVG or plain CSS only. Bars with rounded tops, three-letter month names below (Jan, Feb, Mar), no numbers on bars, no gridlines or axis lines. Keep Busiest and Quietest labels on one line; if a bar is too narrow, omit its tag and rely on the labelled summary tiles instead. Never split a word across lines. Bar heights must show the differences between months clearly.

Must work on a laptop and a phone.

STEP 4: ANIMATION (keep it calm: a few smooth moments, nothing that flickers)
Only these animations are allowed. Each runs once when its card appears.
- Card change: the whole new card fades in and moves up slightly, about 350ms, as one piece. Do not animate labels, headlines or tiles separately.
- The year by month: the bars grow from zero, together, in about 600ms.
- Top clients: the bars fill from left to right, together, in about 600ms.
- Work persona: the name cycles through the eight persona names like a slot machine for about 1.5 seconds, then lands on mine with one confetti burst. The names cycle inside a box of fixed width and height, on one line, with the font sized so the longest name fits, so nothing else on the card moves.
- Confetti appears only on the persona card: drawn on a canvas, about 60 pieces, falling and fading out once.

Rules that prevent flicker:
- Nothing may blink. No element is ever shown, hidden and then shown again. Do not use JavaScript to hide content after the page has drawn it and reveal it later.
- No count-up numbers, no items appearing one at a time, no staggered entrances, no pulsing, looping or bouncing, and no movement on hover.
- The background colour blobs are still, not drifting.
- Nothing may change the size or position of anything else on the card.
- If the device asks for reduced motion (prefers-reduced-motion), use no animation at all.

STEP 5: RELIABILITY AND NAVIGATION (mandatory; takes priority over layout and animation)
- Build one stage containing a shared, permanently visible header followed by a cards container. Place all 15 cards as sibling sections inside the cards container, not inside one another. Never place the header inside a card or an animated container.
- The header must contain actual HTML button elements with type="button", unique IDs backBtn and nextBtn, a visible card counter and 15 progress segments. Include this markup in the initial HTML; never generate or hide the header using JavaScript.
- Mark card 1 with class="card active" and all remaining cards with class="card" in the initial HTML. Use explicit screen CSS: .card { display: none; } .card.active { display: grid; }. No other selector, responsive rule or animation may override the visibility of inactive cards. Exactly one card is visible at every screen width. Do not implement a vertically stacked fallback or a separate empty cover spacer. Only print styles may reveal all cards.
- On initial load, card 1, header and Next button are immediately visible. Back is disabled. The counter reads 01 / 15 and only the first progress segment is solid white. No script is needed to display this initial state.
- Put a small, independent navigation script after the stage markup, before any animation script. Use a single zero-based currentIndex variable and a showCard(index) function. Query the actual card elements and header controls once. In showCard, update each card's active class, update the counter and progress segments, update Back disabled state and Next label, and update the stage background to match the selected card. Call showCard(0) on initialisation. Use addEventListener for the Back and Next buttons; Next wraps from card 15 to card 1 and Back never goes below card 1. Arrow keys and optional card-half clicks call the same function; exclude clicks on buttons or other controls from card-half navigation.
- Keep the header in normal flow, above the card content, with position: relative and a higher z-index than decorations. Use pointer-events: none on decorative layers and canvas. Never hide the header at narrow widths or through animation. The controls must remain visible and usable at approximately 560px preview width and on phones.
- Give the stage a single gradient for the active card, with transparent header and card backgrounds on screen. Update the stage background directly inside showCard; the gradient on initial load is the cover gradient. Do not make gradient changes responsible for controlling visibility or sizing. Do not insert empty sections or elements to fill the preview.
- At every screen width let the active card determine the natural document height. Do not set stage height in JavaScript or use invisible cards to determine height.
- Animations are optional enhancements in a separate script. Never depend on animation events, timers, opacity changes or a successful animation to display content or enable navigation. If necessary, omit all animations to deliver a reliable experience. Respect reduced motion.
- Do not use localStorage, sessionStorage, alert, external dependencies or network access. The complete document must end with </html>.
- Before responding, inspect the code for matching IDs and selectors, correct DOM nesting, initial card visibility and button event handlers. Verify by reasoning through the sequence 1 -> 2 -> 1 -> ... -> 15 -> 1, including progress updates and narrow-screen CSS. Do not claim actual browser testing unless performed.

STEP 6: PRINTING
- Keep the Back and Next navigation buttons on screen. Do not add controls or messages for saving, exporting, sharing or printing.
- Add print styles (@media print) so that printing the page from a browser gives one card per page, 15 pages in order:
  - @page size 1600px 900px, margin 0
  - override the screen visibility rules only inside @media print (use .card { display: grid !important; }); every card is shown, not just the active one, each with its own gradient, exactly 1600px wide and 900px tall, position relative, with a page break after it
  - the stage loses its fixed height and its overflow: hidden, so the cards flow down the page one after another
  - backgrounds and colours are kept: print-color-adjust: exact (and -webkit-print-color-adjust: exact) on everything
  - hide the whole header and the confetti canvas
  - all animations and transitions are off, and every element is at full opacity with no transform, so each card shows its finished state

YOUR REPLY, in this order:
1. The page itself, delivered in the way that suits where you are running:
   - If you are Copilot in SharePoint creating an HTML page, create the page directly in this site, titled "[my first name] {YEAR} Work Wrapped".
   - If you are Copilot Cowork, save the page to my OneDrive output folder as a file named [my first name]_{YEAR}_Work_Wrapped.html.
   - Otherwise (Copilot Chat), output the complete HTML in one code block directly in the chat so it can be previewed. Do not create or save a file, do not run Python or any code tool to write it, and do not give me a download link or a "sandbox:" path.
2. A TEAMS POST: a ready-to-paste message of 8 short lines that shares my year in plain text. Line 1 is "My {YEAR} Work Wrapped". Then one line each, starting with a fitting emoji, for: my persona, my top 3 projects, my top client, my busiest month, my catchphrase, my best award, and my biggest win. Use the same wording as the poster. Put it in its own code block so it is easy to copy.
3. One sentence saying it is ready.
Before replying, silently check all 15 cards for consistent facts, specific evidence-backed supporting lines, full month coverage where evidence permits, a single gradient painted only on #stage, no fixed or minimum screen heights, no blank tail after the final tile, compact mobile spacing, correct progress state and complete HTML. Correct any issues you can identify in the code. Do not claim browser testing unless performed.
Nothing else: no research report, fact sheet, approval checkpoint, explanation of the code or notes about the numbers. Complete the HTML in this response. In Copilot Chat, the inline HTML code block is mandatory; do not substitute an attachment or file link.
```

## Description

The prompt has two halves.

**Research first.** Copilot searches each month separately across your calendar, sent emails, Teams chats and files, follows up on weak months, and compares the whole year before choosing highlights. This stops recent months taking over the story. Strict accuracy rules ban guessed or rounded numbers ("~400 emails"), so counts come only from things Copilot actually found and can name.

**Then the page.** A fixed set of 15 cards, a fixed colour scheme and a detailed layout and navigation spec aim to make every Wrapped look similar and work on a laptop and a phone. You can print the page to get one card per page.

## Contributors

[Tanel Vahk](https://github.com/tvahk)

## Version history

Version|Date|Comments
-------|----|--------
1.0|December 07, 2026|Initial release

## Instructions

1. Copy the prompt above.
2. Optional: change the settings at the top - `COMPANY`, `YEAR` and the three brand colours. Leave `AUTO` to let Copilot work out your company and the current year.
3. Paste it into Microsoft 365 Copilot (Work mode). Depending on where you run it:
   - **Copilot Chat** - you get the HTML in a code block. Use the preview, or copy the code into a `.html` file and open it in a browser.
   - **Copilot Cowork** - it saves `[first name]_[year]_Work_Wrapped.html` to your OneDrive.
   - **Copilot in SharePoint** - it can create the page directly in the site.
4. Click through the cards with Back and Next (or the arrow keys). If something looks wrong, ask Copilot to fix that card.
5. Check every card for accuracy and sensitive details before you share the poster or the Teams post.

### Make it your own

- Use your own brand colours in `COLOUR_BRAND`, `COLOUR_BRAND_2` and `COLOUR_ACCENT`.
- Swap the persona list in card 14 for personas that fit your team.
- Ask for a recap of a single quarter or project instead of the whole year.
- Not client-facing? The prompt already switches clients to internal teams or stakeholders.

## Prerequisites

- A [Microsoft 365 Copilot](https://learn.microsoft.com/microsoft-365-copilot/) licence with access to your work data (Work IQ).
- Optional: [Copilot Cowork](https://learn.microsoft.com/en-us/copilot/cowork-overview) or Copilot in SharePoint, if your organisation has them.

## Known limitations

- Layout and visual quality vary between runs and between Copilot experiences. The design spec reduces this but can't remove it.
- Search results may not cover the whole year. Mailbox size, retention policies and search limits can leave gaps, especially in earlier months.
- Rankings (top projects, clients, collaborators) describe what Copilot found, not complete usage analytics.
- Very long prompts can hit limits in some Copilot experiences. If the reply stops early, ask Copilot to continue, or run it again.
- The Copilot Chat preview may show the page at a smaller size than a browser does. Save it as an `.html` file for the best view.

## Help

This is a volunteer-maintained community sample, not a Microsoft product. Assistance is provided on a best-effort basis without official product support or a service-level agreement. See the [support policy](https://github.com/pnp/copilot-prompts/blob/main/SUPPORT.md).

Search [issues related to this sample](https://github.com/pnp/copilot-prompts/issues?q=label%3A%22sample%3A%20m365-workiq-work-wrapped%22) or [create an issue](https://github.com/pnp/copilot-prompts/issues/new/choose) to report a problem or suggest an improvement.

## Disclaimer

**SAMPLES AND DOCUMENTATION ARE PROVIDED AS-IS WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING WARRANTIES OF FITNESS FOR A PARTICULAR PURPOSE, MERCHANTABILITY, OR NON-INFRINGEMENT.**

![](https://m365-visitor-stats.azurewebsites.net/copilot-prompts/copilotprompts-prompt-m365-workiq-work-wrapped)
