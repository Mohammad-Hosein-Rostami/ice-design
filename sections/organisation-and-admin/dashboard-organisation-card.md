# Admin dashboard: organisation card and logo

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

A card on the admin dashboard with the title "Organisation", the organisation's name and its logo. The Admin Controller (the person who runs the organisation in ICE) can upload, change or remove the logo; others only see it.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Admin%20dashboard%3A%20organisation%20card%20and%20logo&part=ICE-01.22.01.05%20Admin%20dashboard%3A%20organisation%20card%20and%20logo)

> No picture was found. The rest of the dashboard is the part "Admin dashboard: number cards and progress".

## Screens and states to draw

- Card with a logo: buttons "Upload Logo" and "Remove Logo"
- Card with no logo: button "Upload Logo"
- Card while loading, and when it could not be loaded
- Uploading a logo
- Message "Logo Uploaded"
- Too big a file: "This image is larger than 2 MB. Choose a smaller one."
- Wrong kind of file: "Use a PNG or JPEG image"
- Too many pixels: "This image is too large. Use one up to 4096 pixels wide and high."
- Logo is gone: "The logo could not be found. Upload it again."
- Window "Remove the logo?": "Your organisation will show without a logo until you upload a new one.", buttons "Keep Logo" and "Remove Logo"
- Message "Logo Removed"
- Read-only card, with no buttons
- Phone layout

## Rules the design must follow

- A logo is a PNG or JPEG, up to 2 MB and 4,096 px on each side.
- 1000 x 1000 px is only a recommendation.
- The same messages show in the Organisation step of the setup and in the setup of a Nomad (a person with no organisation).
- A Zone Controller (a person who runs one zone) sees the card read-only.
- It must work in a phone browser down to 360 px wide.
- English only at launch.

## Nearest frames in Figma (not this part itself)

- [Nearest frame: the dashboard, which has no such card](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9458-196907)
- [Nearest frame for the logo: the Organisation step in setup](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=318-18118)
- [Style for the question: a drawn delete window](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=4720-284975)

## What it looks like today

**The organisation card with a logo.** (computer)

<img src="../../pictures/organisation-and-admin/dashboard-organisation-card-01-computer.png" alt="The organisation card with a logo.">

**The chosen picture is larger than 2 MB, so the old logo stays.** (computer)

<img src="../../pictures/organisation-and-admin/dashboard-organisation-card-02-computer.png" alt="The chosen picture is larger than 2 MB, so the old logo stays.">

**The question before the logo is removed.** (computer)

<img src="../../pictures/organisation-and-admin/dashboard-organisation-card-03-computer.png" alt="The question before the logo is removed.">

**The card without a logo, on a phone.** (phone)

<img src="../../pictures/organisation-and-admin/dashboard-organisation-card-04-phone.png" alt="The card without a logo, on a phone." width="300">

---
<sub>Our list number: ICE-01.22.01.05, ICE-01.60.01, ICE-01.22.01</sub>
