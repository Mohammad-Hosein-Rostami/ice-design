# Let ICE staff look inside

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**Please draw** · Not built yet · Needed for launch

ICE staff cannot read a customer's chats, emails, files or recordings on their own. When they need to, the customer sees a request, says yes or no, and can later see it again on the same page.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Let%20ICE%20staff%20look%20inside&part=ICE-01.09.14%20Let%20ICE%20staff%20look%20inside)

> This is a screen for customers, so it needs your design. The page "ICE staff access" is one page with all these states. Open, waits for the product owner: whether a second staff member must also agree. ICE has one staff role now, the ICE operator, so this is asked again. Also open: the choices of time, whether the customer can end the access early, and whether the member is told. Waits for the lawyer: what the other people in a shared conversation must be told.

## Screens and states to draw

- Bell: "ICE asks to see something in [organisation]"
- Email "ICE asks for your permission": what, why, how long, the request number, "Nothing is opened unless you agree.", "It ends by itself on [date] if nobody answers." and the button "See the request"
- Page "ICE staff access" in Admin, Security: "ICE asks to see", "What", "Why", "For how long", "Request number", "Asked on"
- On that page: "Staff can only look. They can't change, send or download anything." and "You can end it at any time."
- Buttons: "Allow for [length]" and "Don't allow"
- After yes: "Allowed until [time]"
- After no: "Not allowed. ICE is told."
- Someone else was first: "[name] already answered this"
- Too late: "This request has ended"
- Access is on: the card "Open now: [what], until [time]" with "End now"
- Confirm: "End ICE's access now?"
- Toast: "Access ended"
- List "Earlier requests": "What", "Asked", "Answer", "Answered by", "Ended"
- No request yet: "ICE has never asked for access"
- The same page for a Nomad, in Account, Security: "your account" in place of the organisation, and the line "Others in this conversation may be visible too"
- Bell to a member whose chat, email or file is opened: "[admin] let ICE look at [what] until [time]"
- Loading, and could not load
- Phone layout

## Rules the design must follow

- Any Admin Controller (a person who runs the organisation) can say yes. A Nomad (a person with no organisation) says yes for themselves.
- The access ends by itself after a set time, and it is recorded.
- Without a yes, ICE staff see only basic facts: names, counts and status.
- Customers do not see visits of ICE staff in their own Activity Log. This page lists only the requests the customer was asked about, not what staff did.
- Planned: the two buttons look equal. Neither one is made to stand out.
- Planned: the choices are 1, 2 or 4 hours, and the customer can end the access early.
- Planned: the customer has 12 hours to answer and gets one reminder.
- Planned: the email has no button to agree. The answer is given after signing in.
- Planned: before "Allow", the customer enters the password and code again.
- Planned: the member whose content is opened gets a bell notice, without the staff member's name.
- It must work in a phone browser down to 360 px wide.
- English only at launch.

## In Figma

- [Nearest frame: admin Security page](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9458-206882)

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.09.14</sub>
