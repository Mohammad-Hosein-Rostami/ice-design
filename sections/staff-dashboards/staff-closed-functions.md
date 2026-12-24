# Staff: close a function for one organisation

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**🟠 Not from Figma: planned by us**

**Please check and approve** · Not built yet · Needed for launch

A tab on the page of one organisation. An ICE operator (a member of ICE's own staff) closes one zone or function for this organisation only, for a repair or a fault, and opens it again.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%3A%20close%20a%20function%20for%20one%20organisation&part=ICE-01.11.23%20Staff%3A%20close%20a%20function%20for%20one%20organisation)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. No frame exists. Our defaults; the product owner has not confirmed them yet.

## Screens and states to draw

- Table: "What is closed", "How" (Reading only, Off), "Why" (Maintenance, Service not available), "Message to people", "From", "Until", "State" (Planned, Active)
- Empty: "Nothing is closed for this organisation"
- Note on the page: "Closures for all of ICE are on the Notices page."
- In the window: a preview of what the customer sees in place of the function
- Toast: "[function] is closed for [organisation]"
- Confirm: "Open [function] again for [organisation]?"
- Toast: "[function] is open again"
- Error: "This was already ended"
- Take back a planned one before it starts
- The page on a phone
- Form: choose a zone, then the whole zone or one function; "Off" or "Reading only"; "Maintenance" or "Service not available"; now or a start time; an end time or "until I end it"
- List: "Active" with "End now", and "Planned" with "Cancel"
- Errors at their field: the end is before the start; the end is in the past
- The same function is already closed: its line in the list is marked
- Too many: "Ten are open. End one first."
- The shared space of Nomads: the list shows, but nothing can be added or ended here
- Line under the list: closures for all of ICE or for a whole ECOSystem are not in this list

## Rules the design must follow

- Only ICE operators can open this page.
- The customer sees the message in place of the closed function.
- The message has 200 characters at most.
- At most 10 can be open at once.
- Planned: people see the change after about 12 seconds.
- Planned: every change asks for a ticket reference, then for the password and the code from the authenticator app.
- In Collaboration one function can be closed alone: Messages, Calls, Calendar, Email, Groups, Data Contacts. Other zones close only as a whole.
- The admin area cannot be closed.
- Times are in the operator's own time zone, named beside the fields.
- A planned one turns active on the screen without a reload.

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.11.23, ICE-01.106.14</sub>
