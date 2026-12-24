# QR code messages, and "saved your card" in the bell

[All sections](../../README.md) › [ICE Contacts and Data Contacts](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please draw** · Built with our own simple design · Needed for launch

People can scan each other's QR code to add a card to their card holder (the cards other people shared with them). These messages show when a scan cannot add a card. When it works, the owner of the code gets a line in the bell.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=QR%20code%20messages%2C%20and%20%22saved%20your%20card%22%20in%20the%20bell&part=ICE-01.52.03.03%20QR%20code%20messages%2C%20and%20%22saved%20your%20card%22%20in%20the%20bell)

> The product owner chose this on purpose: a code ends after 24 hours, only the person who scans gets the card, and each problem has a clear message. Already connected, too old and not found are drawn, so they need only a phone version. The bell line is built. The "your own code" and "make a card first" messages are not built yet; their texts are our own. The rules marked Planned still wait for a final yes from the product owner.

Small: short messages and texts. It is also on the [quick check page](../../quick-check/contacts.md) of this section.

## Texts and states to check

- You scanned your own code, planned text: "This is your own QR code."
- You have no card yet, planned text: "Create your own card first, then scan again." with a link to My Card
- Line in the bell of the person whose code was scanned: "<Name> saved your card"
- All scan messages on a phone, with the drawn ones: already have it, too old, not found
- The question "Do you want to share your contact card with <Name>?": Accept while the person's own cards load
- The same question when the cards could not load, with the button "Retry"; Decline still works

## Rules the design must follow

- A QR code works for 24 hours.
- Only the person who scans gets the card. The card's owner is told who scanned it.
- The line in the bell names the person who scanned, also when no card came back.
- Drawn words, keep them: "This User is already in Your Card Holder", "The QR Code has Passed its Expiration Time", "The User Account could Not be Located", "The Scanned Code is not Active or Recognized".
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
- [Warning over the camera, for the look](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=31137-456146)
- [Code too old, the warning itself](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=31154-458961)
- [Share back after a scan, nearest frame](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=34983-443499)

## What it looks like today

**After a good scan, the question whether to share your own card back.** (phone)

<img src="../../pictures/contacts/qr-scan-messages-01-phone.png" alt="After a good scan, the question whether to share your own card back." width="300">

**Scanning a QR code that has expired.** (phone)

<img src="../../pictures/contacts/qr-scan-messages-02-phone.png" alt="Scanning a QR code that has expired." width="300">

---
<sub>Our list number: ICE-01.52.03.03, ICE-01.52.03, ICE-01.52.07.01</sub>
