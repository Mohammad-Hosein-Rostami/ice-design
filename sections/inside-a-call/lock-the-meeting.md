# Lock and unlock a meeting

[All sections](../../README.md) › [Inside a call](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

The host closes the meeting to new people, from the menu at the top of the people list or from the call settings. A small lock shows at the top of the call.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Lock%20and%20unlock%20a%20meeting&part=ICE-01.22.02.18%20Lock%20and%20unlock%20a%20meeting)

> Our choice so far: a host locks the meeting, and there is no meeting password. Two older windows, "Lock Meeting" with a password and "This meeting requires a password", are switched off; please do not design them. Planned, not confirmed by the product owner: an invited person who has not arrived yet is kept out of a locked meeting; the message they read is in "Messages: you could not enter the call". Ships as built; the new design can come after launch.

Small: small details on a page. It is also on the [quick check page](../../quick-check/inside-a-call.md) of this section.

## Texts and states to check

- "Lock the meeting" and "Unlock the meeting" in the menu of the people list
- The switch "Lock the meeting" in the call settings, off and on
- The lock sign at the top of the call, with "Meeting Locked" on hover
- The messages "Meeting Locked" and "Meeting Unlocked"
- The phone layout

## Rules the design must follow

- Only the host's side can lock and unlock.
- There is no meeting password.
- Planned: while a meeting is locked, it does not ring people who could not come in.
- Planned: a call that is ringing when the host locks it stops ringing at once and shows as a missed call. If the host unlocks it soon after, it rings again.
- Planned: when the connection of the whole call breaks, the people who were inside come back in without asking.

## Nearest frames in Figma (not this part itself)

- [Nearest frame, not this part itself: an older guest page with a password, not used](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=6498-252234)
- [Nearest frame, not this part itself: the people list with the host's controls](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=1143-149434)

## What it looks like

**"Lock the meeting" in the menu at the top of the people list.** (computer)

<img src="../../pictures/inside-a-call/lock-the-meeting-01-computer.png" alt="'Lock the meeting' in the menu at the top of the people list.">

**The meeting is locked: the short message "Meeting Locked".** (computer)

<img src="../../pictures/inside-a-call/lock-the-meeting-02-computer.png" alt="The meeting is locked: the short message 'Meeting Locked'.">

**The lock at the top of the call, with "Meeting Locked" under the pointer.** (computer)

<img src="../../pictures/inside-a-call/lock-the-meeting-03-computer.png" alt="The lock at the top of the call, with 'Meeting Locked' under the pointer.">

**The switch "Lock the meeting" in the call settings, on.** (computer)

<img src="../../pictures/inside-a-call/lock-the-meeting-04-computer.png" alt="The switch 'Lock the meeting' in the call settings, on.">

---
<sub>Our list number: ICE-01.22.02.18, ICE-01.53.65, ICE-01.53.118, ICE-01.53.119</sub>
