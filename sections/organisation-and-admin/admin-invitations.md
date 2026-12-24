# Admin: the Invitations page, with its groups

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**🟠 Not from Figma: planned by us**

**Please draw** · Not built yet · Needed for launch

A page of its own in the menu, as you drew it. An Admin Controller (a person who runs the organisation in ICE) sees every invitation and how it stands, sends one again or cancels it, and makes groups of people who are invited together.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Admin%3A%20the%20Invitations%20page%2C%20with%20its%20groups&part=ICE-01.09.02%20Admin%3A%20the%20Invitations%20page%2C%20with%20its%20groups)

> The plan follows your page in place of the tab we built. The tab is what people see until the page is built. The setup's parts for groups are in "Invitations step: locked group, choosing people, date and time". Showing admins who failed in a group is our plan and not confirmed yet. The new words are not final: better ones are welcome. We have not yet compared the page with your frames in detail.

## Screens and states to draw

- The list: name, email, type, status and dates; "Resend" and "Cancel invitation" on pending and ended ones only
- A cancelled invitation in the list, with its mark
- An invitation to one zone, with the zone's name
- No invitations at all, and nothing found: two different texts
- A row with no known date: "Not recorded"
- A row whose invitation has ended, with "Resend"
- Loading, and failed with "Try again"
- Window "Cancel the invitation to [email]?": "The link in the invitation email stops working.", button "Cancel invitation"
- Message "The invitation to [email] is sent again"
- Message "The invitation to [email] is cancelled"
- Too soon: "This invitation was just sent. You can resend it in [number] seconds."
- Changed meanwhile: "This invitation is no longer open. The list is up to date now.", "This invitation no longer exists. The list is up to date now."
- Number cards while loading and when they could not load (no zeros)
- The list and the groups each fail alone: the other stays usable
- A group card: draft, scheduled, sending, sent, with its time and numbers
- An open group: its people with their state, and in plain words why somebody was skipped or failed
- A card "First invitation", for the people invited before groups were used
- No groups yet: one short text
- A sent group: one line says it is locked
- New group: choose people, time and message, in the same windows as the setup; the first time choice is "Send now"
- Nobody left to choose, or nobody on the setup's list
- Delete a group: the question names the group and how many people it has
- Somebody else changed the groups meanwhile: a message in the open window, the choice stays
- People who were taken meanwhile leave the choice: a message names them
- "New group" has to wait until the first invitation is sent
- A person whose data was deleted: a row without name and email
- Members page: a link to Invitations, where the tab was
- Phone layout of the page and its windows

## Rules the design must follow

- An invitation ends after 7 days and can be sent again.
- Figma's number cards: Total, Accepted, Pending, Expired. They count the whole organisation, whatever the filter.
- Each email address has one row, its newest invitation.
- 20 rows a page, with search by name and email and filters for status and type.
- The page opens only for Admin Controllers, and only after Go Live.
- A group's numbers are not added to the cards: a sent person is in both. A short text says so.
- A group that is not sent can be changed or deleted. A sent one cannot (not confirmed yet).
- Up to 100 groups.
- A group can have "Send now" or its own date and time.
- It must work in a phone browser down to 360 px wide.
- English only at launch.

## Nearest frames in Figma (not this part itself)

- [Invitations page](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9019-305701)
- [Invitations page, second frame](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9386-257030)
- [Actions on a group](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9019-305698)
- [Note beside the actions on a group](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9019-305699)
- [Question about groups](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9659-23387)

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.09.02, ICE-01.09.02.06, ICE-01.09.02.07, ICE-01.09.02.08, ICE-01.09.02.09</sub>
