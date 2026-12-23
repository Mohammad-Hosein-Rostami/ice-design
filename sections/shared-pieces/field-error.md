# Error under a field

[All sections](../../README.md) › [Shared pieces: one look for every small thing](README.md)

**Please check and approve** · Built with our own simple design · Needed for launch

A red line under a field that is empty or wrong. The field gets a red outline and its name turns red. One approved look here covers every screen named below. A text in [square brackets] changes, for example [name].

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Error%20under%20a%20field&part=Error%20under%20a%20field)

## Screens and states to draw

- A normal field, a drop-down, a phone number, a password and a large text box, each with an error
- A long error on two lines, on a phone
- A hint under the field that changes into the error
- A red box above a form when the whole form is refused
- A tick box that must be ticked
- A list of rules with ticks and crosses, for a new password
- Texts, every form, corrected: "This field is required"; "Enter at least [number] characters"; "Enter no more than [number] characters"; "Select at least [number]"; "Select no more than [number]"; "Minimum [number]"; "Maximum [number]"; "Enter numbers only"; "Enter letters only"; "This is not in the right form"; "This date is not valid"; "This email is not valid"; "This web address is not valid"; "The passwords do not match"
- Texts, from the server, everywhere: "This value is already in use"; "This value is not allowed here"; "Choose an option from the list"; "This person cannot be chosen here"; "Use [number] characters or fewer"; "Enter a valid email address"; "Enter a valid mobile number"; "Check this value"; "Check the highlighted fields and try again"
- Texts, Account: "Not saved: select Save Changes to try again"; "Choose a country to save the city"; "Enter the number in international format, for example +44 7700 900123"; "This code is wrong. Check it and try again."; "This code has expired or was already used. Send a new code."; "This password is wrong, so your number was not removed. Check it and try again."
- Texts, Billing: "Enter a valid card number"; "Enter a date as MM/YY that has not passed"; "Enter the 3 or 4 digit code"
- Texts, password: "12 to 128 characters"; "One upper-case letter (A-Z)"; "One number (0-9)"; "One symbol"; "Both new passwords match"; "This password appeared in a data leak. Choose a different one."; "Caps Lock is on"
- Texts, Calendar: "Conflict with an existing event!"; "Cannot schedule meetings in the past"
- Texts, Setup: "This Role is already in the List"; "Choose a date and time that have not passed"; "No other Role is left for their Members to move to. Keep at least one Role."; "[number] / [number] characters"
- Texts, ICE Cloud: "Enter a name"; "The name is too long: use a shorter one"; "A name cannot be . or .., or contain / or \ or control characters"

## Rules the design must follow

- The error goes away as soon as the field is right.
- The first wrong field comes into view.
- Colour is not the only sign: there is always a text.
- The words say how to fix it.
- Sign-in and sign-up have their own error part, with the same look.
- It must work in a phone browser down to 360 px wide.

## Questions for you

- Is there a drawn red field in your component library? We did not find one to link.

## In Figma

- [Nearest frame: fields of the sign-in page](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8169-218982)
- [Written list of sign-in messages](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8755-256603)

## What it looks like today

**Wrong phone number** (computer)

<img src="../../pictures/shared-pieces/field-error-01-computer.png" alt="Wrong phone number">

**A drop-down with an error** (computer)

<img src="../../pictures/shared-pieces/field-error-02-computer.png" alt="A drop-down with an error">

**A field that was not saved, on a phone** (phone)

<img src="../../pictures/shared-pieces/field-error-03-phone.png" alt="A field that was not saved, on a phone" width="300">

**Rules of a new password with ticks and crosses** (computer)

<img src="../../pictures/shared-pieces/field-error-04-computer.png" alt="Rules of a new password with ticks and crosses">

**A red box above a form** (computer)

<img src="../../pictures/sign-in-and-sign-up/error-messages-01-computer.png" alt="A red box above a form">

