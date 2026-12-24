# Email: moving through a long list

[All sections](../../README.md) › [Messages and Email](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please choose** · Built with our own simple design · Needed for launch

How people reach older mails in ICE Email. Figma scrolls. Our version has Previous and Next with a page number.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Email%3A%20moving%20through%20a%20long%20list&part=ICE-01.54.19%20Email%3A%20moving%20through%20a%20long%20list)

> The picture still shows the folder names Trash and Junk. They become Deleted and Spam. The rules marked Planned still wait for a final yes from the product owner.

## Screens and states to draw

- Row at the end of the list while more mails load
- More mails could not load
- End of the list
- The same inside a long conversation
- Or, if they stay: "Previous", "Next" and the page number, such as "2 / 7"
- "Select this page" at the top of the list
- Planned, with scrolling: your "Select All" and "Unselect All" at the top of the list, in place of "Select this page"
- Planned: more than 100 mails chosen and only some could be changed: a message says that some are done. No words yet
- The list of drafts, which scrolls in the same way

## Rules the design must follow

- Planned: more mails load while the person scrolls, as in Figma, with a loading row at the end.
- "Select this page" selects only the mails on the page, not all mails in the folder.
- Planned: 30 mails load at a time, in the mail list and in the drafts.
- When more mails cannot load, the loaded ones stay. A line with "Try again" stands at the end of the list, and nothing loads again by itself.
- At the end of the list there is no loading row.
- The list keeps its place when a new mail comes in or when it refreshes.
- A new search, filter or folder starts at the top.
- The keyboard reaches the end of the list too, and a screen reader says that more mails were loaded.

## Questions for you

- Scroll, or Previous and Next? Scrolling matches Figma and Messages. Pages make it easier to return to the same place.

## In Figma

- [Email page with a scrolling list](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=19697-406750)
- [Mail list while it loads](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=19718-571922)
- [Select All and Unselect All](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=19699-447188)

## What it looks like today

**Previous, page number and Next under the list** (computer)

<img src="../../pictures/messages-and-email/email-long-list-01-computer.png" alt="Previous, page number and Next under the list">

**The same on a phone** (phone)

<img src="../../pictures/messages-and-email/email-long-list-02-phone.png" alt="The same on a phone" width="300">

---
<sub>Our list number: ICE-01.54.19, ICE-01.54.04.03</sub>
