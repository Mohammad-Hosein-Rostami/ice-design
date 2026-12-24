# Staff: name an Admin Controller for an organisation

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**🟠 Not from Figma: planned by us**

**Please check and approve** · Not built yet · Needed for launch

An Admin Controller is a person who runs an organisation in ICE. When an organisation has none left, it asks ICE in writing, and an ICE operator (a member of ICE's own staff) invites a new one here.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%3A%20name%20an%20Admin%20Controller%20for%20an%20organisation&part=ICE-01.60.13%20Staff%3A%20name%20an%20Admin%20Controller%20for%20an%20organisation)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. Waits for the product owner: whether the person must already be a member of the organisation.

## Screens and states to draw

- Tab "Admin Controllers", list: "Name", "Email", "Status", "Since"
- Second list "Invitations", with the action "Send again"
- Band when nobody is left: "This organisation has no active Admin Controller"
- Button "Name an Admin Controller", on while a place is free, and off when all places are taken
- Window: "Email", "Given name", "Family name", "Mobile", "Country", "Ticket reference", the check box "The request came from the registered email of the Authorised Person" and "Send invitation"
- Toast: "Invitation sent to [email]"
- Error: "Its first set-up of an Admin Controller is not finished"
- Error: "The organisation is not open"
- Error: "This email belongs to someone who can't be named"
- Error: "This person is already invited"
- Send again, toast: "Sent again. It now ends on [date]."
- Send again, error: "Wait [seconds] seconds before sending again"
- Error: "This invitation is no longer waiting"
- Email to the invited person: "ICE invites you to run [organisation]", "The organisation asked ICE to name you as its Admin Controller.", buttons "Accept" and "Not me"
- Page behind the email: accepted, ended, already answered
- How many are allowed: "Admin Controllers: [number] of [limit]" and "Raise the limit"
- Window for the limit: "New limit" and the ticket, then the toast "Limit saved"
- The tab, the email and the page on a phone
- First line of the part: whether the organisation has an active Admin Controller
- Invitations: name, email, state and "Valid until"
- "Correct and send again": the form with the fields filled in; the mobile number is empty and stays unchanged unless a new one is typed
- An invitation sent by somebody else: "Only the person who sent this can correct it"
- An ended invitation: "Name them again" opens the form with name and email filled in
- Error: the organisation is suspended
- Error: all places are taken, with the number
- Error: the person already has an ICE account; only a new person can be named here
- The places in one line: "2 places: 1 admin, 1 open invitation" with "Change"
- All places taken: "2 of 2 places are taken", and naming is off
- Window for the number of places: 1 to 20; a number under today's says that nobody loses the role and nobody new can be named
- The same number again: "Nothing changed"

## Rules the design must follow

- The person must accept before anything changes.
- An organisation may have two Admin Controllers. ICE can raise this number.
- Planned: lowering the number removes nobody.
- Planned: a new link replaces the old one.
- Planned: the list also shows invitations that the organisation sent itself.
- The button works while a place is free.
- Planned: the email and the page are today's Admin Controller invitation with another first line.
- Planned: when the person says no, operators see it in this tab. They get no email.
- Planned: every change asks for a ticket reference, then for the password and the code from the authenticator app.
- Nobody can take an invitation back.
- After a refusal the fields keep what was typed.
- The fields are the same as on the page in the organisation's own setup.
- Above the form stands what to check first: the request came in writing from the Authorised Person's registered email.
- Sending again is possible after 60 seconds, with a countdown.
- The shared space of Nomads has no such part.
- An open invitation takes a place.
- In a suspended organisation the number of places can be changed, but nobody can be named.

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.60.13, ICE-01.83.04, ICE-01.106.12, ICE-01.106.13</sub>
