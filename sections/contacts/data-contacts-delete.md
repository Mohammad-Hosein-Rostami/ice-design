# Data Contacts: delete a record, and undo

[All sections](../../README.md) › [ICE Contacts and Data Contacts](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

Data Contacts are private records a person keeps about people who may not use ICE. This is the question before a record is deleted, and the messages after it.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Data%20Contacts%3A%20delete%20a%20record%2C%20and%20undo&part=ICE-01.56.13%20Data%20Contacts%3A%20delete%20a%20record%2C%20and%20undo)

> Figma has the messages "Contact Deleted" and "Contact Restored", so they need no new drawing. The question, and an Undo that fails, are ours. Built today: when Undo fails, the button still says "Undo", and the reason is in a red box under the message.

Small: small windows that ask something. It is also on the [quick check page](../../quick-check/contacts.md) of this section.

## Texts and states to check

- The question: "Are You sure You want to delete This Contact?" with "Delete" and "Cancel"
- Could not be deleted
- Undo did not work: the reason in the same message, with "Retry"
- Undo has to wait: "Too many requests. Try again in <number> seconds"

## Rules the design must follow

- A delete can be undone from the message that shows right after it: "Contact Deleted" with "Undo", then "Contact Restored".
- The question comes from three places: the list, the view panel and the edit panel.
- The record can be brought back as long as the message shows, so a failed Undo keeps the message open.

## In Figma

- [Message with Undo](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=3391-181871)
- [Message with Undo, second state](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=3391-183184)

## What it looks like today

**The question before a person is deleted from Data Contacts.** (computer)

<img src="../../pictures/contacts/data-contacts-delete-01-computer.png" alt="The question before a person is deleted from Data Contacts.">

**The person could not be deleted.** (computer)

<img src="../../pictures/contacts/data-contacts-delete-02-computer.png" alt="The person could not be deleted.">

**The person was deleted, and "Undo" did not work.** (computer)

<img src="../../pictures/contacts/data-contacts-delete-03-computer.png" alt="The person was deleted, and 'Undo' did not work.">

---
<sub>Our list number: ICE-01.56.13</sub>
