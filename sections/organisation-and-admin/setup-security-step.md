# Organisation setup: Security step

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

The setup step where an organisation sees who manages it and chooses what each kind of controller may do, with one card for Admin, Zone and Module Controllers (people who run the organisation, one zone or one module).

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Organisation%20setup%3A%20Security%20step&part=ICE-01.22.01.02%20Organisation%20setup%3A%20Security%20step)

> The ready state was built from Figma; only the other states are ours. The pictures are older than the newest rules about the switches. The product owner chose this on purpose: the Admin Controller's own switches stay on and dimmed, and Figma's look of the switches is used in this step only.

## Screens and states to draw

- The step with all switches
- Loading: a loader, no text
- Failed to load: the reason and "Try again"
- For a person who may only look: no "Save & Next"
- As an ICE operator (staff who look after organisations) sees it: the full step, can be saved
- Below 1200 px: the three cards stack
- On a phone

## Rules the design must follow

- Every switch in the design stays, and each one really works.
- The Admin Controller's own switches are on and dimmed: they cannot be turned off.
- The row menu has one entry: "Edit".
- Turning off a role's right removes that right.
- There is one set of module switches at launch. After launch the set repeats for each module (our plan, not confirmed yet).
- Admins must use two-step sign-in; this is on by default.
- Hardware Token, Multi-Sign Approval and IP Allowlist are hidden at launch.
- Risky actions ask for the password again: deleting the organisation or a zone, exporting data, changing roles or admins, and changing security settings.
- A password has at least 12 characters.
- A sign-in lasts 12 hours at most, or less if the organisation sets it.
- It must work in a phone browser down to 360 px wide.
- English only at launch.

## Questions for you

- We built this step from frames you drew for a Nomad (a person with no organisation). Is that look right for an organisation too? A: yes, nothing changes. B: no, an organisation gets its own drawing, made for a team with several admins.

## In Figma

- [The Security step](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10253-101676)
- [Early idea for the same step, a concept only](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10254-562738)
- [The Security page for admins after setup](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9458-206882)

## What it looks like today

**The step, ready** (computer)

<img src="../../pictures/organisation-and-admin/setup-security-step-01-computer.png" alt="The step, ready">

**Loading** (computer)

<img src="../../pictures/organisation-and-admin/setup-security-step-02-computer.png" alt="Loading">

**Failed to load** (computer)

<img src="../../pictures/organisation-and-admin/setup-security-step-03-computer.png" alt="Failed to load">

**With no button that saves (older version)** (computer)

<img src="../../pictures/organisation-and-admin/setup-security-step-04-computer.png" alt="With no button that saves (older version)">

**Tablet width** (computer)

<img src="../../pictures/organisation-and-admin/setup-security-step-05-computer.png" alt="Tablet width">

**Phone** (phone)

<img src="../../pictures/organisation-and-admin/setup-security-step-06-phone.png" alt="Phone" width="300">

---
<sub>Our list number: ICE-01.22.01.02, ICE-01.20.07</sub>
