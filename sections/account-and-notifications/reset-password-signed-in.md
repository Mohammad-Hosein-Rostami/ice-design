# Reset your password while signed in

[All sections](../../README.md) › [Account settings, bell and mini sidebar](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

From the Security page a person who forgot their password can set a new one: ask for a code, type the code, choose a new password. Figma has no frame for the last step.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Reset%20your%20password%20while%20signed%20in&part=ICE-01.18.16%20Reset%20your%20password%20while%20signed%20in)

> The product owner chose this on purpose: "Can't access this email?" leads to the support page, and the text-message way stays hidden until text messages work.

## Screens and states to draw

- Ask for the code: "Forgot Password", "We'll send a 6-digit code to the email address associated with your account, so you can reset your password"
- Enter the code: "Enter the 6-digit code", "Check [email] for a verification code"
- Help lines under the code: "Didn't get the email?", "If you don't see the email in your inbox, check your spam folder", "Can't access this email?", "Don't have access to any of these?"
- The same by text message, for later: "Reset your password", "Didn't get the text?"
- Wrong code: "This code is wrong or expired. Check it or send a new code."
- Too late: "This reset is no longer valid. Start again to get a new code."
- Choose a new password: "Set a new password", with the rule rows
- Toast: "Password reset and other devices signed out"
- The rule rows: not met, met
- The windows on a phone

## Rules the design must follow

- The code goes by email and has 6 digits.
- Resend works again after 60 seconds.
- The number of tries is limited.
- A password has 12 to 128 characters, one capital letter, one number and one symbol; there is no rule about small letters.
- Saving signs out all other devices.
- "Can't access this email?" opens the page Support requests.
- Uses the shared look of the section Shared pieces.

## In Figma

- [Reset password, code window](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=15192-522338)
- [Reset password, next step](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=15216-524231)
- [Security page: its password rules are out of date](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=47922-526339)

## What it looks like today

**Enter the code** (computer)

<img src="../../pictures/account-and-notifications/reset-password-signed-in-01-computer.png" alt="Enter the code">

**Wrong code** (computer)

<img src="../../pictures/account-and-notifications/reset-password-signed-in-02-computer.png" alt="Wrong code">

**Choose a new password (caught while opening, so slightly see-through)** (computer)

<img src="../../pictures/account-and-notifications/reset-password-signed-in-03-computer.png" alt="Choose a new password (caught while opening, so slightly see-through)">

**After saving** (computer)

<img src="../../pictures/account-and-notifications/reset-password-signed-in-04-computer.png" alt="After saving">

**The password rules on the Security page** (computer)

<img src="../../pictures/account-and-notifications/reset-password-signed-in-05-computer.png" alt="The password rules on the Security page">

---
<sub>Our list number: ICE-01.18.16, ICE-01.07.59</sub>
