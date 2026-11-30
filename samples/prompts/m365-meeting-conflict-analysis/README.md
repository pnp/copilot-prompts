# 🔍📅Meeting conflict analysis in your calendar

![Calendar conflict report showing an overlapping meeting pair and highlighted meeting rows](./assets/demo.png)

## Summary

This prompt reviews your work calendar for a specified date or date range and presents overlapping meetings in a conflict summary for manual review.

## Prompt 💡

Review my calendar for [today] and identify any conflicting or overlapping meetings. Ensure that you read the full meeting invite details to extract the agenda/description and the list of attendees.

At the very top of the response, display a clear message showing whether conflicts exist and the total number of conflicts. Use one of the following formats depending on the result:
- “Found X conflict(s)”
- “✅ You are all good – No meeting conflicts found”

Create a table with the following columns: 

Meeting Name | Date & Time | Agenda Summary (if available) | Organiser | Conflict Status

For any meeting that has a conflict, add 🟧 at the beginning of every cell in that row for easy visibility. If there are no conflicts, indicate ✅ at the beginning of the first cell of "Meeting Name" only.

On top of the table, provide a short summary listing only the conflicting meetings (no recommendations). If there are no conflicts, don't include this information.​‌


## Description ℹ️

Identify overlapping meetings in your work calendar with meeting context and organisers. Use the report for daily or weekly planning and manual review of potential double-bookings.

The report uses a summary, a Conflict Status column and visual indicators. It is an analysis sample, not an automatic rescheduling tool, and it does not guarantee that every calendar event was retrieved. The screenshot illustrates one overlapping pair affecting two meetings; its crop does not show the requested Conflict Status column.

## Contributors 👨‍💻

[Sohna Sukumaran Hemalatha](https://github.com/sohna-sh)

LinkedIn - [Sohna Sukumaran Hemalatha](https://www.linkedin.com/in/sohna-s-h/)

## Version history

Version|Date|Comments
-------|----|--------
1.1|November 30, 2026|Corrected documentation and metadata inconsistencies; clarified prerequisites and limitations; added privacy guidance
1.0|October 18, 2026|Initial release

## Instructions 📝

1. Sign in to Microsoft 365 Copilot with your authorised work account and confirm the prerequisites below.
2. Open Copilot Chat in the Microsoft 365 Copilot app, browser or Teams.
3. Select the Work IQ tab for work-data access, where available. Interface labels and availability may vary.
4. Copy and paste the prompt, replacing [today] with the date or date range to review.
5. Check the interpreted dates, timezone and event coverage against your calendar. If these are unclear, ask a follow-up question before relying on the report.
6. (Optional) Use [scheduled prompts or tasks](https://learn.microsoft.com/copilot/manage/scheduled-prompts) to run the review regularly where available. Keep a relative date such as "today" for a daily review and review each run's limitations. Legacy Power Platform scheduled prompts retire on December 31, 2026; recreate them as scheduled tasks if needed.

### Improvise Usage 🚀

You can customize this prompt and replace [today] with a specific date, tomorrow, this week, next week or any custom date range.

## Prerequisites

* A Microsoft 365 Copilot license and an authorised organisational account with access to your work calendar. Generic or personal Copilot access alone is not sufficient for this work-calendar scenario.
* Work-data access in your organisation's Copilot experience, subject to tenant permissions and policies.
* A known calendar timezone and a clear date or date range.

## Limitations and privacy

* Copilot retrieval can be incomplete and generated responses can be inaccurate. This sample is a review aid, not an authoritative availability check or a compliance certification. Verify the output in your calendar.
* The prompt does not define timezone handling, overlap boundaries, conflict counting, recurring events, or treatment of cancelled, declined, Free and all-day events. Clarify these in a follow-up when relevant. Back-to-back meetings are not time overlaps; check start and end times rather than relying only on the reported count.
* The prompt does not require an incomplete-data warning. Do not interpret a "No meeting conflicts found" response as proof of availability when access or retrieval is incomplete. Verify the requested range and event coverage manually.
* The visual instruction for non-conflicting rows in a mixed report is ambiguous. Use the Conflict Status text and actual meeting times rather than colour or icons alone.
* The prompt requests full invite details and attendee lists, although the table has no attendee column. These details may include personal or confidential information. Use only authorised calendar access, avoid reproducing unnecessary details, and consider whether your organisation permits this analysis before running it.
* Access to a meeting does not imply permission to share its contents. Follow your organisation's information protection and sharing policies; omit sensitive meeting titles or agendas from any report you redistribute.
* Prompts and responses can be stored in Copilot activity history and governed by organisational retention and compliance controls. See [Microsoft's data, privacy and security guidance](https://learn.microsoft.com/copilot/plan/microsoft-365-copilot-privacy).
* Use synthetic data for public examples. Before posting an issue or screenshot, remove names, email addresses, customer details, confidential agendas, meeting links and tenant identifiers.

## Help

We do not support samples, but this community is always willing to help, and we want to improve these samples. We use GitHub to track issues, which makes it easy for community members to volunteer their time and help resolve issues.

You can try looking at [issues related to this sample](https://github.com/pnp/copilot-prompts/issues?q=label%3A%22sample%3A%20m365-meeting-conflict-analysis) to see if anybody else is having the same issues.

If you encounter any issues using this sample, [create a new issue](https://github.com/pnp/copilot-prompts/issues/new).

Finally, if you have an idea for improvement, [make a suggestion](https://github.com/pnp/copilot-prompts/issues/new).

## Disclaimer

**THIS CODE IS PROVIDED *AS IS* WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING ANY IMPLIED WARRANTIES OF FITNESS FOR A PARTICULAR PURPOSE, MERCHANTABILITY, OR NON-INFRINGEMENT.**

---
![](https://m365-visitor-stats.azurewebsites.net/copilot-prompts/copilotprompts-prompt-m365-meeting-conflict-analysis)