# Recent Devices: sign out

[All sections](../../README.md) › [Account settings, bell and mini sidebar](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

The Recent Devices table has a new last column where a person signs out one device. One button signs out all the others.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Recent%20Devices%3A%20sign%20out&part=ICE-01.18.19%20Recent%20Devices%3A%20sign%20out)

> The heading on our page is "Where you are signed in".

## Screens and states to draw

- Table with the sign-out column: "This device" on the device in use, "Sign out" on the others, and the button "Sign out all other devices"
- Confirm: "Sign out this device?"
- Confirm: "Sign out all other devices? You stay signed in here."
- Toast: "Device signed out"
- Toast: "Other sign-ins ended: [n]"
- Error: "This is the device you are using now. To sign out here, use Logout in your profile menu."
- Error: "This sign-in was not found. Refresh the list."
- A device we do not know: "Unknown device"
- Table on a phone

## Rules the design must follow

- The device in use has a "This device" label and has no sign-out in the table.
- Signing out all other devices asks first.
- Signing out one device asks first too.
- Uses the shared look of the section Shared pieces.

## Questions for you

- How should the table look on a phone? Today it scrolls sideways.

## Nearest frames in Figma (not this part itself)

- [Recent Devices, without this column](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=47922-526414)
- [The look of a toast (other words)](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=34990-444010)

## What it looks like today

**Security page with Recent Devices** (computer)

<img src="../../pictures/account-and-notifications/recent-devices-actions-01-computer.png" alt="Security page with Recent Devices">

**On a phone the table scrolls sideways** (phone)

<img src="../../pictures/account-and-notifications/recent-devices-actions-02-phone.png" alt="On a phone the table scrolls sideways" width="300">

**The question before one device is signed out.** (computer)

<img src="../../pictures/account-and-notifications/recent-devices-actions-03-computer.png" alt="The question before one device is signed out.">

**The message after a device was signed out.** (computer)

<img src="../../pictures/account-and-notifications/recent-devices-actions-04-computer.png" alt="The message after a device was signed out.">

**The question before all other devices are signed out.** (computer)

<img src="../../pictures/account-and-notifications/recent-devices-actions-05-computer.png" alt="The question before all other devices are signed out.">

**Three devices: this one, another one, and one ICE does not know.** (computer)

<img src="../../pictures/account-and-notifications/recent-devices-actions-06-computer.png" alt="Three devices: this one, another one, and one ICE does not know.">

---
<sub>Our list number: ICE-01.18.19</sub>
