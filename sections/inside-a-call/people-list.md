# People list in a call

[All sections](../../README.md) › [Inside a call](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

The people button opens a panel at the side. Everyone sees who is in the call. The host and co-hosts also see who waits, who was invited, who declined and who is blocked, with a button for each.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=People%20list%20in%20a%20call&part=ICE-01.53.12%20People%20list%20in%20a%20call)

> Figma draws one group "Members". The tabs, the other groups, the marks and "Invite" are ours. The product owner chose this on purpose: the bar "'...' is waiting in the Lobby" shows only for calls with a waiting room and for people who asked to come in. The new messages for "Admit All" are not built yet. Ships as built; the new design can come after launch. Built today: "Download Attendance List" is built but switched off. Also today: "Host" and "Invited" are headings above the names; only "Co-Host" is a mark beside a name. The list "Add Members" opens while the host types in the search field. Before that, the button at the bottom says "Share Invite".

## Screens and states to draw

- For everyone: the title, "Search participants" and the people in the call
- For the host: the tabs "Participants" and "Settings"
- The marks "Host", "Co-Host" and "Invited" beside a name
- The group "Waiting to Join" with "Admit" and "Deny" for each person, and "Admit All"
- The group "Invited"
- The group "Declined Invites" with "Re-invite"
- The group "Blocked" with "Unblock"
- "Invite", and the list "Add Members" that it opens
- Nobody found in the search
- Loading, and could not load
- The menu at the top: "Lock the meeting" or "Unlock the meeting", and "Download Attendance List"
- "Admit All" could not let in everybody: a message with the names of the people who still wait (not built)
- One person could not be let in: a message, and the list updates (not built)
- The panel on a phone
- The button "Mute All" above the list, for the host and co-hosts (not built)
- The button while it works, and off when nobody is left to mute
- "Everyone Muted"
- Some people could not be muted: the number of people, with "Try again"

## Rules the design must follow

- The notice about waiting people shows only in calls with a waiting room, and only for people who really asked to come in.
- "Admit All" lets in everyone it can and names the others.
- People who declined can be invited again.
- The host and co-hosts run the call. Other people see no buttons.
- "Mute All" skips the host, the co-hosts and people who are already muted.
- People can unmute themselves afterwards.
- "Everyone Muted" shows only when it worked for all.
- A call between two people has no "Mute All".

## In Figma

- [The people list with one group "Members", "Search for a name to Add" and "Share invite"](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=1143-149434)
- [The list before joining: "Host" and "In this Call (19)"](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=47391-515337)
- [The host's bar about waiting people, with "Admit All"](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=22101-411786)
- [Participants, invite and add, on a phone](https://www.figma.com/design/RfUt2E2bkp0b6T3lcjQcrd/?node-id=22762-150037)

## What it looks like today

**The people list for the host: tabs, who waits, who is in the call, who was invited.** (computer)

<img src="../../pictures/inside-a-call/people-list-for-the-host.png" alt="The people list for the host: tabs, who waits, who is in the call, who was invited.">

**The people list for a normal participant.** (computer)

<img src="../../pictures/inside-a-call/people-list-for-everyone.png" alt="The people list for a normal participant.">

**The list of contacts that opens while you type a name.** (computer)

<img src="../../pictures/inside-a-call/people-list-add-members.png" alt="The list of contacts that opens while you type a name.">

**The people list on a phone.** (phone)

<img src="../../pictures/inside-a-call/people-list-on-a-phone.png" alt="The people list on a phone." width="300">

---
<sub>Our list number: ICE-01.53.12, ICE-01.53.97</sub>
