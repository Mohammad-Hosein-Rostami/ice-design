# Organisation setup: messages when a save fails or must wait

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

In any setup step a person presses Save, Delete, Upload or Go Live. When it does not work, or ICE is still busy, a short message shows at the bottom.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Organisation%20setup%3A%20messages%20when%20a%20save%20fails%20or%20must%20wait&part=SETUP-NEW-01%20Organisation%20setup%3A%20messages%20when%20a%20save%20fails%20or%20must%20wait)

> Only messages for success are drawn. Most of all we need the look of the red, orange and blue ones. No picture was found. We could not check the newer Fix Errors pages yet; if you already drew this there, send us the link.

Small: short messages and texts. It is also on the [quick check page](../../quick-check/organisation-and-admin.md) of this section.

## Texts and states to check

- Red message, any step: "Action failed. Please try again."
- Orange message, Zones: "Saving your changes. Try again in a moment."
- Blue message, Invitations: "A save is still running. Try again in a moment."
- Red, Zones, not saved: "We could not save your progress. Try again."
- Red, Zones, not finished: "[zone] cannot be finished yet. Assign a controller to the zone and to every enabled module first."
- Red, Zones, a zone: "This Zone is mandatory and cannot be removed", "This Zone is not available for your organisation", "This Zone is not active yet"
- Red, Zones, a person: "This person is already a controller of this Zone", "This person cannot be a controller of this Zone"
- Red, Zones, a module: "This Module is not switched on. Turn it on in Features first."
- Red, Zones, many problems: "There are more problems than we can list. Fix the ones shown and save again."
- Red, Invitations: "This person is already in another group", "Choose a date and time that have not passed", "This group is already sending, so it can no longer be changed"
- Red, naming the first Admin Controller: "The Admin Controller appointment for this organisation is already done", "Appoint an Admin Controller for this organisation before you continue"
- Red, naming an Admin Controller: "This email already has an ICE account, so it can't be nominated as an Admin Controller", "We couldn't check your session. Please try again."
- A long message on a phone

## Rules the design must follow

- One look for all messages: red for failed, orange and blue for wait.
- An Admin Controller is the person who runs an organisation in ICE; a Zone Controller runs one zone.
- What the person typed stays on the page.
- It must work in a phone browser down to 360 px wide.
- English only at launch.

## In Figma

- [Nearest frame: a message when something worked](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=4720-285132)

## What it looks like today

**Orange: the person pressed again while ICE was still saving.** (computer)

<img src="../../pictures/organisation-and-admin/setup-save-messages-01-computer.png" alt="Orange: the person pressed again while ICE was still saving.">

**Blue: a save of the invitations is still running.** (computer)

<img src="../../pictures/organisation-and-admin/setup-save-messages-02-computer.png" alt="Blue: a save of the invitations is still running.">

---
<sub>Our list number: SETUP-NEW-01</sub>
