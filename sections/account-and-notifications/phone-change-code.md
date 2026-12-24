# Change your phone number: the code window

[All sections](../../README.md) › [Account settings, bell and mini sidebar](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

When a person changes their phone number and saves, this window asks for a 6-digit code before the new number counts. The same window opens in the drawer where an Admin Controller (the person who runs an organisation) edits their own details.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Change%20your%20phone%20number%3A%20the%20code%20window&part=ICE-01.18.03%20Change%20your%20phone%20number%3A%20the%20code%20window)

> The hand-kept list has one line for both phone windows; the window that removes a number is its own part here. The product owner chose this on purpose: the code comes by email until text messages work. This window is ours; Figma has none.

## Screens and states to draw

- Enter the code: "Confirm your new number", "We emailed a 6-digit code to [email]. Enter it to save [number] as your phone number. Until then your old number stays.", field "Code", buttons "Confirm" and "Send a new code"
- The same window for a text message, for later: "We sent a 6-digit code by text message to [number]. Enter it to save the number. Until then your old number stays."
- Wrong code: "This code is wrong. Check it and try again."
- Code expired: "This code has expired or was already used. Send a new code."
- Number in use: "This mobile number is already used by another account"
- Not possible now: "Phone numbers can't be changed right now. Try again later."
- Too many tries: "Too many attempts. Try again later."
- Waiting before a new code can be sent
- Toast: "New code sent"
- The same window over the edit drawer
- Too many tries, with the time, under the code: "Too many attempts. Try again in [time]."

## Rules the design must follow

- The code goes to the person's own email address for now; text messages come later.
- The email address is shown partly hidden.
- The old number stays until the new one is confirmed.
- The code works for a short time and for a limited number of tries.
- Resend has a waiting time.
- Uses the shared look of the section Shared pieces.

## Nearest frames in Figma (not this part itself)

- [Nearest frame only: Account Settings](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=6030-211369)
- [Nearest frame only: delete account window, for the window style](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=39557-458036)
- [The look of a toast (other words)](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=34990-444010)

## What it looks like today

**Code window over the edit drawer** (computer)

<img src="../../pictures/account-and-notifications/phone-change-code-01-computer.png" alt="Code window over the edit drawer">

**Code window in Arabic, mirrored** (computer)

<img src="../../pictures/account-and-notifications/phone-change-code-02-computer.png" alt="Code window in Arabic, mirrored">

**Phone field with a number in the wrong form** (computer)

<img src="../../pictures/account-and-notifications/phone-change-code-03-computer.png" alt="Phone field with a number in the wrong form">

---
<sub>Our list number: ICE-01.18.03, ICE-01.07.16, ICE-01.61.08.03</sub>
