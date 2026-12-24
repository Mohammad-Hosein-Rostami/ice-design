# Security alert emails

[All sections](../../README.md) › [Emails and notifications](README.md)

**🟠 Not from Figma: planned by us**

**Please draw** · Not built yet · Needed for launch

Three emails that warn a person about their own account: two-step sign-in was turned off, a backup code was used, and someone signed in from a new device.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Security%20alert%20emails&part=ICE-01.07.48%20Security%20alert%20emails)

> They first go out as plain text; the designed look comes later.

Small: short messages and texts. It is also on the [quick check page](../../quick-check/emails-and-notifications.md) of this section.

## Texts and states to check

- Email: two-step sign-in was turned off
- Email: a backup code was used
- Email: new sign-in
- Each on a phone
- Email: new sign-in, when ICE cannot tell what device it was: "unknown device" in place of the device

## Rules the design must follow

- The text for turned off: "Two-step sign-in was turned off. The authenticator app on your ICE account was turned off on [date]. If this was not you, reset your password now and contact ICE support."
- The text for a new device: "New sign-in to your ICE account. Your ICE account was signed in to on [date] from a device we have not seen before ([device]). If this was not you, reset your password now and contact ICE support."
- The text for a backup code: "A backup code was used. A backup code was used to sign in to your ICE account on [date]. [number] backup codes are left. If this was not you, reset your password now and contact ICE support."
- Each email says what to do if it was not the person.
- They use the shared email card, the first part of this section.
- The device is shown as browser and system, for example "Chrome, macOS".
- The very first sign-in of an account sends no email.
- A browser update or a new place alone sends no email.
- A backup code used on a new device sends both emails: the one about the code and the one about the new sign-in.
- Turning two-step sign-in off with a backup code sends only the "turned off" email.

## Nearest frames in Figma (not this part itself)

- [Email template that ICE's designed emails share](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=4803-192682)

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.07.48, ICE-01.07.48.01, ICE-01.07.48.02, ICE-01.07.48.03</sub>
