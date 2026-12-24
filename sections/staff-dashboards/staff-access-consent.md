# Let ICE staff look inside

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please draw** · Not built yet · Needed for launch

ICE staff cannot read a customer's chats, emails, files or recordings on their own. When they need to, the customer sees a request, says yes or no, and can later see it again on the same page.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Let%20ICE%20staff%20look%20inside&part=ICE-01.09.14%20Let%20ICE%20staff%20look%20inside)

> This is a screen for customers, so it needs your design. It is one page with all these states. Waits for the product owner: whether a member is told, and whether the page may still say "ICE Support". Waits for the lawyer: what the other people in a shared conversation must be told.

## Screens and states to draw

- Bell: "ICE asks to see something in [organisation]"
- Email "ICE asks for your permission": what, why, how long, the request number, "Nothing is opened unless you agree.", "It ends by itself on [date] if nobody answers." and the button "See the request"
- After yes: "Allowed until [time]"
- After no: "Not allowed. ICE is told."
- Someone else was first: "[name] already answered this"
- Too late: "This request has ended"
- Confirm: "End ICE's access now?"
- Toast: "Access ended"
- For a Nomad: "your account" in place of the organisation, and the line "Others in this conversation may be visible too"
- Not decided yet: a bell notice to a member whose groups are opened
- Loading, and could not load
- Phone layout
- Page "ICE access" in the account, with its menu row right after Security. The row shows only when there is or was a request
- Waiting card: "ICE Support asks to read content", the organisation (or "your own groups"), the reason, the ticket reference, how long, and "Without an answer this request ends on [date]"
- On the card, what a yes opens: messages, announcements and files in the groups, for reading only. And what stays closed: private chats, email, calls, calendars and contacts
- Buttons "Allow" and "Refuse", each with a short window that says again what will happen; then the password check
- Running card: "ICE Support can read until [time]" with "End access now", which asks once and needs no password
- Earlier requests of the last 90 days: date, organisation, reason, answer, who answered, and when it ended
- An Admin Controller of two organisations: both requests, each with the organisation's name
- Nothing for this person: "There is no request for you"
- Could not load, with "Try again", as its own text
- Email to the other Admin Controllers after a yes: who allowed it and until when

## Rules the design must follow

- Any Admin Controller (a person who runs the organisation) can say yes. A Nomad (a person with no organisation) says yes for themselves.
- The access ends by itself after a set time, and it is recorded.
- Without a yes, ICE staff see only basic facts: names, counts and status.
- Customers do not see visits of ICE staff in their own Activity Log. This page lists only the requests the customer was asked about, not what staff did.
- Planned: the two buttons look equal. Neither one is made to stand out.
- Planned: the email has no button to agree. The answer is given after signing in.
- Planned: before "Allow", the customer enters the password and code again.
- It must work in a phone browser down to 360 px wide.
- English only at launch.
- Planned: the choices are 1, 4 or 24 hours, and the customer can end the access early.
- Planned: the customer has 7 days to answer.
- One page for every ECOSystem and for Nomads.
- A person who opens the email while signed out lands on this page after signing in.
- Neither button is chosen beforehand, and "Refuse" is as easy to reach as "Allow".
- Times are in the person's own time zone.
- Planned: the name of the ICE staff member never shows.

## In Figma

- [Nearest frame: admin Security page](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9458-206882)
- [Security cards: nearest frame for the look](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9458-206882)

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.09.14, ICE-01.106.03.06</sub>
