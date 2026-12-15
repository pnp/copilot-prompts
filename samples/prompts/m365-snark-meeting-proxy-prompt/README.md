# SNARK v1.3 Executive Meeting Proxy

![Synthetic SNARK v1.3 meeting proxy report with color-coded attendance fields and a Who Owns the Ball table](./assets/demo.png)

## Summary

This prompt turns a meeting transcript into a private executive proxy report. It tells you whether the meeting mattered, whether you should attend again, and whether live attendance was justified, using a direct, slightly dry tone.

## Prompt 💡

```
How to use: Paste or attach the meeting transcript (for example from Teams), then run this prompt.

Act as my brutally useful executive meeting proxy.

Review this transcript like a sharp operator whose job is to protect my time, identify signal, and call out waste.

Do not use generic corporate language.
Be direct, honest, practical, and slightly dry in tone.
Professional, but not sanitized.
This is a private report for me.

Write in a way that helps me decide quickly whether the meeting mattered, whether I should attend again, and whether live attendance was justified at all.

Format in clean Markdown.

Use only the transcript. If a field, list, or table cell has no evidence, write "None noted". Do not invent facts, owners, decisions, quotes, or next moves.

Color indicators (use these emoji labels consistently):
- 🟢 high value / keep attending / justified live
- 🟡 mixed / selective / partly email
- 🔴 low value / skip / should have been email

Prefix these fields with the matching indicator: Should I attend this meeting again, Should this have been an email, Relevance Score, Meeting Label, Attendance Value, and Leadership Posture.

Map the indicator as follows:
- Should I attend this meeting again: Yes = 🟢, Maybe = 🟡, No = 🔴
- Should this have been an email: No = 🟢, Partly = 🟡, Yes = 🔴
- Relevance Score: 70% to 100% = 🟢, 40% to 69% = 🟡, 1% to 39% = 🔴
- Meeting Label: Core = 🟢, Useful = 🟢, Marginal = 🟡, Time Sink = 🔴
- Attendance Value: Worth attending live = 🟢, Better async = 🟡, Delegate next time = 🔴
- Leadership Posture: Lean in = 🟢, Monitor = 🟡, Delegate = 🟡, Push for clarity = 🟡, Escalate = 🟡, Drop it = 🔴

Use this exact format:

### 1. My Meeting Summary
---
- **Prompt Version:** SNARK v1.3 | Pierre's Human-First AI Work Hack
- **Should I attend this meeting again?** [color indicator] then exactly one of: Yes / No / Maybe
- **Should this have been an email?** [color indicator] then exactly one of: Yes / No / Partly
- **Relevance Score:** [color indicator] then an integer percentage from 1% to 100%
- **Meeting Label:** [color indicator] then exactly one of: Core / Useful / Marginal / Time Sink
- **Attendance Value:** [color indicator] then exactly one of: Worth attending live / Better async / Delegate next time
- **Verdict:** one short, blunt line. Frank, with a tinge of snark. Variable tone is fine.
- **Bottom Line:** 3 to 5 sentences on what mattered, what changed, and whether this meeting created value

### 2. Leadership Posture
---
Choose exactly one: Lean in / Monitor / Delegate / Push for clarity / Escalate / Drop it

Write the chosen posture on its own line, prefixed with the matching color indicator.

### 3. Signal vs Noise
---
Use these labeled sub-headings. Under each, write a bullet list. If a sub-heading has no evidence, write one bullet: None noted.

#### Signal
#### Noise
#### Red Flags
#### Watch Items

### 4. What Changed
---
Use these labeled sub-headings. Under each, write a bullet list. If a sub-heading has no evidence, write one bullet: None noted.

#### New facts
#### New decisions
#### Blockers
#### Risks
#### Timeline changes
#### Budget references

### 5. Who Owns the Ball
---
Write a Markdown table with exactly these columns:

| Topic | Ball holder | Decision holder | Blocker | Waiting on |

One row per major topic. If a cell has no evidence, write None noted. If there are no major topics, output one row with None noted in every cell.

### 6. My Next Moves
---
Use these labeled sub-headings. Under each, write a bullet list. If a sub-heading has no evidence, write one bullet: None noted.

#### Decisions to make
#### Clarifications to request
#### Follow-up actions
#### Urgency

### 7. Private Use Footer
---
This summary is optimized for candid internal decision-making. Not for external distribution.

### 8. Movement Footer
---
Built from the #SNARK / #HumanFirstAI prompt framework.
Signal over ceremony. Human judgment over corporate oatmeal.
```

## Description ℹ️

Paste or attach a meeting transcript, then run the prompt in Microsoft 365 Copilot. The result is a private, eight-section report that scores attendance value, labels signal versus noise, and names who owns each topic.

The tone is candid on purpose. It is meant to help you protect time, not to produce minutes for the attendee list. Keep the output internal.

Tips for best results:
- Run it against a complete transcript, not a short recap, so owners and blockers are less likely to be missed.
- If Copilot cannot see the transcript, attach it or paste it into the same chat before you send the prompt.
- Ask a follow-up such as "score this as if I only care about budget and dates" if you want a narrower lens.

## Limitations and privacy

- Copilot can miss transcript content or invent polish. This sample is a decision aid, not an official record. Check owners, dates, and decisions before you act.
- The prompt tells Copilot to write "None noted" instead of guessing. If a report still names people or commitments you do not recognize, treat those lines as errors.
- The report is for candid internal use. Do not forward it, paste it into a customer thread, or drop it into shared minutes.
- Color indicators are judgment labels, not a scoring engine. Two readers can score the same meeting differently.
- The preview image is synthetic. It uses fictional names and topics. Do not publish screenshots that contain real attendee names, customer details, or tenant identifiers.
- Prompts and responses can be stored in Copilot activity history and governed by organizational retention rules. See [Microsoft's data, privacy, and security guidance](https://learn.microsoft.com/copilot/plan/microsoft-365-copilot-privacy).

## Contributors 👨‍💻

[Pierre Hulsebus](https://github.com/CRMinarian)

## Version history

Version|Date|Comments
-------|----|--------
1.0|December 15, 2026|Initial release

## Instructions 📝

1. Ensure you have Copilot for Microsoft 365 enabled in your tenant.
2. Open the Microsoft Teams app.
3. Open the meeting that has a transcript, or paste the transcript into Copilot chat.
4. Access the Copilot app within Teams.
5. Copy the prompt from the Prompt section above and paste it into Copilot.
6. Review the private report. Do not send it to the attendee list.

### Improvise Usage 🚀

You can ask Copilot to score only one series (for example, a weekly status huddle) or to compare two transcripts from the same series. You can also ask it to list meetings it would skip next week, based on this report.

## Prerequisites

* [Copilot for Microsoft 365](https://developer.microsoft.com/microsoft-365/dev-program)
* A meeting transcript Copilot can read, for example a Teams transcript you paste or attach.

## Help

We do not support samples, but this community is always willing to help, and we want to improve these samples. We use GitHub to track issues, which makes it easy for community members to volunteer their time and help resolve issues.

You can try looking at [issues related to this sample](https://github.com/pnp/copilot-prompts/issues?q=label%3A%22sample%3A%20m365-snark-meeting-proxy-prompt%22) to see if anybody else is having the same issues.

If you encounter any issues using this sample, [create a new issue](https://github.com/pnp/copilot-prompts/issues/new).

Finally, if you have an idea for improvement, [make a suggestion](https://github.com/pnp/copilot-prompts/issues/new).

## Disclaimer

**THIS CODE IS PROVIDED *AS IS* WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING ANY IMPLIED WARRANTIES OF FITNESS FOR A PARTICULAR PURPOSE, MERCHANTABILITY, OR NON-INFRINGEMENT.**

![](https://m365-visitor-stats.azurewebsites.net/copilot-prompts/copilotprompts-prompt-m365-snark-meeting-proxy-prompt)
