# Staff: plan and limits of one organisation

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**🟠 Not from Figma: planned by us**

**Please check and approve** · Not built yet · Needed for launch

A tab on the page of one organisation. It shows the plan and every limit. An ICE operator (a member of ICE's own staff) can change the plan, give this organisation another limit, or repair a wrong count.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%3A%20plan%20and%20limits%20of%20one%20organisation&part=ICE-01.11.06%20Staff%3A%20plan%20and%20limits%20of%20one%20organisation)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. No current frame exists. This page used to be one part together with stopping an organisation and naming an Admin Controller; those now have their own parts in this section.

## Screens and states to draw

- Label on a limit set by hand: "Changed for this organisation"
- Buttons: "Change plan" and "Change a limit"
- Window "Change plan": "New plan", the table "What changes" with now and after, "Reason", "Ticket reference", "Save"
- Toast: "[organisation] is now on [plan]"
- Window "Change a limit": "Limit", the switch "No limit", "Amount", "When it is reached" with "Stop new items" or "Only warn", "Ends on" (optional), "Reason", "Ticket reference"
- Change a limit: error when the end date is in the past
- Toast: "Limit saved"
- Confirm: "Use the plan's limit again"
- Toast: "The plan's limit is used again"
- Saved, and could not save
- The page on a phone
- Plan and version, with "the default of its ECOSystem", or who moved it ("You" or a short id), when and why
- One table for all limits: the plan's value, this organisation's own value, and which one counts now
- What happens at the limit: "Stops at the limit" or "Only warns"; call minutes always "Only warns", with no choice
- An older version in the choice of plans, marked "older"
- Somebody else saved first: the typed values stay and the change is shown beside them
- An error stands at its own row
- The shared space of Nomads: a red line that a change here counts for every private person
- Line that the limits stop nobody while payments are switched off
- Part "Usage": the button "Check the numbers"
- While it checks: the button works for a long time and says so
- Nothing wrong: "Every number is right", with the time of the check
- Something wrong: a table with the limit, whose (the organisation, or one member as a short id with a copy button), the period, "Now" and "Should be"
- "Repair all" with the ticket reference; afterwards each row says "Repaired" or "Not changed". Rows not changed stand on top, with "Check again"
- The answer got lost: "Some may be repaired already. Check again."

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
- Planned: one save can change 100 limits at most.
- Planned: the differences always show before a repair. Each repaired count is one line in the change log.
- Planned: every change asks for a ticket reference, then for the password and the code from the authenticator app.
- "Unlimited" empties the number field and locks it. 0 means none.
- Sizes are typed in MB or GB.
- The reason (500 characters at most) and the ticket reference are both required.
- How much is used does not show here.
- The check never runs by itself, and it changes nothing.
- One row alone cannot be repaired.
- It is also there for the shared space of Nomads.

## Nearest frames in Figma (not this part itself)

- [Early concept: rules and plans](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-136799)
- [Nearest frame for tables: activity log](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9458-207271)

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.11.06, ICE-01.106.15, ICE-01.106.17</sub>
