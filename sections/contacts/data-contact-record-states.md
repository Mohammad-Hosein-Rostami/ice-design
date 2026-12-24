# Data Contacts: loading and errors in one record

[All sections](../../README.md) › [ICE Contacts and Data Contacts](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

Data Contacts are private records a person keeps about people who may not use ICE. A record opens in a side panel to view or edit it. These are the states of that panel when it is not ready or a save does not work.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Data%20Contacts%3A%20loading%20and%20errors%20in%20one%20record&part=ICE-01.56.11%20Data%20Contacts%3A%20loading%20and%20errors%20in%20one%20record)

> All are built.

Small: loading, empty and could not load. It is also on the [quick check page](../../quick-check/contacts.md) of this section.

## Texts and states to check

- Loading, in the view and in the edit panel
- The record is gone: "This contact is no longer available"
- Somebody changed it in the meantime: "This action conflicts with a recent change. Refresh and try again"
- Wrong fields: "Check the highlighted fields and try again"
- Text under a field: "This field is required", "Enter a valid email address", "This value is already in use", "Check this value"
- The same on a phone

## Rules the design must follow

- Each problem has its own message.

## Questions for you

- One text says "Refresh and try again", but the panel has no button for that. Add a button, or change the text? A button is quicker for people. New text needs no new control.
- A note in Figma says "Sliders may change to this design". We think a slider is the panel that comes in from the side when you open or edit a contact. Do all these panels follow the newer design? A: yes. B: no, they stay as drawn, and the note can go.

## Nearest frames in Figma (not this part itself)

- [View panel, nearest frame](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=2376-158378)
- [Edit panel, nearest frame](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=1807-132590)
- [The note "Sliders may change to this design"](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=19137-611915)

## What it looks like today

**A person's details still loading.** (computer)

<img src="../../pictures/contacts/data-contact-record-states-01-computer.png" alt="A person's details still loading.">

**The person was deleted by somebody else.** (computer)

<img src="../../pictures/contacts/data-contact-record-states-02-computer.png" alt="The person was deleted by somebody else.">

**Somebody else changed the person at the same time.** (computer)

<img src="../../pictures/contacts/data-contact-record-states-03-computer.png" alt="Somebody else changed the person at the same time.">

**The server refused two fields, on a phone.** (phone)

<img src="../../pictures/contacts/data-contact-record-states-04-phone.png" alt="The server refused two fields, on a phone." width="300">

---
<sub>Our list number: ICE-01.56.11</sub>
