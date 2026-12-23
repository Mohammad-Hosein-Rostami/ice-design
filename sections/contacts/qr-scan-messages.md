# QR code messages: your own code, or no card yet

[All sections](../../README.md) › [ICE Contacts and Data Contacts](README.md)

**Please draw** · Built with our own simple design · Needed for launch

People can scan each other's QR code to add a card to their card holder (the cards other people shared with them). These messages show when a scan cannot add a card.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=QR%20code%20messages%3A%20your%20own%20code%2C%20or%20no%20card%20yet&part=ICE-01.52.03.03%20QR%20code%20messages%3A%20your%20own%20code%2C%20or%20no%20card%20yet)

> Only partly built: the "your own code" message exists, the "make a card first" message does not have its own screen yet. The rules marked Planned still wait for a final yes from the product owner.

## Screens and states to draw

- You scanned your own code
- You have no card yet, so make one first
- You already have this card
- The code is too old
- The code was not found
- All of these on a phone

## Rules the design must follow

- A QR code works for 24 hours.
- Only the person who scans gets the card. The card's owner is told who scanned it.
- Each problem has its own clear message, and only one message shows at a time.
- After a failed scan, the scanner works again without a page reload.
- Planned: after a scan, ICE asks whether to share your card back. With no card, the question is skipped. With several cards, the person picks one.
- Planned: if the person says No to sharing back, the other side is not told.

## In Figma

- [Already connected, nearest frame for the look](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=31143-457152)
- [Section with the scan errors](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=31088-448214)
- [Retry](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=31137-455029)
- [Code too old](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=31137-456172)
- [User not found](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=31143-456753)

*No picture yet.*

---
<sub>Our list number: ICE-01.52.03.03, ICE-01.52.03</sub>
