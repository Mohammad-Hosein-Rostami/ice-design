# Delete your account: the password field

[All sections](../../README.md) › [Account settings, bell and mini sidebar](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

The last window before an account is closed now also asks for the current password. Figma draws this window without it.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Delete%20your%20account%3A%20the%20password%20field&part=ICE-01.18.07%20Delete%20your%20account%3A%20the%20password%20field)

> The erase date is decided, but it may not show on the screen yet; the pictures are from before that decision. The product owner chose this on purpose: closing asks for the password first, and the account is erased after 30 days. The words with the exact date are not written yet. Today the refusal shows twice, in the window and as a toast; once is enough.

Small: small windows that ask something. It is also on the [quick check page](../../quick-check/account-and-notifications.md) of this section.

## Texts and states to check

- Window with the password field: "Are You Sure You Want to Delete Your ICE Account?", "Your account closes at once. ICE support can restore it within 30 days; after that, all your data is permanently removed.", field "Password", buttons "Cancel" and "Delete Account"
- Wrong password: "This password is wrong, so your account was not deleted. Check it and try again."
- Too many tries: "Too many attempts. Try again later."
- Refused, above the password field: "Your account can't be deleted yet", "You are the last Admin Controller or Authorised Person of an organisation. Give this role to someone else first, then delete your account."
- Goodbye page: "We're sad to see you are leaving ICE 💔", "ICE support can restore your account within 30 days; after that, all your data is permanently removed. If you ever want to return, we'd love to have you back!"
- Goodbye page with the exact date the account will be erased, in place of "30 days"
- The window on a phone, with the full button text
- Too many tries, with the time, under the password: "Too many attempts. Try again in [time]."

## Rules the design must follow

- Closing an account always needs the current password.
- A wrong password is shown in the window, which stays open.
- The account is erased 30 days after closing, and the screen says that date.
- Within the 30 days only ICE can bring the account back, when the person asks for it.
- The last Admin Controller (the person who runs an organisation) or the last Authorised Person (who is legally responsible for it) must hand the role over first.
- When it is refused, the window stays open.
- Uses the shared look of the section Shared pieces.

## In Figma

- [Delete account window, no password field](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=39557-458036)
- [The reason step](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=26590-433292)
- [The goodbye page](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=39649-459183)

## What it looks like today

**Wrong password in the delete window** (computer)

<img src="../../pictures/account-and-notifications/delete-account-password-01-computer.png" alt="Wrong password in the delete window">

**Too many tries** (computer)

<img src="../../pictures/account-and-notifications/delete-account-password-02-computer.png" alt="Too many tries">

**The window on a phone; the button text is cut** (phone)

<img src="../../pictures/account-and-notifications/delete-account-password-03-phone.png" alt="The window on a phone; the button text is cut" width="300">

**Refused: the last person with this role** (computer)

<img src="../../pictures/account-and-notifications/delete-account-password-04-computer.png" alt="Refused: the last person with this role">

**Refused, on a phone; the button text is cut** (phone)

<img src="../../pictures/account-and-notifications/delete-account-password-05-phone.png" alt="Refused, on a phone; the button text is cut" width="300">

---
<sub>Our list number: ICE-01.18.07, ICE-01.07.15, ICE-01.07.58, ICE-01.07.58.02, ICE-01.99.10, ICE-01.61.08.03</sub>
