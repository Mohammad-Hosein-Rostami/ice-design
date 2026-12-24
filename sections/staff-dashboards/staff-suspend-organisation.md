# Staff: suspend an organisation and bring it back

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**🟠 Not from Figma: planned by us**

**Please check and approve** · Not built yet · Needed for launch

An ICE operator (a member of ICE's own staff) stops a whole organisation, or opens it again. Its Admin Controllers (the people who run it) hear about it.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%3A%20suspend%20an%20organisation%20and%20bring%20it%20back&part=ICE-01.90.01%20Staff%3A%20suspend%20an%20organisation%20and%20bring%20it%20back)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. What the people of a stopped organisation see is in the section about billing, in the part about a blocked organisation. Waits for the product owner: whether ICE tells the Admin Controllers, and whether it gives the reason.

## Screens and states to draw

- Confirm "Suspend [organisation]?": "Its people can't use it until you reinstate it. Members, roles and data stay."
- In that window, the list "What goes on": "Running calls go on until people leave", "Open message screens close within about 5 minutes", "Reminders are still sent"
- In that window, a hint: "To close one function only, use Closed functions." Then the ticket, the typed name and the button "Suspend"
- Toast: "[organisation] is suspended"
- Error: "It is already suspended"
- Error: "This organisation is cancelled"
- Error: "This is the shared space of Nomads and can't be suspended"
- Confirm "Reinstate [organisation]?": "It goes back to: [status before]." Then the ticket and the button "Reinstate"
- Toast: "[organisation] is open again"
- Error: "It is not suspended"
- Blocked for an unpaid bill: "It is blocked because a bill is unpaid. It opens when the bill is paid."
- Email and bell to the Admin Controllers: "ICE has suspended [organisation]" with "Contact ICE Support"
- Email and bell to the Admin Controllers: "[organisation] is open again"
- Both windows on a phone
- Part "Status" on the organisation's page, active or in setup: the buttons "Suspend" and "Delete"
- The same part, suspended: "Suspended. Nobody of this organisation can use it. Nothing is deleted." with "Reinstate" and "Delete"
- The same part, cancelled: "Cancelled." with no button
- The same part, the shared space of Nomads: "This organisation belongs to all Nomads and cannot be suspended or deleted." with no button
- The answer got lost: "We do not know if it worked"
- Somebody else changed the status in the meantime: the part shows what is true now

## Rules the design must follow

- Only ICE operators can suspend and reinstate.
- Members, roles and data stay.
- People who also belong to other organisations keep working there.
- The organisation goes back to the status it had before, for example In setup.
- Planned: an organisation blocked for an unpaid bill is not opened here. It opens when the bill is paid.
- A Nomad is a person with no organisation. Their shared space cannot be suspended.
- Planned: the Admin Controllers are told, without the reason and without the staff member's name.
- Planned: every change asks for a ticket reference, then for the password and the code from the authenticator app.
- Planned: the window for bringing it back names the status it returns to.
- The keyboard focus never starts on a red button.

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.90.01, ICE-01.106.10</sub>
