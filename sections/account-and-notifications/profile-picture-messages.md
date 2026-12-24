# Profile picture: warning, done and refused file

[All sections](../../README.md) › [Account settings, bell and mini sidebar](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

Changing or removing the profile picture first shows a warning, because the picture on the person's Primary Card (their main contact card) changes too. A file that does not fit is refused.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Profile%20picture%3A%20warning%2C%20done%20and%20refused%20file&part=ICE-01.61.10%20Profile%20picture%3A%20warning%2C%20done%20and%20refused%20file)

> The product owner chose this on purpose: picture and Primary Cards follow each other, also when the picture is removed, and a confirm window comes first. Figma draws this window only for Save Changes. Making big pictures smaller by itself is planned. Today a refused file often shows only the general error, which does not say why.

Small: short messages and texts. It is also on the [quick check page](../../quick-check/account-and-notifications.md) of this section.

## Texts and states to check

- Menu: "Change Image", with "Upload New Photo" and "Remove Photo"
- Confirm: "Any changes you make here will affect your Primary Card", buttons "Cancel" and "Continue"
- Toast: "Profile Picture Updated"
- Toast: "Profile Picture Removed"
- Error, wrong kind of file: "This file type is not supported. Upload a PNG or JPEG image."
- Error, too big: "This file is too large. Choose a smaller file."
- Error, no other reason known: "This value is not valid. Check it and try again."
- Error: "There is no profile picture to remove"
- The warning on a phone

## Rules the design must follow

- The warning comes before a new picture and before removing one.
- The account picture and the Primary Cards always show the same picture.
- PNG or JPEG, up to 10 MB.
- 1000 x 1000 pixels is advice, not a rule.
- There is no step to crop the picture.
- Uses the shared look of the section Shared pieces.

## In Figma

- [The warning window](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=16432-384131)
- [The picture menu](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=42531-477339)
- [The look of a toast (other words)](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=34990-444010)

## What it looks like today

**The question before the picture is changed.** (computer)

<img src="../../pictures/account-and-notifications/profile-picture-messages-confirm.png" alt="The question before the picture is changed.">

**The message after a new picture was saved.** (computer)

<img src="../../pictures/account-and-notifications/profile-picture-messages-02-computer.png" alt="The message after a new picture was saved.">

**The message when the server does not accept the picture.** (computer)

<img src="../../pictures/account-and-notifications/profile-picture-messages-03-computer.png" alt="The message when the server does not accept the picture.">

**The message after the picture was removed.** (computer)

<img src="../../pictures/account-and-notifications/profile-picture-messages-04-computer.png" alt="The message after the picture was removed.">

---
<sub>Our list number: ICE-01.61.10</sub>
