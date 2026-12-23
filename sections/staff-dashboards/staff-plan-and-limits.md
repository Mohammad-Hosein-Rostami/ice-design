# Staff: plan and limits of one organisation

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**Please check and approve** · Not built yet · Needed for launch

A tab on the page of one organisation. It shows the plan and every limit with its use. An ICE operator (a member of ICE's own staff) can change the plan, give this organisation another limit, or repair a wrong count.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%3A%20plan%20and%20limits%20of%20one%20organisation&part=ICE-01.11.06%20Staff%3A%20plan%20and%20limits%20of%20one%20organisation)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. No current frame exists. This page used to be one part together with stopping an organisation and naming an Admin Controller; those now have their own parts in this section.

## Screens and states to draw

- Page: "Plan" and "Version", then a table with "Limit", "From the plan", "For this organisation", "Used", "When it is reached" (Stop or Warn), "Ends on"
- Label on a limit set by hand: "Changed for this organisation"
- Buttons: "Change plan", "Change a limit", "Compare the counts"
- Window "Change plan": "New plan", the table "What changes" with now and after, "Reason", "Ticket reference", "Save"
- Change plan, warning: "[organisation] already uses more than this plan allows. Nothing is deleted; new items are stopped."
- Toast: "[organisation] is now on [plan]"
- Window "Change a limit": "Limit", the switch "No limit", "Amount", "When it is reached" with "Stop new items" or "Only warn", "Ends on" (optional), "Reason", "Ticket reference"
- Change a limit: warning when the amount is under what is used now, and error when the end date is in the past
- Toast: "Limit saved"
- Confirm: "Use the plan's limit again"
- Toast: "The plan's limit is used again"
- Window "Compare the counts": "Who" (the organisation or a member), "Limit", "Period", "Shown now", "Really used"
- Compare, nothing wrong: "All counts are right"
- Compare, something wrong: the button "Repair [number] counts"
- Toast: "[number] counts repaired"
- Error: "Only some were repaired. Run it again."
- Saved, and could not save
- The page on a phone

## Rules the design must follow

- Only ICE operators can open this page.
- ICE staff work in a space of their own, apart from the customers' pages.
- Staff see names, numbers and status, not the content of chats, emails or files.
- Staff write a reason for a change, and every change is recorded.
- Planned: a plan change starts at once.
- Planned: only plans of the same ECOSystem (main area of ICE, such as Innovation or Nomad) can be chosen.
- Planned: limits set by hand stay on top of a new plan, and the window lists them.
- Limits have the same names as for customers: "File storage", "Data contacts", "Card requests", "Call minutes", and later "Seats".
- Planned: unlimited is shown as a word, not as a number.
- Planned: an amount under what is used now shows a warning and can still be saved.
- Planned: one save can change 100 limits at most.
- Planned: the differences always show before a repair. Each repaired count is one line in the change log.
- Planned: every change asks for a ticket reference, then for the password and the code from the authenticator app.

## In Figma

- [Early concept: rules and plans](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-136799)
- [Nearest frame for tables: activity log](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9458-207271)

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.11.06</sub>
