# Two-step sign-in: set up and turn off

[All sections](../../README.md) › [Account settings, bell and mini sidebar](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**💬 Answered** · Built with our own simple design · After launch

A person adds an authenticator app (an app on their phone that makes sign-in codes), saves backup codes, and can turn it off again.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Two-step%20sign-in%3A%20set%20up%20and%20turn%20off&part=ICE-01.18.18%20Two-step%20sign-in%3A%20set%20up%20and%20turn%20off)

## What was decided

Decided on 2026-12-25: the authenticator app is switched off and hidden for now. People get their sign-in code by email. Please do not draw this. What we built is kept, and this part stays here as the record.

> Pictures of the QR code and backup codes exist but are left out because they show codes. The two alert emails are planned. The product owner chose this on purpose: it is optional for each person, has our own windows and starts with the current password. Figma draws only the card. For the copy message we use Figma's words.

## Screens and states to draw

- Card, off: "Two-Step Verification", "Two-factor authentication is not enabled yet", "Two-factor authentication adds an additional layer of security to your account by requiring more than just a password to log in", button "Enable Two-Factor Authentication"
- Asks for the password: "Set up your authenticator app", "Enter your current password to set up an authenticator app."
- Set up: "Scan the QR code with your authenticator app, or type the setup key into it. Then enter the 6-digit code the app shows.", "Setup key", button "Turn On"
- Wrong code: "This code is wrong or expired. Enter the current code from your authenticator app."
- Backup codes to save: "Save your backup codes", "Each code signs you in once if you lose your phone. Store them somewhere safe: they are shown only now."
- Toast after Copy: "Text Copied to your clipboard"
- Copy did not work: "Could not copy. Select the text and copy it yourself"
- Card, on: "Two-factor authentication is on since [date]. Backup codes left: [n].", button "Disable Two-Factor Authentication"
- Turn off with the app: "Turn off two-factor authentication?", "Enter the 6-digit code your authenticator app shows now. Signing in will then need only your password and a sign-in code.", link "Use a backup code instead", button "Turn Off"
- Turn off with a backup code: "Enter one of your backup codes. It can't be used again. Signing in will then need only your password and a sign-in code.", field "Backup code", link "Use a code from the app instead"
- Turn off: code not accepted
- Toast: "Two-factor authentication turned on"
- Toast: "Two-factor authentication turned off"
- Changed in another window: "Two-factor authentication is already on. Refresh the page."
- Account without a password of its own: "Two-factor authentication is available only for accounts that sign in with an ICE password"

## Rules the design must follow

- Setting it up starts with the current password.
- Only an authenticator app is offered.
- Turning it off needs a code from the app or a backup code.
- Each backup code works once.
- The person gets 10 backup codes, shown once, to save.
- ICE sends an email when it is turned off or a backup code is used.
- Uses the shared look of the section Shared pieces.

## Questions for you

- The card is named "Two-Step Verification" and its texts say "two-factor authentication". Which one name should we use everywhere?

## In Figma

- [Nearest frame only: two-step card on Security](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=47922-526365)
- [Nearest frame only: Security page](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=47922-526339)
- [Nearest frame only: code window](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=15192-522338)
- [The copy message, short notices of the phone app](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=39250-447319)

## What it looks like

**Two-step sign-in is off** (computer)

<img src="../../pictures/account-and-notifications/two-step-sign-in-01-computer.png" alt="Two-step sign-in is off">

**Two-step sign-in is on** (computer)

<img src="../../pictures/account-and-notifications/two-step-sign-in-02-computer.png" alt="Two-step sign-in is on">

**Turn it off** (computer)

<img src="../../pictures/account-and-notifications/two-step-sign-in-03-computer.png" alt="Turn it off">

**Turn it off: the code was not accepted** (computer)

<img src="../../pictures/account-and-notifications/two-step-sign-in-04-computer.png" alt="Turn it off: the code was not accepted">

**Setting it up starts with the current password.** (computer)

<img src="../../pictures/account-and-notifications/two-step-sign-in-05-computer.png" alt="Setting it up starts with the current password.">

**The code to scan, the setup key (made up) and the six digits.** (computer)

<img src="../../pictures/account-and-notifications/two-step-sign-in-06-computer.png" alt="The code to scan, the setup key (made up) and the six digits.">

**The ten backup codes to save (made up).** (computer)

<img src="../../pictures/account-and-notifications/two-step-sign-in-07-computer.png" alt="The ten backup codes to save (made up).">

**Turning it off with a backup code.** (computer)

<img src="../../pictures/account-and-notifications/two-step-sign-in-08-computer.png" alt="Turning it off with a backup code.">

---
<sub>Our list number: ICE-01.18.18, ICE-01.20.01</sub>
