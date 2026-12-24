# Staff dashboard: steps before a change is saved

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**🟠 Not from Figma: planned by us**

**Please check and approve** · Not built yet · Needed for launch

Every change that staff make follows the same steps: fill in the form with a ticket reference, confirm who you are, and for the biggest changes type the organisation's name.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%20dashboard%3A%20steps%20before%20a%20change%20is%20saved&part=ICE-01.106%20Staff%20dashboard%3A%20steps%20before%20a%20change%20is%20saved)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. No frame exists. The nearest screens are the two-step sign-in windows in Account Settings, Security. The product owner has not confirmed these steps yet.

## Screens and states to draw

- Window "Confirm it is you", in two steps: first the password, then the code from the authenticator app
- The same window, wrong entry: "The password or code is not right"
- The same window, too many tries: "Too many tries. Try again in [minutes] minutes"
- Field "Ticket reference", hint "The support request or ticket this belongs to, for example SUP-1024"
- Ticket reference, empty: "Enter a ticket reference"
- Ticket reference, wrong form: "Use letters, a dash and numbers, like SUP-1024"
- Field "Reason" with a counter to 500
- Line under both fields: "Do not write names or private details here."
- Type to confirm, wrong text: "This does not match"
- One window for every staff change: title, what will change, the ticket reference, and the button
- The same window with extra fields, and with a red warning and a red button
- While it works: the button is busy and the window cannot be closed
- Refused: the window stays open with everything typed and says why
- The answer got lost: "We do not know if it worked", with "Check again"
- Type to confirm: the organisation's name

## Rules the design must follow

- Every staff change is recorded.
- Planned: a ticket reference is a must for every change.
- Planned: one confirmation is good for 5 minutes. Within that time the window does not come back.
- Planned: the window opens over the form, and the form keeps what was typed. It also comes back when the 5 minutes end while a form is open.
- Planned: typing the name is asked only for suspend and delete. Pasting is allowed.
- Planned: the organisation's name and status show above the field, so staff can check it is the right one.
- Planned: a ticket reference is 2 to 10 capital letters or digits that start with a letter, then a hyphen, then 1 to 9 digits, for example SUP-1042.
- "Cancel" in the password window leads back to this window with everything typed.
- Escape and a click beside the window close it only while nothing is running.
- The keyboard focus never starts on a red button.
- A double click counts once.

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.106, ICE-01.106.20</sub>
