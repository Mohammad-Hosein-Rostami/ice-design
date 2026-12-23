# Working with many files at once, and Deleted files

[All sections](../../README.md) › [ICE Cloud, Nomad, School and Time Table](README.md)

**Please redesign** · Built with our own simple design · Needed for launch

ICE Cloud is where people keep and share files. A person ticks several files and a bar appears with actions for all of them. On the Deleted page they can bring files back or remove them for good, one page at a time.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Working%20with%20many%20files%20at%20once%2C%20and%20Deleted%20files&part=ICE-01.19.01.05%20Working%20with%20many%20files%20at%20once%2C%20and%20Deleted%20files)

> The product owner chose this on purpose: ICE asks before files move to Deleted and does not ask before Restore. Figma does draw a question before Restore. The question before a file goes for good is in Figma and is built. The bar, the switch, the two lines and the button for the whole page have no frame. The redraw can come after launch.

## Screens and states to draw

- Bar that appears when files are ticked: "1 selected" or "[number] selected", "Download", "Move to…", "Move to trash" and "Clear selection"
- The same bar on the Deleted page: "Restore", "Delete permanently" and "Clear selection"
- Deleted page with a switch between My Files and Organisation
- The line at its top: "Items in the trash are deleted permanently [number] days after they were moved there."
- The other line, when nothing is set: "Items in the trash stay until you restore them or delete them permanently."
- The button "Delete everything on this page permanently"
- Deleted page with nothing in it: "The trash is empty"
- Question before one file moves to Deleted, and before many do. Not built: today they move at once
- Question before one item goes for good: "Delete permanently?" with "This item and everything in it will be deleted. You can't undo this."
- Question before many go for good: "Delete [number] items permanently?" with "These items and everything in them will be deleted. You can't undo this."
- Result when some were refused: "1 item was not changed: [reason]" or "[number] items were not changed: [reason]"
- The bar and the page on a phone

## Rules the design must follow

- Delete actions show only for people who may delete.
- ICE asks "are you sure?" before it moves files to Deleted.
- ICE does not ask before it restores files.
- Removing files for good cannot be undone, and the question must say so.
- When some files are refused, the message says why.
- The organisation sets how many days files stay in Deleted.
- Planned: the page is called "Deleted", as in Figma. The texts then say "Deleted" in place of "trash".
- Uses the shared look of the section Shared pieces.

## In Figma

- [Nearest frame: ICE Cloud home, file list](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2545-78779)
- [Deleted page](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2645-67233)
- [Deleted page, second frame](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2645-67237)
- [Menu of one deleted item](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2645-71404)
- [Delete window for one item](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2645-68566)
- [Question before one file moves to Deleted](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2558-49976)
- [Short message after a file moved to Deleted](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2558-49847)
- [Question before a folder moves to Deleted](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2611-76576)
- [Question before Restore. ICE does not ask this, so please do not use it](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2645-68567)
- [Short message after Restore](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2645-71889)
- [Short message after an item went for good](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2645-71417)

*Built. The picture is still to come.*

---
<sub>Our list number: ICE-01.19.01.05</sub>
