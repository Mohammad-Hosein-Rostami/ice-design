# Invitations step: locked group, choosing people, date and time

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

In the Invitations step an admin puts people in groups and sets when each group gets its invitation. These are the moments that the frames do not show.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Invitations%20step%3A%20locked%20group%2C%20choosing%20people%2C%20date%20and%20time&part=ICE-01.09.25%20Invitations%20step%3A%20locked%20group%2C%20choosing%20people%2C%20date%20and%20time)

> Open for the product owner: today an admin sees only how many invitations failed. Should they also see for whom? Leave room for a list. No picture was found.

## Screens and states to draw

- Group going out: badge "Sending", blue bar "Invitations are being sent. This group can no longer be changed."
- Group gone out: badge "Sent", blue bar "Invitations were sent. This group can no longer be changed."
- Its numbers: "[number] invitations sent", "[number] invitations waiting", "[number] people skipped", "[number] invitations failed"
- Choosing people, nobody uploaded: "No members to invite yet. Add them in the members step."
- Choosing people, nothing found: "No groups or members match your search"
- Choosing people, all taken: "All groups have been selected"
- Note: "[number] people are left out because their import has an open issue. Fix it in the members step."
- Date in the past, red: "Choose a date and time that have not passed"
- Other time zone, grey: "Saved in the [zone] time zone. Changing the date or time uses your browser's time zone."
- Under the message: "[number] / [number] characters", also when it is too long
- Message "Invitations Saved"
- Phone layout, with the schedule window
- For the Invitations and Add Staff pages: a small mark on a person, such as "Member" or "Group B"
- For the same pages: a person who cannot be chosen, still readable, with the reason

## Rules the design must follow

- A locked group shows no edit and no delete.
- Up to 100 groups and 20,000 people; a message has up to 5,000 characters.
- A group goes out at Go Live, 7 or 14 days after it, or on a chosen date.
- It must work in a phone browser down to 360 px wide.
- English only at launch.
- A mark and "cannot be chosen" are two things: somebody can have a mark and still be chosen.
- "Select all" skips people who cannot be chosen.

## Nearest frames in Figma (not this part itself)

- [Board of groups](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=3419-125471)
- [Board of groups, second frame](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=2735-90223)
- [Choosing people](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=2735-89783)
- [Schedule window](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=2752-93265)

## What it looks like today

**Choosing people: nobody has this name, and three people are left out because of an open issue.** (computer)

<img src="../../pictures/organisation-and-admin/setup-invitations-states-01-computer.png" alt="Choosing people: nobody has this name, and three people are left out because of an open issue.">

**The saved date has passed, and it was saved in another time zone.** (computer)

<img src="../../pictures/organisation-and-admin/setup-invitations-states-02-computer.png" alt="The saved date has passed, and it was saved in another time zone.">

---
<sub>Our list number: ICE-01.09.25, ICE-01.09.02.05</sub>
