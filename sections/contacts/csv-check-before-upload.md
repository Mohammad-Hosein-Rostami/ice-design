# Data Contacts: check a file before upload

[All sections](../../README.md) › [ICE Contacts and Data Contacts](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

Data Contacts are private records about people who may not use ICE. People can add many at once from a CSV file (a simple spreadsheet). This page shows the rows first, so mistakes can be fixed.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Data%20Contacts%3A%20check%20a%20file%20before%20upload&part=ICE-01.56.03.03%20Data%20Contacts%3A%20check%20a%20file%20before%20upload)

> All rows, ICE users only, errors only, editing a row, duplicates and the question to keep a row are drawn: please only check that they are still right. The filter panel and the question to delete one row are our own. The rules marked Planned still wait for a final yes from the product owner.

## Screens and states to draw

- Filter panel: the same fields as the Data Contacts filter
- Delete one row: "Are you sure you want to Delete this Data Contact?"
- Row deleted, and row kept
- Loading, and could not load
- The table on a phone
- Short message after Save, in the neutral look: "Your changes are kept. Press Confirm to add the contacts."

## Rules the design must follow

- The window is called "Preview CSV". Its texts are "Data Contacts should have First Name / Last Name / Company / Role", "Retain or Delete as Required" and "This Data Contact may be a Duplicate".
- The check always comes before the upload.
- Only CSV files, up to 5,000 rows.
- The check stays open for 24 hours.
- A row counts as one error, even with several mistakes. The number goes down as rows are fixed.
- A fixed row moves to the top.
- Rows of ICE users are blue and rows with errors are red.
- A field being edited has a blue outline. It turns green when it is right.
- Planned: good rows are added, and bad rows are listed.
- Save on this page only keeps the changes. The contacts are added when the person presses Confirm, so the message must not look like a success.

## In Figma

- [Check page, nearest frame](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=42779-504134)
- [Notes for this page](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=47268-515337)
- [Fixing errors](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=47092-514037)
- [Duplicate note](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=46683-508786)
- [Duplicate window](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=47055-515149)
- [Colour of a field being edited](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=47552-516131)
- [Table with errors, drawn](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=47060-528930)
- [Table with errors, second state, drawn](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=47121-518896)
- ["Do you want to Retain this Data Contact?", drawn](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=44904-636254)
- [Delete the whole file, nearest frame for deleting a row](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=42779-505412)
- [Unsaved changes, drawn](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=42779-505414)

## What it looks like today

**The rows of a CSV file checked before they are added, with a repeated person and a missing role.** (computer)

<img src="../../pictures/contacts/csv-check-before-upload-01-computer.png" alt="The rows of a CSV file checked before they are added, with a repeated person and a missing role.">

**The question before one row is taken out of the file.** (computer)

<img src="../../pictures/contacts/csv-check-before-upload-02-computer.png" alt="The question before one row is taken out of the file.">

**The rows of a CSV file checked on a phone.** (phone)

<img src="../../pictures/contacts/csv-check-before-upload-03-phone.png" alt="The rows of a CSV file checked on a phone." width="300">

**The filter panel of the CSV check.** (computer)

<img src="../../pictures/contacts/csv-check-before-upload-04-computer.png" alt="The filter panel of the CSV check.">

---
<sub>Our list number: ICE-01.56.03.03, ICE-01.56.01.02</sub>
