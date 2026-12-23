# Admin: invitations list and cancel

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**Please choose** · Built with our own simple design · Needed for launch

An admin sees the invitations that are still open, sends one again or cancels it. We built this as a tab of the Members page; Figma has a page of its own with number cards and groups.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Admin%3A%20invitations%20list%20and%20cancel&part=ICE-01.09.02%20Admin%3A%20invitations%20list%20and%20cancel)

> The product owner chose this on purpose: the tabs Members and Invitations on one page, and "Resend" on an invitation that has ended. The plan is to move towards your page. No picture was found.

## Screens and states to draw

- The list: columns "Email", "Last sent", "Expires", "Actions"; buttons "Resend" and "Cancel invitation"
- A row with no known date: "Not recorded"
- A row whose invitation has ended, with "Resend"
- Empty: "There are no open Invitations"
- Loading, and failed with "Try again"
- Window "Cancel the invitation to [email]?": "The link in the invitation email stops working.", button "Cancel invitation"
- Message "The invitation to [email] is sent again"
- Message "The invitation to [email] is cancelled"
- Too soon: "This invitation was just sent. You can resend it in [number] seconds."
- Changed meanwhile: "This invitation is no longer open. The list is up to date now.", "This invitation no longer exists. The list is up to date now."
- If your page is followed: its number cards at zero, no groups yet, and a group being created, deleted or getting new people
- Phone layout

## Rules the design must follow

- An invitation ends after 7 days and can be sent again.
- Figma's number cards: Total, Accepted, Pending, Expired.
- It must work in a phone browser down to 360 px wide.
- English only at launch.

## Questions for you

- Keep the invitations as a tab of the Members page, or make them a page of their own as in Figma, with number cards and groups?

## In Figma

- [Invitations page](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9019-305701)
- [Invitations page, second frame](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9386-257030)
- [Actions on a group](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9019-305698)

*No picture yet.*

---
<sub>Our list number: ICE-01.09.02</sub>
