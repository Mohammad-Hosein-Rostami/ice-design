# Organisation setup: loading, failed and other states

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

Setup is the set of steps a new organisation goes through before it starts using ICE. Figma draws each step when all is well; these are the moments when it loads, fails, or is opened by someone who may not change it.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Organisation%20setup%3A%20loading%2C%20failed%20and%20other%20states&part=ICE-01.22.01.01%20Organisation%20setup%3A%20loading%2C%20failed%20and%20other%20states)

> The pictures are of the Security step only; the other steps share its look. The product owner chose this on purpose: every step has the same grey footer with a 1 px line; cards are as tall as their content, two in a row are equal, and the page does not scroll; a button spins and switches off while it works. The "no access" page is one shared page: it is also in the section "Portal shell, My Hub and Help", so draw it once. We could not check the newer Fix Errors pages yet; if you already drew this there, send us the link.

## Screens and states to draw

- Opening setup: the full-page ICE loader, no text, while ICE finds the step where the person stopped
- Opening failed: "We couldn't check your session. Please try again." and the button "Try again"
- A step while loading: grey boxes in the shape of what comes (logo, fields, person cards, role list, uploaded files, table rows, zone cards, features)
- Invitations step while loading: a spinner, read aloud as "Loading invitations"
- Before Fix Errors and Add Roles: a loader in the middle, no text
- Zones step failed, on each of its pages: "We could not load your Zones. Check your connection and try again." and "Try again"
- Invitations step failed: "Could not load your invitations", the reason and "Try again"
- List of people in Invitations failed: "Could not load the members" and "Try again"
- Chosen roles failed: "Your saved Role selection could not be loaded" and "Try again"
- Uploaded people failed: "Your uploaded members could not be loaded" and "Try again"
- Go Live failed: the reason and "Try again"; no button when trying again cannot help
- Organisation step failed: today a short message, then an empty card. It needs a design with "Try again"
- A step for a person who may only look: no button that saves
- A step as an ICE operator (staff who look after organisations) sees it: the full step, with "Enter an organisation" in the header
- No access to setup: "Access Denied", "You don't have permission to access this page", inside the normal header and menu
- A step below 1200 px: cards stacked, the row of steps scrolls sideways, tables scroll inside their card
- A step on a phone, with Back and Save & Next in one footer at the bottom

## Rules the design must follow

- One look for all steps: Organization, Staff Members, Sponsored Members, Zones, Invitations, Subscription Details, Security, Go Live.
- A Modules step is added after launch.
- Inside the organisation, only the Admin Controller (the person who runs an organisation in ICE) sees setup.
- An ICE operator may fill in and save steps for a customer.
- A person comes back to the step where they stopped.
- There is no side menu during setup.
- A grey box has the size of what comes, so the page does not jump.
- A button that would be refused is hidden, not shown.
- It must work in a phone browser down to 360 px wide.
- English only at launch.

## In Figma

- [Organisation step](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=318-18118)
- [The row of steps at the top](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=5528-177780)
- [Zones step](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=6980-174530)
- [Invitations step](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=2735-89783)
- [Invitations step, second state](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=3419-123289)
- [Invitations step, two empty groups](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=2752-91920)
- [Note about one admin at a time; the window itself has its own part](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=533-34999)

## What it looks like today

**A step while loading (Security step)** (computer)

<img src="../../pictures/organisation-and-admin/setup-step-states-01-computer.png" alt="A step while loading (Security step)">

**A step that failed to load (Security step)** (computer)

<img src="../../pictures/organisation-and-admin/setup-step-states-02-computer.png" alt="A step that failed to load (Security step)">

**A step with no button that saves (Security step, older version)** (computer)

<img src="../../pictures/organisation-and-admin/setup-step-states-03-computer.png" alt="A step with no button that saves (Security step, older version)">

**A step at tablet width (Security step)** (computer)

<img src="../../pictures/organisation-and-admin/setup-step-states-04-computer.png" alt="A step at tablet width (Security step)">

---
<sub>Our list number: ICE-01.22.01.01, ICE-01.22.01</sub>
