#  1:1 Prep Pack 

![Copilot creating a 1:1 Prep Pack task from the prompt](./assets/One-To-One-Prep-Pack-1.png)

![A completed 1:1 Prep Pack with snapshot, items owed, topics to raise and a suggested agenda](./assets/One-To-One-Prep-Pack-2.png)

## Summary
Walk into every 1:1 prepared. Name a person and Copilot gathers everything since your last 1:1 with them across Microsoft 365.

## Prompt💡

Create my 1:1 Prep Pack for my next 1:1 with [PERSON NAME]. Search my Outlook, Teams chats and meetings, To Do and Planner for everything involving that person since our last 1:1. If you can't find a previous 1:1, use the last 14 days.

Start your answer directly with section 1. Don't describe what you can or can't do, and don't ask me to confirm first.

Output in this exact structure:
1) Snapshot (3 bullets max)
   - Date of our last 1:1 (or "Not found, using last 14 days")
   - The main things we've worked on together since then
   - The busiest shared thread or meeting series, with a link

2) What I owe them
   - Item / where it came from (email, chat, meeting, task)
   - Status: Done, In progress or Not started
   - Due date or urgency signal (if any)

3) What they owe me
   - Item / where it came from
   - How long I've been waiting (estimate from the thread)

4) Recently completed
   - Up to 3 deliverables, milestones or tasks they completed that involved me, with the date and a link

5) Topics to raise
   - Up to 5 open questions, decisions or risks that need a conversation, most important first
   - For each, one line on why it matters now

6) Suggested agenda
   - A 30-minute agenda with timings, built from sections 2 to 5

Rules:
- Only use content I have access to. Don't invent items, dates or owners. Use "TBC" if unclear.
- If something is in a long thread, summarise it in 2 bullets first.
- Stick to facts from my data: what was said, sent, agreed or completed.
- Link to the source email, chat or file for each item where possible.

### Description ℹ️
Name a colleague, report or manager, and Copilot scans Outlook, Teams, To Do and Planner for everything since your last 1:1. You get what you owe them, what they owe you, recently completed work, topics to raise and a timed agenda.

## Contributors 👨‍💻

[Adam Bezance](https://github.com/bezanca84)

## Version history

Version|Date|Comments
-------|----|--------
1.0|Dec 8, 2026|Initial release

## Instructions 📝

1. Make sure you have Copilot for Microsoft 365 in your tenant
2. Open the Microsoft Teams app
3. Open the Copilot app within Teams
4. Replace [PERSON NAME] with the name of the person you're meeting
5. Paste the prompt in the Copilot app

## Tips

* Run it the morning of the 1:1, so the "What I owe them" list is up to date.
* For a manager 1:1, add: "Also list 3 things I've delivered since our last 1:1."
* For a direct report, add: "Also list any upcoming deadlines they own in Planner."
* If Copilot replies with a description of what it can do instead of the pack, reply "Go ahead and create it."

## Known limitations

* Copilot can only see content you have access to, so items in their private chats or tasks won't appear.
* It finds your last 1:1 from calendar titles such as "1:1", "One-to-one" or "Catch up". If yours are named differently, add the meeting title to the prompt.

## Prerequisites

* [Copilot for Microsoft 365](https://developer.microsoft.com/microsoft-365/dev-program)

## Help

We do not support samples, but this community is always willing to help, and we want to improve these samples. We use GitHub to track issues, which makes it easy for  community members to volunteer their time and help resolve issues.

You can try looking at [issues related to this sample](https://github.com/pnp/copilot-prompts/issues?q=label%3A%22sample%3A%20m365-one-to-one-prep-pack%22) to see if anybody else is having the same issues.

If you encounter any issues using this sample, [create a new issue](https://github.com/pnp/copilot-prompts/issues/new).

Finally, if you have an idea for improvement, [make a suggestion](https://github.com/pnp/copilot-prompts/issues/new).

## Disclaimer

**THIS CODE IS PROVIDED *AS IS* WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING ANY IMPLIED WARRANTIES OF FITNESS FOR A PARTICULAR PURPOSE, MERCHANTABILITY, OR NON-INFRINGEMENT.**

---
![](https://m365-visitor-stats.azurewebsites.net/copilot-prompts/copilotprompts-prompt-m365-one-to-one-prep-pack)
