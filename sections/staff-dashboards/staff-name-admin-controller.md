# Staff: name an Admin Controller for an organisation

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**Please check and approve** · Not built yet · Needed for launch

An Admin Controller is a person who runs an organisation in ICE. When an organisation has none left, it asks ICE in writing, and an ICE operator (a member of ICE's own staff) invites a new one here.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%3A%20name%20an%20Admin%20Controller%20for%20an%20organisation&part=ICE-01.60.13%20Staff%3A%20name%20an%20Admin%20Controller%20for%20an%20organisation)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. Waits for the product owner: whether ICE may also name someone while an Admin Controller is active, whether the person must already be a member of the organisation, and where ICE raises the number.

## Screens and states to draw

- Tab "Admin Controllers", list: "Name", "Email", "Status", "Since"
- Second list "Invitations": "Name", "Email", "Status" (Waiting, Ended), "Ends", with the actions "Send again" and "Take back"
- Band when nobody is left: "This organisation has no active Admin Controller"
- Button "Name an Admin Controller", on, and off with "It already has an Admin Controller. They can add another one."
- Window: "Email", "Given name", "Family name", "Mobile", "Country", "Ticket reference", the check box "The request came from the registered email of the Authorised Person" and "Send invitation"
- Toast: "Invitation sent to [email]"
- Error: "It already has an Admin Controller"
- Error: "Its first set-up of an Admin Controller is not finished"
- Error: "The organisation is not open"
- Error: "This email belongs to someone who can't be named"
- Error: "This person is already invited"
- Send again, toast: "Sent again. It now ends on [date]."
- Send again, error: "Wait [seconds] seconds before sending again"
- Take back, confirm: "Take back the invitation to [name]? The link stops working."
- Take back, toast: "Invitation taken back"
- Error: "This invitation is no longer waiting"
- Error: "The organisation already has an Admin Controller"
- Email to the invited person: "ICE invites you to run [organisation]", "The organisation asked ICE to name you as its Admin Controller.", buttons "Accept" and "Not me"
- Page behind the email: accepted, ended, taken back, already answered
- How many are allowed: "Admin Controllers: [number] of [limit]" and "Raise the limit"
- Window for the limit: "New limit" and the ticket, then the toast "Limit saved"
- The tab, the email and the page on a phone

## Rules the design must follow

- The person must accept before anything changes.
- An organisation may have two Admin Controllers. ICE can raise this number.
- Planned: lowering the number removes nobody.
- Planned: a new link replaces the old one.
- Planned: the list also shows invitations that the organisation sent itself.
- Planned: the button works only while the organisation has no active Admin Controller.
- Planned: the email and the page are today's Admin Controller invitation with another first line.
- Planned: when the person says no, operators see it in this tab. They get no email.
- Planned: every change asks for a ticket reference, then for the password and the code from the authenticator app.

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.60.13, ICE-01.83.04</sub>
