# Question window: confirm or cancel

[All sections](../../README.md) › [Shared pieces: one look for every small thing](README.md)

**Please redesign** · Built with our own simple design · Needed for launch

A small window that asks "are you sure?" before something important happens. It has a round icon, a question, sometimes one more line, and two buttons. One approved look here covers every screen named below. A text in [square brackets] changes, for example [name].

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Question%20window%3A%20confirm%20or%20cancel&part=Question%20window%3A%20confirm%20or%20cancel)

> Figma draws this window for some questions. The other questions use the same look with our own words.

## Screens and states to draw

- Red: something is deleted or cannot be undone
- Orange: a warning, and the person may go on
- Green and blue: the same window with a tick, or with a notice
- With one more line under the question
- With a field inside, for example a password or a reason
- With the close cross, and without it
- The button works on it: a loader in the button, the other button off
- It failed: the window stays open with a red box inside, "Action failed. Please try again."
- One button only: "Close"
- The window on a phone, also with long button texts
- Texts, Quick Links: "Are you sure you want to Delete '[page]' from your Quick Links?" with "Cancel" and "Delete"
- Texts, Account: "Any changes you make here will affect your Primary Card" with "Cancel" and "Continue"; "Remove your phone number?"; "Are You Sure You Want to Delete Your ICE Account?"; "Sign out this device?"; "Sign out all other devices? You stay signed in here."; "Turn off two-factor authentication?"; "Revoke this API key?"; "Remove access for [app]? It loses access within 10 minutes."; "Remove [email]?"; "Unlink your [network] account?"
- Texts, Billing and Support: "Delete this payment method?"; "Cancel the subscription?" with "Keep plan"; "Close this request? You can't reply to it afterwards."
- Texts, Contacts: "Are you sure you want to Delete this Card?"; "Remove these shared cards from the recipient's holder?"; "Are you sure you want to Delete '[name]' Contact Card from your Contact Card Holder?"; "Are you sure you want to delete this contact?"; "Are you sure you want to Delete this Data Contact?"; "Do you want to Retain this Data Contact?"
- Texts, Messages and Email: "Are you sure you want to Delete this [file]?"; "Delete topic '[name]'?"; "Move the selected conversations to trash?" with "Move to Trash"; "Permanently delete these conversations from your mailbox? This cannot be undone." with "Delete Permanently"
- Texts, Groups: "Are You Sure You Want to Leave Group?"; "Are you sure you want to Delete this Group?"; "Are you sure you want to delete the Announcement?"; "Are you sure you want to delete the File?"; "How would you like to Edit the Image?" with "Remove Image" and "Upload New Image"
- Texts, Calls and Calendar: "Are you sure you want to decline the call?"; "Delete Recording?" with "The recording is removed for everyone who attended. This cannot be undone."; "Are you sure you want to Delete this [event]?"; "This time overlaps with an existing event. Do you still want to schedule it?" with "Cancel" and "Schedule anyway"
- Texts, Setup and admin pages: "Are you sure you want to Delete this Role?" with the field "Move Members to"; "Remove the logo?" with "Keep Logo" and "Remove Logo"; "Suspend [name]?"; "Reinstate [name]?"; "Remove [name]?" with "Reason (optional)"; "Cancel the invitation to [email]?"; "Are you sure you want to Resend Email to 2nd Admin Controller?"
- Texts, ICE Cloud: "Delete permanently?" with "This item and everything in it will be deleted. You can't undo this."; "Delete [number] items permanently?"

## Rules the design must follow

- The safe button ("Cancel") is on the left with an outline. The button that acts is on the right and filled.
- The button names the action, for example "Delete". Only a few old questions still say "Yes" and "No".
- A delete button is red.
- Our choice so far: when the action fails, the same window stays open and shows the error inside.
- Bigger windows with a form of their own (codes, passwords, payment) are in their own sections. They use the same frame and buttons.
- It must work in a phone browser down to 360 px wide.

## Questions for you

- Which style of capitals should every question use: "Are you sure you want to delete this contact?" or "Are You Sure You Want to Delete This Contact?" Today both exist. The first is easier to read.
- Should Delete always be red, also when the thing can be brought back, for example "Move to Trash"? Today that button is blue.

## In Figma

- [A drawn question window](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=39557-458036)
- [The drawn warning about the Primary Card](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=16432-384131)
- [Button rules](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=35639-466657)

## What it looks like today

**Quick Links: delete question** (computer)

<img src="../../pictures/shared-pieces/question-window-01-computer.png" alt="Quick Links: delete question">

**The same window after the delete failed** (computer)

<img src="../../pictures/shared-pieces/question-window-02-computer.png" alt="The same window after the delete failed">

**Email: move to trash, no close cross and a blue button** (computer)

<img src="../../pictures/shared-pieces/question-window-03-computer.png" alt="Email: move to trash, no close cross and a blue button">

**With a password field and an error, no icon** (computer)

<img src="../../pictures/shared-pieces/question-window-04-computer.png" alt="With a password field and an error, no icon">

**Red icon, a red box and a password field** (computer)

<img src="../../pictures/shared-pieces/question-window-05-computer.png" alt="Red icon, a red box and a password field">

**The same on a phone: the button text is cut** (phone)

<img src="../../pictures/shared-pieces/question-window-06-phone.png" alt="The same on a phone: the button text is cut" width="300">

