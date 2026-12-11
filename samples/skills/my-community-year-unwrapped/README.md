# My Community Year Unwrapped

![Screenshot of the My Community Year Unwrapped skill in use](./assets/demo.png)

This skill creates an end-of-year **community impact recap** from your Microsoft 365 activity.
It produces a 60-second vertical video, a matching LinkedIn carousel, a suggested LinkedIn post,
and a sourced summary table.

## Scope

- Focuses on community contributions in the current year (talks, labs, calls, meetups, MVP activities, videos, reach, and travel-linked event cities).
- Builds only communication assets (`output/` files); it does not post or publish on your behalf.
- Uses sensitivity-aware rules so confidential content is never exposed.

## Role of the skill

The skill acts as a **community storyteller and evidence-based aggregator**:
- consolidates signals from different sources,
- de-duplicates overlapping records,
- computes trustworthy totals,
- turns validated data into ready-to-share visuals and text.

## How it works (briefly)

1. Resolves your profile identity and current-year window.
2. Collects community evidence across Microsoft 365 data sources.
3. Normalizes, de-duplicates, and computes metrics with the included scripts.
4. Asks once for visual assets (photos/logos and soundtrack preference).
5. Renders video + carousel + post, then runs output checks before delivery.

## How it relies on Work IQ

Work IQ is the grounding layer for this skill. It uses Work IQ data access to read mailbox, calendar, Teams, and file signals so numbers and highlights are sourced from real activity. The skill is **read-only** toward M365 data (no send/move/delete/update actions), and only generated deliverables are written locally.

## Contributors

[Paolo Pialorsi](https://www.linkedin.com/in/paolopialorsi/)

## Version history

Version|Date|Comments
-------|----|--------
1.0|December 11, 2026|Initial release

## Instructions

1. Download [SKILL.md](./SKILL.md) and all related files 
2. Compress them into `my-community-year-unwrapped.zip`, ensuring `SKILL.md` is at the root of the archive and not inside a nested folder
3. Open [Microsoft 365 Copilot Chat](https://m365.cloud.microsoft/chat) and sign in
4. Select Cowork in the new Copilot Home
5. Under **Plugins**, select **Add**, then select **Upload**
6. Select and upload the file `my-community-year-unwrapped.zip`
7. Say: *"create my community year unwrapped video"*

## Disclaimer

**THIS CODE IS PROVIDED *AS IS* WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING ANY IMPLIED WARRANTIES OF FITNESS FOR A PARTICULAR PURPOSE, MERCHANTABILITY, OR NON-INFRINGEMENT.**

---
![](https://m365-visitor-stats.azurewebsites.net/copilot-prompts/copilotprompts-skill-my-community-year-unwrapped)
