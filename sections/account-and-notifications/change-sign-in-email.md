# Change the email you sign in with

[All sections](../../README.md) › [Account settings, bell and mini sidebar](README.md)

**🟠 Not from Figma: planned by us**

**Please draw** · Not built yet · Needed for launch

A person changes the email address they sign in with. They ask in Account Settings, then confirm from an email sent to the new address.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Change%20the%20email%20you%20sign%20in%20with&part=ICE-01.07.06%20Change%20the%20email%20you%20sign%20in%20with)

> The words are not written yet; the lines above are our suggestion.

## Screens and states to draw

- Account Settings: email field with Change
- Window: new address and current password
- Window: wrong password
- Window: not a valid address, or the same address
- Window: too many tries, with the time to wait
- Page from the email: "Change your sign-in email to ...?" with one button
- Page: done, sign in again
- Page: link already used or ended
- Email to the new address
- All of these on a phone
- Message after sending: open the link we sent to [new address]; the old address keeps working until then; afterwards you sign in again
- Page from the email: the address was taken by somebody else in the meantime, so nothing was changed
- Email to the old address, after the change: "Your sign-in email was changed", with what to do if it was not you

## Rules the design must follow

- The old address keeps working, and stays on the screen, until the new one is confirmed.
- Opening the link changes nothing; only the button does.
- After the change the person is signed out everywhere and signs in with the new address.
- The person always gets the same "check your new address" message.
- The email to one address never shows the other address in full.
- Other changes on Account Settings that are not saved yet stay as they are while this window is used.
- Closing the window empties the password field.
- The wrong password message stands under the password field; a bad address or the same address stands under the address field.
- The page from the email also works when the person is signed out, or signed in as somebody else.

## Nearest frames in Figma (not this part itself)

- [Account Settings, where the email field can be edited](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=6030-211369)
- [Phone app: Account Settings](https://www.figma.com/design/RfUt2E2bkp0b6T3lcjQcrd/?node-id=21148-104812)
- [Nearest frame only: a sign-in window](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8169-232559)

## What it looks like today

**Today the email field cannot be changed** (computer)

<img src="../../pictures/account-and-notifications/change-sign-in-email-01-computer.png" alt="Today the email field cannot be changed">

---
<sub>Our list number: ICE-01.07.06, ICE-01.07.06.03, ICE-01.07.06.04, ICE-01.07.06.05</sub>
