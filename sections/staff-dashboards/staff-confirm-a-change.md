# Staff dashboard: steps before a change is saved

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**Please check and approve** · Not built yet · Needed for launch

Every change that staff make follows the same steps: fill in the form with a ticket reference, confirm who you are, and for the biggest changes type the organisation's id.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%20dashboard%3A%20steps%20before%20a%20change%20is%20saved&part=ICE-01.106%20Staff%20dashboard%3A%20steps%20before%20a%20change%20is%20saved)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. No frame exists. The nearest screens are the two-step sign-in windows in Account Settings, Security. The product owner has not confirmed these steps yet.

## Screens and states to draw

- Window "Confirm it is you": "Enter your password and the code from your authenticator app.", fields "Password" and "Code", buttons "Cancel" and "Confirm"
- The same window, wrong entry: "The password or code is not right"
- The same window, too many tries: "Too many tries. Try again in [minutes] minutes"
- Field "Ticket reference", hint "The support request or ticket this belongs to, for example SUP-1024"
- Ticket reference, empty: "Enter a ticket reference"
- Ticket reference, wrong form: "Use letters, a dash and numbers, like SUP-1024"
- Field "Reason" with a counter to 500
- Line under both fields: "Do not write names or private details here."
- Type to confirm: "To go on, type the organisation's id: [id]", with the button off until it matches
- Type to confirm, wrong text: "This does not match"

## Rules the design must follow

- Every staff change is recorded.
- Planned: a ticket reference is a must for every change.
- Planned: one confirmation is good for 5 minutes. Within that time the window does not come back.
- Planned: the window opens over the form, and the form keeps what was typed. It also comes back when the 5 minutes end while a form is open.
- Planned: typing the id is asked only for suspend, reinstate and delete. Pasting is allowed.
- Planned: the organisation's name and status show above the field, so staff can check it is the right one.

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.106</sub>
