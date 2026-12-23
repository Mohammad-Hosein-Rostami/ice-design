# Staff: close a function for one organisation

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**Please check and approve** · Not built yet · Needed for launch

A tab on the page of one organisation. An ICE operator (a member of ICE's own staff) closes one zone or function for this organisation only, for a repair or a fault, and opens it again.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%3A%20close%20a%20function%20for%20one%20organisation&part=ICE-01.11.23%20Staff%3A%20close%20a%20function%20for%20one%20organisation)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. No frame exists. Our defaults; the product owner has not confirmed them yet.

## Screens and states to draw

- Table: "What is closed", "How" (Read only, Closed), "Why" (Maintenance, Fault), "Message to people", "From", "Until", "State" (Planned, Closed now)
- Empty: "Nothing is closed for this organisation"
- Note on the page: "Closures for all of ICE are on the Notices page."
- Window "Close a function": "Zone or function", "Read only" or "Closed", "Maintenance" or "Fault", "Message to people", "From", "Until", "Ticket reference"
- In the window: a preview of what the customer sees in place of the function
- Too many: "There are already 10. End one first."
- Toast: "[function] is closed for [organisation]"
- Confirm: "Open [function] again for [organisation]?"
- Toast: "[function] is open again"
- Error: "This was already ended"
- Take back a planned one before it starts
- The page on a phone

## Rules the design must follow

- Only ICE operators can open this page.
- The customer sees the message in place of the closed function.
- The message has 200 characters at most.
- At most 10 can be open at once.
- Planned: people see the change after about 12 seconds.
- Planned: every change asks for a ticket reference, then for the password and the code from the authenticator app.

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.11.23</sub>
