# Admin: Add Staff and Add Sponsored Member

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**🟠 Not from Figma: planned by us**

**Please draw** · Not built yet · Needed for launch

After Go Live, an Admin Controller (a person who runs the organisation in ICE) invites more people. They choose people from the setup's list or type in somebody new, give roles, write a message and send. Sponsored members are outside people the organisation brings in; they get the same page with their own roles.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Admin%3A%20Add%20Staff%20and%20Add%20Sponsored%20Member&part=ICE-01.60.04%20Admin%3A%20Add%20Staff%20and%20Add%20Sponsored%20Member)

> Two points wait for the product owner: may an admin type in a new person here (we plan yes), and when does ICE ask for the password again before sending. The words are not final: better ones are welcome. If a frame of yours already draws one of these moments, yours wins. When all seats are taken, a window of its own shows: it is in the section "ICE staff dashboard".

## Screens and states to draw

- Members page: the two buttons that open these pages
- Choose people by role, with search and "Select all"; people who are members, suspended or invited already have a mark and cannot be chosen
- The selected list: one row a person, with their roles and "Remove"
- Nobody to choose: the setup's list is empty, or everybody on it is a member
- A line with the number of people left out because their row has an open error
- Form "New person": given name, family name, email, one or more roles; its errors under the fields
- A typed person in the selected list, with "Change" and "Remove"
- The typed email is selected already, or is on the setup's list
- No roles yet, with a link to Roles & Permissions; the roles could not load, with "Try again"
- More than 100 people, and a message that is too long: said before sending
- Sending
- The connection broke: some may be invited already, and sending again invites nobody twice
- Result for each person: invited, already invited, already a member, suspended, wrong role, failed
- Result when all failed for one reason: the reason once at the top
- "Try again" for the failed ones, and the ways on: to Invitations, or add more people
- Question before leaving with people chosen
- Add Sponsored Member: the same screens with sponsored roles
- Phone layout of each step

## Rules the design must follow

- Only Admin Controllers, and only after Go Live.
- Up to 100 people at once, each with at least one role and at most 20.
- A message has up to 5,000 characters.
- The email goes out at once, and the person joins when they accept (not confirmed yet).
- A typed person is only invited; they are not added to the setup's list.
- Somebody who is planned in a group that is not sent yet can be chosen; a mark says that the group will then leave them out.
- "Already invited" must not sound like an error.
- Somebody who is Staff cannot also be Sponsored.
- The four sponsored roles Affiliate, Associate, Consultant and Partner are always there.
- It must work in a phone browser down to 360 px wide.
- English only at launch.

## Questions for you

- Your frames for a sponsored member have one step fewer than those for staff. Is that on purpose, or is a frame missing?

## Nearest frames in Figma (not this part itself)

- [Add staff, step 1](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8929-204555)
- [Add staff, step 2](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8929-204657)
- [Add staff, step 3](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8929-204772)
- [Add staff, step 4](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8929-204901)
- [Add a sponsored member, step 1](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8934-205785)
- [Add a sponsored member, step 2](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8934-205876)
- [Add a sponsored member, step 3](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8934-205964)
- [Sponsored list with a message](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8934-207880)
- [Question about the invitation email](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9385-256889)

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.60.04, ICE-01.60.04.05, ICE-01.60.04.06, ICE-01.60.04.07, ICE-01.60.04.08</sub>
