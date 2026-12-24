# Fix Errors: empty, saving, done, and the same person twice

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

After an upload, the Fix Errors page lists rows with a problem, in the tabs Errors and Fixed. These are its quiet moments, and rows that hold the same person twice.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Fix%20Errors%3A%20empty%2C%20saving%2C%20done%2C%20and%20the%20same%20person%20twice&part=ICE-01.09.13%20Fix%20Errors%3A%20empty%2C%20saving%2C%20done%2C%20and%20the%20same%20person%20twice)

> No picture was found. We checked the newer Fix Errors pages on 24 December. They have a small "Saved" sign in Bulk Edit, and "All 7 records are fixed" above the list when no error is left. The empty lists, the same person twice in these words, and the phone are not there. Built today: the word "Saving…" is not on the screen; only a screen reader reads it out. In Bulk Edit a small gray circle turns in the cell while it saves, and in the side panel a circle turns in the "Save" button.

## Screens and states to draw

- Errors tab, empty: "No Errors to Fix", "Every Staff Member record is ready. Continue to Add Roles". Your newer page shows the green line "All 7 records are fixed" and the fixed list instead
- Fixed tab, empty: "Nothing Fixed Yet", "Staff Members you fix appear here"
- Side panel while it saves: "Saving..."
- Messages "Changes Saved", "Staff Member Retained", "Staff Member Deleted"
- Next with a wrong role left: "Add this Staff Role or Select an Alternative Role"
- Same person twice, in the list: type "Duplicate Members", tip "Delete the extra rows or change the Email Address"
- Same person twice, banner: "Duplication Issue", "These rows are the same Staff Member. Delete the extra rows."
- Same person twice, done: message "Duplicate Member Fixed"
- Two more types: "Invalid First Name" with "Correct the First Name", "Invalid Last Name" with "Correct the Last Name"
- One email under two names with different roles, planned: "Same Email, Different Names", "ICE keeps one person, with the name of the first row and all the Roles. Retain these rows, or change an Email Address."
- Phone layout

## Rules the design must follow

- Figma has seven types of error: missing first name, missing last name, missing or invalid email, duplicated email, multiple roles, invalid role. The three above are added.
- "Save & Next" is pale while errors remain.
- Planned: two rows with the same email and the same role are the same person twice, and the extra row has to go. With different roles, ICE keeps one person with all the roles, after the admin presses "Retain".
- The Sponsored Members step has the same screens, with "Sponsored Member" in place of "Staff Member".
- It must work in a phone browser down to 360 px wide.
- English only at launch.

## Questions for you

- Figma has two sets of Fix Errors pages: the one we follow and a newer one, numbered 01 to 10. Which one is current? If it is the newer one, we rebuild these pages like it.

## In Figma

- [Fix Errors, the pages we follow today](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=4170-155337)
- [The types of error](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=479-26626)
- [Your note about duplicates](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10491-306250)
- [Newer Fix Errors pages: Fix Errors, overview](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10903-626115)
- [Newer Fix Errors pages: one record with several errors](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10903-629764)
- [Newer Fix Errors pages: the edit panel](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10903-633469)
- [Newer Fix Errors pages: partly fixed](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10903-637301)
- [Newer Fix Errors pages: all records fixed](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10903-644636)

## What it looks like today

**The list of rows with a problem; the first two rows are the same person.** (computer)

<img src="../../pictures/organisation-and-admin/fix-errors-states-01-computer.png" alt="The list of rows with a problem; the first two rows are the same person.">

**The side panel for the same person twice, while it saves.** (computer)

<img src="../../pictures/organisation-and-admin/fix-errors-states-02-computer.png" alt="The side panel for the same person twice, while it saves.">

**Every row is ready: the Errors tab is empty.** (computer)

<img src="../../pictures/organisation-and-admin/fix-errors-states-03-computer.png" alt="Every row is ready: the Errors tab is empty.">

**The list of rows with a problem on a phone.** (phone)

<img src="../../pictures/organisation-and-admin/fix-errors-states-04-phone.png" alt="The list of rows with a problem on a phone." width="300">

---
<sub>Our list number: ICE-01.09.13, ICE-01.09.23, ICE-01.09.13.02</sub>
