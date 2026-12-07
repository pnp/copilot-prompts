# Work Unwrapped 2026

![Work Unwrapped 2026 carousel cover with neon ribbons, oversized lettering, and a powered by Work IQ caption](./assets/demo.png)

## Summary

Turn your work year into an album-inspired, 60-75 second vertical video and a LinkedIn carousel. This prompt uses available Work IQ evidence to celebrate meetings, inbox activity, collaboration, recurring projects, and Copilot habits with affectionate office humor.

> [!IMPORTANT]
> Generated outputs can include coworker names, profile photos, internal filenames, and confidential work details. Review every frame, carousel image, and companion note before sharing. Obtain any necessary permissions, remove sensitive information, and follow your organization's information protection policies. Do not publish the source links in the companion note without reviewing them.

## Prompt

```text
Create a 60–75 second vertical year-in-review video called “WORK UNWRAPPED 2026,” starring me and powered by Work IQ. Cover January 1 through today.

Make it feel like my work year dropped an album. The tone is playful, a little sarcastic, and affectionate about the absurdity of office life. Roast the calendar and the inbox. Keep coworkers in on the joke.

Use the attached wrapped.mov as a visual reference. Bring over the near-black canvas, flowing iridescent ribbons, punchy color changes, oversized animated numbers, glossy 3D objects, and suspenseful setups followed by quick reveals. Give Work Unwrapped its own title treatment, original artwork, and color palette of electric violet, acid lime, hot coral, and cyan. Use 9:16 framing, large mobile-readable type, and one main idea per card. Hold each reveal long enough to read it. The video should work with sound off, too.

Check which metrics you can substantiate and what date range each source covers. Deduplicate records where needed. Use exact counts only when the available evidence supports them. Label partial counts and estimates on screen. If a number can’t be supported, swap in a verified highlight or skip that card. Keep source links, coverage dates, and counting rules in a short companion note.

Build the video around these cards, in this order.

1. WORK UNWRAPPED

   Opening line: “You had a busy year”

   Flash a few original visuals: a spinning calendar tile, an overflowing envelope, and a glowing Teams-style call button.

2. THE MEETING MARATHON

   Reveal the number of meetings I attended if attendance is verifiable. If only calendar entries are available, use “meetings on your calendar” and exclude canceled and declined events where possible.

   Optional second beat: “Your busiest meeting day was [date].” Use it only if the underlying coverage supports the ranking.

3. COULD’VE BEEN AN EMAIL

   Subtitle: “The unofficial office statistic.”

   Count likely candidates only if meeting summaries or notes support that judgment. Look for one-way status updates with no recorded decision or discussion. If there’s too little evidence, use a quick joke card with no count: “Somewhere, an email is wondering what could’ve been.”

   Keep individual meeting titles and organizers off this card.

4. INBOX INCOMING

   Reveal the number of emails received if the mailbox data supports an aggregate count. Add the busiest inbox day or month if you can verify it.

   Caption: “And somehow, there was still a follow-up.”

5. YOUR TOP TRACK

   Do a quick “And your #1 track was…” countdown.

   Reveal an original album cover titled “Incoming Call (Teams Remix)”. "Microsoft Teams feat. Your Calendar.” This is a scripted joke. Give it zero play-count claims.

   Drop in one short Teams incoming-call sting if I’ve supplied the audio or it’s available for use. Otherwise, make an original notification-style cue and caption it “[incoming Teams call].”

6. MOST PLAYED TOGETHER

   Reveal up to five top collaborators, using a consistent, explainable signal such as shared document activity or direct Teams interactions. Name the signal in the companion note. Use first names and their profile picture.

   Caption: “Every good album has guest artists.”

7. HEAVY ROTATION

   Reveal how many distinct files I edited or coauthored if supported. Feature up to three recurring files or projects based on observable activity. Use short, share-safe labels if filenames contain confidential details.

   Caption: “You opened it for one quick edit.”

8. YOUR AI GREATEST HIT

Set up the reveal with “Of all the things you asked Copilot, one kept coming back…”

Review my own Cowork requests and any other Copilot prompt history you can access from January 1, 2026 through today. Group requests by what I wanted Copilot to do, such as turning meeting notes into next steps, creating demos, polishing drafts, or building slides. Treat follow-ups within one task as part of that request so a long conversation doesn’t dominate the result.

Reveal the most recurring request as a punchy track title. Write a short caption that makes the habit recognizable.

9. THE ENCORE

   End with a screenshot-ready recap of three or four verified highlights, then close with “See you next year. The recurring invite is already on your calendar.”

   Keep coworker names, internal file names, and confidential project details off the recap card.

Deliver a finished 1080 × 1920 MP4 if video. Also put this in a LinkedIn Carousel format with images.
```

## Description

The nine-card sequence treats a work-year recap like an album release, with dramatic reveals, original artwork, and mobile-readable captions. Evidence rules distinguish calendar entries from confirmed attendance, label partial counts, avoid unsupported rankings, and group Copilot follow-ups into tasks rather than inflating request counts.

Expected deliverables are a 1080 x 1920 MP4, carousel images, and a short companion note documenting source links, date coverage, and counting rules.

## Example output

The contributor supplied a 74-second, 1080 x 1920 video and a 14-page carousel PDF. The cover above and the joke card below are selected pages from that carousel. The complete video and PDF are intentionally not included because they contain coworker information and work activity details. These previews illustrate the visual style, not an independently verified audit of the underlying metrics.

![Coral carousel card reading Somewhere, an email is wondering what could have been, with no unsupported meeting count](./assets/couldve-been-an-email.png)

## Contributors

[April Dunnam](https://github.com/aprildunnam)

## Version history

Version|Date|Comments
-------|----|--------
1.0|December 02, 2026|Initial release

## Instructions

1. Open Microsoft 365 Copilot or Copilot Cowork in an environment with Work IQ access and tools capable of generating video and images.
2. Attach a visual reference you have the right to use, named `wrapped.mov`. This reference is not included in the sample. If you have no reference, remove that sentence before running the prompt and retain the written visual direction.
3. Copy the prompt above into a new task. The supplied version covers January 1, 2026 through the day you run it; update the title and both year-specific references when adapting it for another year.
4. Allow access only to the work sources you are authorized to use. Check the companion note for actual coverage dates, deduplication rules, partial counts, and the signal used to rank collaborators.
5. Review the video with sound off and check that each reveal is readable. Confirm the MP4 dimensions and duration, and request individual carousel images if the tool returns only a PDF.
6. Review all deliverables for accuracy, permissions, and sensitive information before publishing. Keep the companion note private if it contains internal source links.

## Prerequisites

- [Microsoft 365 Copilot](https://copilot.microsoft.com/) with the appropriate license, organizational permissions, and Work IQ access to relevant work data.
- [Copilot Cowork](https://learn.microsoft.com/en-us/copilot/cowork-overview), if using that experience; availability and tool access depend on your environment.
- Video rendering and image generation tools available in the chosen experience. Work IQ provides grounding, not a guarantee of MP4 or carousel export.
- An authorized visual reference and, optionally, audio you have permission to reuse.

## Known limitations

- Search results, retention policies, mailbox contents, and accessible activity history may cover only part of the year. A returned list is not necessarily a complete aggregate or sufficient evidence for a busiest-day ranking.
- Calendar acceptance does not prove attendance. A file's creator or last-modified field alone does not establish a complete edit or coauthoring history.
- Cowork and other Copilot prompt histories may not be accessible. If they cannot support a recurring-request ranking, omit that reveal or use a supported highlight; do not infer private history.
- Profile photos may be unavailable or unsuitable for public reuse. Omit unavailable photos rather than inventing likenesses, and remove names or photos when you lack permission to publish them.
- Output formats and fidelity depend on the tools available. Some experiences can provide only a storyboard, still images, or a PDF, not a finished video; do not treat those as a completed MP4.
- The visual reference and Teams audio are not distributed with this sample. Use original artwork and notification sounds unless you have rights to the supplied assets.

## Help

This is a volunteer-maintained community sample, not a Microsoft product. Assistance is provided on a best-effort basis without official product support or a service-level agreement. See the [support policy](https://github.com/pnp/copilot-prompts/blob/main/SUPPORT.md).

Search [issues related to this sample](https://github.com/pnp/copilot-prompts/issues?q=label%3A%22sample%3A%20m365-work-unwrapped-2026%22) or [create an issue](https://github.com/pnp/copilot-prompts/issues/new/choose) to report a problem or suggest an improvement.

## Disclaimer

**SAMPLES AND DOCUMENTATION ARE PROVIDED AS-IS WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING WARRANTIES OF FITNESS FOR A PARTICULAR PURPOSE, MERCHANTABILITY, OR NON-INFRINGEMENT.**

![](https://m365-visitor-stats.azurewebsites.net/copilot-prompts/copilotprompts-prompt-m365-work-unwrapped-2026)
