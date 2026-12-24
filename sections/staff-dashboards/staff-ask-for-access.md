# Staff: ask to see a customer's content

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**🟠 Not from Figma: planned by us**

**Please check and approve** · Not built yet · Needed for launch

Staff cannot read a customer's chats, emails, files or recordings on their own. When a request for help needs it, they ask to read the groups, for a short time, and say why.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%3A%20ask%20to%20see%20a%20customer%27s%20content&part=ICE-01.106%20Staff%3A%20ask%20to%20see%20a%20customer%27s%20content)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. Decided: no second staff member has to agree.

## Screens and states to draw

- Window "Ask for access": "Whose" (organisation or person)
- "Why" (the customer reads this) and "Ticket reference"
- Preview: "This is what the customer sees", then the button "Send"
- Toast: "Request sent. The customer is asked now."
- Error: "You already have a request for this"
- The window on a phone
- Part "Content access" on the page of an organisation and on the page of a Nomad, nothing running: the button "Ask for access"
- The same part, waiting: since when, until when the customer can answer, and "Withdraw"
- The same part, allowed: "Open until [time]", with "Read content" and "End access"
- The same part, refused or ended: the last answer with its date, and "Ask for access" again
- Window: a reason from a short list, 1, 4 or 24 hours, and the ticket reference; then the password check
- Window when nobody can answer: the organisation has no Admin Controller, with a link to the part Admin Controllers

## Rules the design must follow

- Every ICE operator (a member of ICE's own staff) follows this path.
- Nothing opens before the customer has said yes.
- The order is: staff ask, the customer agrees, staff look, the time ends.
- Access always has an end time and is recorded.
- The window opens from a support request, a person or an organisation.
- Planned: the choices are 1, 4 or 24 hours.
- Planned: staff can read, and download files. They cannot write or delete.
- Planned: a yes opens the messages, announcements and files of the groups; for a Nomad, only of the groups they own. Private chats, email, calls, calendars and contacts stay closed.
- Planned: "Withdraw" and "End access" also ask for the ticket reference and the password check.
- Planned: an operator sees only their own request.
- The part changes by itself when the customer has answered.
- A single member of an organisation has no such part; the organisation is asked.

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.106, ICE-01.106.03.03</sub>
