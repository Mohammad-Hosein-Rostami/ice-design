# Zone members and inviting to a zone

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

A Zone Controller is a person who runs one zone (one big area of ICE). Here they see the people in their zone, invite new ones and remove people from the zone.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Zone%20members%20and%20inviting%20to%20a%20zone&part=ICE-01.22.01.07%20Zone%20members%20and%20inviting%20to%20a%20zone)

> The page and the invite window are built. Sending an invitation again, seeing only the own zones' invitations, and names in place of email addresses are not built yet. The words "Name not available" and "Invited person" are not final: better ones are welcome. The product owner chose this on purpose: names only, no email addresses in this list. The frames are in a general style, not in ICE's look. No picture was found. Built today: the list also has the column "Email", between "Name" and "Membership".

## Screens and states to draw

- The page: title "Zone Members", line "Invite people to your zones and manage the people who joined through them", one list per zone, button "Invite Member"
- The list with names only: columns "Name", "Membership", "Status", "Actions"
- A person with no name. Planned: "Name not available"
- A waiting invitation with no name. Planned: "Invited person", with the date the invitation ends
- Planned: search by name, and pages for a long list
- Planned: each row shows if the person came by this zone's invitation or the organisation's
- Loading
- Failed: the reason and "Try again"
- Empty: "No one has joined [zone] through an invitation yet"
- A person who runs no zone: "You do not manage the members of any zone"
- No access: "Access Denied"
- Invite window: "Invite a Member to [zone]", field "Email", choice "Membership" with "Staff" and "Sponsored", button "Send Invitation"
- Refused under Email: "An invitation to this email is already pending"
- Refused under Email: "This person is already a member of the organisation"
- Refused under Email: "This person's membership is suspended. Reinstate them instead of inviting them again"
- Refused as a message: "This organisation can't send invitations right now"
- Message "Invitation sent to [email]"
- Waiting invitations with "Cancel Invitation" and, planned, send again
- Cancel question: today "Cancel the invitation to [email]?"; planned with the name and the end date in place of the email. Then the message "Invitation to [email] cancelled"
- Remove from the zone, with a reason, and the message "[name] was removed": see the part "Take a person out of one zone, and give it back"
- Phone layout
- Planned: nobody found, with "Search by name"

## Rules the design must follow

- A Zone Controller sees only the people and invitations of their own zones.
- They see names only, never other people's email addresses.
- Remove takes away this zone only; the person stays in the organisation.
- They cannot suspend anyone, or remove anyone from the organisation.
- Only the Admin Controller (the person who runs the organisation) names Zone Controllers.
- A Zone Controller cannot remove themselves or an Admin Controller.
- The reason has up to 500 characters.
- It must work in a phone browser down to 360 px wide.
- English only at launch.
- Planned: the list shows everyone who can enter the zone, also people invited to the whole organisation, so no text may say "invited to this zone".

## Nearest frames in Figma (not this part itself)

- [Zone Controller: members](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10201-74415)
- [Zone Controller: members, second frame](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10201-74588)
- [Zone Controller: members, third frame](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10201-74696)
- [Zone Controller: members, fourth frame](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10201-74908)
- [Zone Controller: empty lists](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10201-75043)
- [Changing a person's zone access](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10235-61910)

## What it looks like today

**The people of two zones; nobody has joined the second one yet.** (computer)

<img src="../../pictures/organisation-and-admin/zone-members-01-computer.png" alt="The people of two zones; nobody has joined the second one yet.">

**The invited person is already in the organisation.** (computer)

<img src="../../pictures/organisation-and-admin/zone-members-02-computer.png" alt="The invited person is already in the organisation.">

**The question before a person is removed.** (computer)

<img src="../../pictures/organisation-and-admin/zone-members-03-computer.png" alt="The question before a person is removed.">

**The page on a phone.** (phone)

<img src="../../pictures/organisation-and-admin/zone-members-04-phone.png" alt="The page on a phone." width="300">

---
<sub>Our list number: ICE-01.22.01.07, ICE-01.84.04, ICE-01.60.24, ICE-01.22.01, ICE-01.60.06.12, ICE-01.60.06.13</sub>
