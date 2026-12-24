# Call details drawer

[All sections](../../README.md) › [ICE Calls and calendar](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

Opens from a call in the history, titled "Call Details". It shows how long the call took, how it ended, the call's chat and everyone who was in it.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Call%20details%20drawer&part=ICE-01.22.02.03%20Call%20details%20drawer)

> The product owner chose this on purpose: everyone who was in the call can see and download the attendance list, and it is ready at launch. Figma draws the list, but we found no frame for the rest of the drawer. The attendance list is not built yet; the words for its window are ready. The built drawer also shows a technical room code; the new design should leave it out. Ships as built; the new design can come after launch. The same download during a call is in the section "Inside a call".

## Screens and states to draw

- A finished one-to-one call: "Duration", "Date", "Status", "Participants", the mark "Individual", with "Call again" and "Close"
- A group call that still runs: the mark "Group", with "Rejoin"
- A locked call, with the mark "Locked"
- The status words: "In call", "Completed", "Canceled", "Missed", "Rejected", "Scheduled"
- Each person's result: "Pending", "Answered", "In call", "Rejected", "Missed", and the mark "Host"
- The chat: "Call chat" with the line "Read-only history from this call"
- The chat while it loads: "Loading chat…"
- The chat with nothing in it: "No chat messages for this call"
- The button "Download Attendance List"
- The window "Download Attendance List": "Export Format" with "CSV (Excel / Spreadsheets)" and "PDF Summary Report"; "Include" with "Join & Leave Timestamps" and "Participant Role (Host / Guest)"; the button "Export File"
- In that window: the list is loading, nobody to list, and could not load
- The mistake "Select an Export Format"
- The success message "Attendance List Downloaded"
- The drawer on a phone

## Rules the design must follow

- "Call again" shows only for one-to-one calls.
- "Rejoin" shows only while the call still runs.
- Everyone who was in the call can see and download the attendance list.
- A person whose name is not known reads "Participant". Your own lines in the chat read "You".
- Someone who declined a group call may still join while it runs (planned, not confirmed).

## In Figma

- [Nearest frame, not this part itself: the call history](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=16500-385036)
- [Call details with the attendance list](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=48006-520415)

## What it looks like today

**The call details drawer as built, with made-up people. The "Room" line will go** (computer)

<img src="../../pictures/calls-and-calendar/call-details-drawer-01-computer.png" alt="The call details drawer as built, with made-up people. The 'Room' line will go">

---
<sub>Our list number: ICE-01.22.02.03, ICE-01.22.02</sub>
