# Uploading people: the file is not right

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

An admin uploads a list of people as a CSV file (a simple table file). When ICE cannot use the file, it says why and what to do.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Uploading%20people%3A%20the%20file%20is%20not%20right&part=ICE-01.09.31%20Uploading%20people%3A%20the%20file%20is%20not%20right)

> The product owner chose this on purpose: one role can have several files, and a new file does not replace an older one. No picture was found. Built today: every refusal shows as a red short message (toast), not on the upload card, and the largest file is 2 MB. We checked the newer page Upload Staff on 24 December: no refusal is drawn.

Small: short messages and texts. It is also on the [quick check page](../../quick-check/organisation-and-admin.md) of this section.

## Texts and states to check

- Wrong kind of file: "Choose a .csv file", "This is not a CSV file. Export your sheet as CSV and try again"
- Empty: "This file is empty. Choose a CSV with Members in it", "This file has a header but no Members. Add rows and upload it again"
- Letters cannot be read: "This file is not UTF-8. Save it as CSV UTF-8 and upload it again"
- Too big: "This file is too large. The limit is [size]", "This file has too many rows. The limit is [number] rows per file"
- Too many files: "You can upload up to [number] files. Remove one and try again"
- A column: "Unknown column "[column]". Use only the columns of the CSV Template", "Column "[column]" is missing. Add it to the first row", "Column "[column]" appears more than once. Keep one"
- A row: "Row [number] could not be read. Check its quotes and columns", "Row [number] has a cell longer than [number] characters"
- Roles in a row: "Row [number] lists more than [number] Roles in one cell", "Row [number] has a Role name longer than [number] characters", "Row [number] has a Role name with characters that are not allowed"
- Too many roles: "This file would add more than [number] different Roles. Reduce the number of Role names (see row [number])"
- A role that does not fit: "Row [number] names a different Role than this file is for", "Your CSV has a Role that is not in your Role List. Add the Role first, or correct the CSV."
- Not now: "This list cannot be changed right now. Refresh and try again.", "This upload no longer exists. Refresh and try again.", "Member uploads are unavailable right now. Try again later."
- The upload card with the longest message, on a computer and a phone

## Rules the design must follow

- The whole file is refused; nothing from it is saved.
- A wrong name or email in a row is no reason to refuse the file: it goes to Fix Errors.
- Limits: 10,000 rows a file, 100 files, 20,000 rows in all, 1,000 characters a cell.
- The largest file size is not final; 5 MB is planned.
- The Sponsored Members step has the same screens, with "Sponsored Member" in place of "Staff Member".
- It must work in a phone browser down to 360 px wide.
- English only at launch.

## Questions for you

- Today each of these is a short message at the bottom. Should the reason stay on the upload card, so that people can read it while they correct the file?
- Your newer Upload Staff page says "Maximum file size 25 MB"; ICE accepts 2 MB today. Was 25 MB a decision, or only an example?

## Nearest frames in Figma (not this part itself)

- [The upload card](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=369-19055)
- [Newer Fix Errors pages: Upload Staff](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10903-625904)

## What it looks like today

**The chosen file is not a CSV file.** (computer)

<img src="../../pictures/organisation-and-admin/csv-file-refused-01-computer.png" alt="The chosen file is not a CSV file.">

**ICE names the column that it does not know.** (computer)

<img src="../../pictures/organisation-and-admin/csv-file-refused-02-computer.png" alt="ICE names the column that it does not know.">

**The longest message: the file would add too many roles.** (computer)

<img src="../../pictures/organisation-and-admin/csv-file-refused-03-computer.png" alt="The longest message: the file would add too many roles.">

---
<sub>Our list number: ICE-01.09.31</sub>
