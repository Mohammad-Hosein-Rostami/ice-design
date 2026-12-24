# Email: error messages

[All sections](../../README.md) › [Messages and Email](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

What people see in ICE Email when folders or mails cannot load, or when a mail cannot be sent. Most errors show as a bar above the list, the open mail or the writing form.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Email%3A%20error%20messages&part=ICE-01.54.18%20Email%3A%20error%20messages)

> The texts are the ones people see today. You may suggest better ones. Built today: when a mail could not be sent, the message has no "Retry" button; the person presses "Send" again. Built today: an empty receiver or subject says "This field is required" under the field. The red bar for a wrong field stands below the message, so the person must scroll down to see it; the picture does not show it.

Small: short messages and texts. It is also on the [quick check page](../../quick-check/messages-and-email.md) of this section.

## Texts and states to check

- The error bar above the mail list, above an open mail, and above the writing form
- Mail not sent: "Email could not be sent. Check your draft and try again." with the button "Retry"
- Not signed in any more: "Sign in to continue"
- No access: "You do not have access to this content"
- A field is wrong, such as the receiver or the subject: "Check the highlighted fields and try again", with a text under the field
- Too many mails: "Too many requests — try again after the waiting period", with the countdown "Try again in 30 seconds"
- No connection: "Unable to connect — try again"
- The mail is gone: "This item is no longer available"
- The mail changed somewhere else: "This item changed — refresh and try again"
- Any other error: "Something went wrong — try again"
- Email is not available right now
- The error bar on a phone
- Planned, at the field: a receiver who cannot get this mail: "<name> cannot receive email from you."
- Planned: two receivers refused, both named
- Planned: the error bar above the writing form with only the general text, when the detail stands at the field

## Rules the design must follow

- A field error names the field in the person's own language.
- What the person typed stays after an error.
- A person can send up to 60 mails in an hour.
- A mail can have up to 10 files, 25 MB in total. The subject can be up to 255 characters.
- The button to try again works only after the countdown ends.
- Planned: an error of a field shows once, at the field, and not a second time in the bar.
- The names used are the ones on the page: To, Cc, Bcc, Subject, Message and Attachments. A technical name never shows.
- An error without a field on the page shows only the general text in the bar.
- When the person has no name any more, the name of the field is used.

## Nearest frames in Figma (not this part itself)

- [Email page, nearest frame](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=19697-406750)
- [Loading, for the look](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=19718-571922)

## What it looks like today

**No connection: the red bar above the mail list, with a button to try again.** (computer)

<img src="../../pictures/messages-and-email/email-errors-01-computer.png" alt="No connection: the red bar above the mail list, with a button to try again.">

**Too many requests in an open mail: the button waits until the countdown ends.** (computer)

<img src="../../pictures/messages-and-email/email-errors-02-computer.png" alt="Too many requests in an open mail: the button waits until the countdown ends.">

**The mail could not be sent. What the person wrote stays.** (computer)

<img src="../../pictures/messages-and-email/email-errors-03-computer.png" alt="The mail could not be sent. What the person wrote stays.">

**A field is wrong: a text under the field.** (computer)

<img src="../../pictures/messages-and-email/email-errors-04-computer.png" alt="A field is wrong: a text under the field.">

---
<sub>Our list number: ICE-01.54.18, ICE-01.54.04.04</sub>
