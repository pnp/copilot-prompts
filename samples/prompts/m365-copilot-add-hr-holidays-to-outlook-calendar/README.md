# 📅 Automatically add HR holidays to Outlook calendar using Microsoft 365 Copilot

![Demo of adding HR holidays to Outlook calendar using Microsoft 365 Copilot](./assets/demo.png)

## Summary

Simplify annual holiday planning by using Microsoft 365 Copilot to extract holidays from HR-provided PDF documents and automatically add them to your Outlook calendar.

## Prompt 💡

Review the attached HR holiday calendar PDF files and add the applicable holidays to my Outlook calendar.

Follow these instructions:

- Extract the holiday name, date, year, location, and holiday category from the attached files.
- Include only holidays applicable to my work location.
- Create each holiday as an all-day calendar event.
- Use the event title format: "Holiday – [Holiday Name]".
- Set the availability status to "Out of Office".
- Set the reminder to "None".
- Do not invite any attendees or send meeting invitations.
- Exclude optional or restricted holidays unless I explicitly select them.
- Check my existing calendar to avoid duplicate entries.
- Do not modify or delete any existing calendar events.

Before creating the events, present a summary table containing the holiday name, date, day of the week, and holiday category for my confirmation.

Once I approve, create the events in my Outlook calendar and provide a summary of successfully added, skipped, and failed entries.

If any information is missing or ambiguous, ask me for clarification before proceeding.

## Description ℹ️

Organizations typically share annual holiday calendars through PDF documents at the beginning of each year. Employees often need to manually review these documents and create corresponding events in their Outlook calendars.

This prompt helps automate the process using Microsoft 365 Copilot. It extracts relevant holidays from HR-provided documents, filters them based on the employee's work location, prevents duplicate calendar entries, and creates all-day events after user confirmation.

This improves productivity, reduces manual effort, and helps employees plan their meetings, availability, and work schedules effectively.

## Contributors 👨‍💻

[Nanddeep Nachan](https://github.com/nanddeepn)

## Version history

Version|Date|Comments
-------|----|--------
1.0|December 23, 2026|Initial release

## Instructions 📝

1. Make sure you have Microsoft 365 Copilot in your tenant.
2. Open Microsoft 365 Copilot.
3. Attach the annual holiday calendar PDF shared by your HR department.
4. Copy and paste the above prompt.
5. Specify your work location if requested by Copilot.
6. Review the extracted holidays presented in the summary table.
7. Confirm the holidays to be added to your Outlook calendar.
8. Review the final summary and verify the calendar entries.

### Improvise Usage 🚀

You can extend this prompt to handle various calendar management scenarios:

- Process multiple holiday calendars for different countries or office locations.
- Include selected optional or restricted holidays.
- Add company-wide events, wellness days, and organizational shutdown periods.
- Identify upcoming long weekends to plan personal vacations.
- Identify existing meetings that conflict with upcoming holidays.
- Generate a monthly summary of upcoming holidays.
- Extract important dates from academic calendars, training schedules, or corporate event documents.

## Prerequisites

* [Microsoft 365 Copilot](https://www.microsoft.com/microsoft-365/copilot)
* Microsoft Outlook with an active Microsoft 365 mailbox.
* HR-provided holiday calendar in PDF format.
* Access to Copilot capabilities that support file processing and calendar actions.

**Note:** The ability to create calendar events directly depends on the Copilot capabilities, permissions, and configuration available in your Microsoft 365 environment.

## Help

We do not support samples, but this community is always willing to help, and we want to improve these samples. We use GitHub to track issues, which makes it easy for community members to volunteer their time and help resolve issues.

You can try looking at [issues related to this sample](https://github.com/pnp/copilot-prompts/issues?q=label%3A%22sample%3A%20m365-copilot-add-hr-holidays-to-outlook-calendar%22) to see if anybody else is having the same issues.

If you encounter any issues using this sample, [create a new issue](https://github.com/pnp/copilot-prompts/issues/new).

Finally, if you have an idea for improvement, [make a suggestion](https://github.com/pnp/copilot-prompts/issues/new).

## Disclaimer

**THIS CODE IS PROVIDED *AS IS* WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING ANY IMPLIED WARRANTIES OF FITNESS FOR A PARTICULAR PURPOSE, MERCHANTABILITY, OR NON-INFRINGEMENT.**

---

![](https://m365-visitor-stats.azurewebsites.net/copilot-prompts/copilotprompts-prompt-m365-copilot-add-hr-holidays-to-outlook-calendar)
