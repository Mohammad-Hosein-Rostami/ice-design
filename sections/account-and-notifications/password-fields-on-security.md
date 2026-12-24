# Security: password fields and their messages

[All sections](../../README.md) › [Account settings, bell and mini sidebar](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

A person changes their password on the Security page. The rules tick while they type, and a line says what is wrong.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Security%3A%20password%20fields%20and%20their%20messages&part=ICE-01.99.23%20Security%3A%20password%20fields%20and%20their%20messages)

> The product owner chose this on purpose: we keep our rules and take only Figma's look. Figma says at least 8 characters and asks for a small letter. There is no picture of the Caps Lock line.

## Screens and states to draw

- Before typing: "Current password", "New password", "Confirm new password", and the list "Password Requirements:"
- The rules: "12 to 128 characters", "One upper-case letter (A-Z)", "One number (0-9)", "One symbol (! @ # $ ...)", "Both new passwords match"
- A rule met, a rule not met, and a rule not checked yet
- The eye button: "Show password" and "Hide password"
- Caps Lock: "Caps Lock is on"
- Error: "The passwords do not match"
- Error: "The current password is wrong. Check it and try again."
- Error: "This password appeared in a data leak. Choose a different one."
- Error: "Your new password must be different from your current password"
- Error: "Your password was just changed elsewhere. Reload and try again."
- Toast: "Password changed and other devices signed out"
- The fields on a phone

## Rules the design must follow

- A password has 12 to 128 characters, one capital letter, one number and one symbol.
- There is no rule about small letters.
- The Caps Lock line shows on every password field.
- Saving signs out all other devices.
- Uses the shared look of the section Shared pieces.

## Nearest frames in Figma (not this part itself)

- [Security page with the list of rules](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=47922-526339)
- [The look of a toast (other words)](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=34990-444010)

## What it looks like today

**Before typing** (computer)

<img src="../../pictures/account-and-notifications/password-fields-on-security-01-computer.png" alt="Before typing">

**The new password typed** (computer)

<img src="../../pictures/account-and-notifications/password-fields-on-security-02-computer.png" alt="The new password typed">

**The second field half typed** (computer)

<img src="../../pictures/account-and-notifications/password-fields-on-security-03-computer.png" alt="The second field half typed">

**All rules met** (computer)

<img src="../../pictures/account-and-notifications/password-fields-on-security-04-computer.png" alt="All rules met">

**On a narrow phone** (phone)

<img src="../../pictures/account-and-notifications/password-fields-on-security-05-phone.png" alt="On a narrow phone" width="300">

---
<sub>Our list number: ICE-01.99.23</sub>
