# Quick check: Organisation setup and Admin Control

[Start](../README.md) › [All quick checks](README.md)

13 small things: words, confirm windows, small states. Nothing here needs a new page design. Read, look, and tell us only what to change.

### [✅ Answer for this whole page](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Quick%20check%3A%20Organisation%20setup%20and%20Admin%20Control&part=Quick%20check%3A%20Organisation%20setup%20and%20Admin%20Control)

Choose *Approved as it is*, or write the changes in the notes with the number and name of the part, such as "3, Delete one of my cards: the button says Remove". What you do not mention counts as approved; a question stays open until you answer it.

## Small windows that ask something

A confirm window: check the question and the names of the buttons.

### 1. Staff step: delete a role that people hold

**🟠 Not from Figma: our own design**

In the Staff step an admin deletes a role that uploaded people already have. ICE first asks which role these people move to.

- Window for one role: "Are you sure you want to Delete this Role?", "Members hold this Role. Choose the Role they move to, then Delete."
- Window for several roles: "Are you sure you want to Delete these Roles?", "Members hold these Roles. Choose the Role they all move to, then Delete."
- Field "Move Members to", empty: "Select Role"; and the open list of roles
- Buttons "No" and "Delete"; "Delete" is off until a role is chosen
- Red, no role left: "No other Role is left for their Members to move to. Keep at least one Role."
- Red, changed meanwhile: "Someone was given this Role while it was being deleted, so nothing changed. Try again."
- Phone layout

**People hold this role, so ICE asks which role they move to before it is deleted.** (computer)

<img src="../pictures/organisation-and-admin/delete-role-with-members-01-computer.png" alt="People hold this role, so ICE asks which role they move to before it is deleted.">

**Two roles go at once; the open list shows the roles their people can move to.** (computer)

<img src="../pictures/organisation-and-admin/delete-role-with-members-02-computer.png" alt="Two roles go at once; the open list shows the roles their people can move to.">

**Someone got the role while it was being deleted, so nothing changed.** (computer)

<img src="../pictures/organisation-and-admin/delete-role-with-members-03-computer.png" alt="Someone got the role while it was being deleted, so nothing changed.">

<sub>[Rules and Figma links](../sections/organisation-and-admin/delete-role-with-members.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%20step%3A%20delete%20a%20role%20that%20people%20hold&part=SETUP-NEW-02%20Staff%20step%3A%20delete%20a%20role%20that%20people%20hold)</sub>

### 2. "Setup is already in progress" pop-up

**🟠 Not from Figma: planned by us**

Only one Admin Controller (a person who runs the organisation in ICE) can do the setup at a time. A second one who opens it sees this pop-up. You have drawn it; only the points below are missing.

- The pop-up over every step of the setup, not only the first
- Phone layout of the drawn pop-up
- When the first person has left: the pop-up closes by itself and the setup opens (our plan)
- Only if you want it: a second button, to look at the setup or to take it over

**We ask you:**

- The only button is "Log Out". Is that all, or may the second person also look at the setup or take it over?

*Not built yet, so there is no picture.*

<sub>[Rules and Figma links](../sections/organisation-and-admin/setup-in-progress.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=%22Setup%20is%20already%20in%20progress%22%20pop-up&part=ICE-01.22.01.03%20%22Setup%20is%20already%20in%20progress%22%20pop-up)</sub>

## Short messages and texts

Only words: a message, a line under a field, a bell row or an email. Check the wording.

### 3. Organisation setup: messages when a save fails or must wait

**🟡 Partly from Figma: the states listed here are ours**

In any setup step a person presses Save, Delete, Upload or Go Live. When it does not work, or ICE is still busy, a short message shows at the bottom.

- Red message, any step: "Action failed. Please try again."
- Orange message, Zones: "Saving your changes. Try again in a moment."
- Blue message, Invitations: "A save is still running. Try again in a moment."
- Red, Zones, not saved: "We could not save your progress. Try again."
- Red, Zones, not finished: "[zone] cannot be finished yet. Assign a controller to the zone and to every enabled module first."
- Red, Zones, a zone: "This Zone is mandatory and cannot be removed", "This Zone is not available for your organisation", "This Zone is not active yet"
- Red, Zones, a person: "This person is already a controller of this Zone", "This person cannot be a controller of this Zone"
- Red, Zones, a module: "This Module is not switched on. Turn it on in Features first."
- Red, Zones, many problems: "There are more problems than we can list. Fix the ones shown and save again."
- Red, Invitations: "This person is already in another group", "Choose a date and time that have not passed", "This group is already sending, so it can no longer be changed"
- Red, naming the first Admin Controller: "The Admin Controller appointment for this organisation is already done", "Appoint an Admin Controller for this organisation before you continue"
- Red, naming an Admin Controller: "This email already has an ICE account, so it can't be nominated as an Admin Controller", "We couldn't check your session. Please try again."
- A long message on a phone

**Orange: the person pressed again while ICE was still saving.** (computer)

<img src="../pictures/organisation-and-admin/setup-save-messages-01-computer.png" alt="Orange: the person pressed again while ICE was still saving.">

**Blue: a save of the invitations is still running.** (computer)

<img src="../pictures/organisation-and-admin/setup-save-messages-02-computer.png" alt="Blue: a save of the invitations is still running.">

<sub>[Rules and Figma links](../sections/organisation-and-admin/setup-save-messages.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Organisation%20setup%3A%20messages%20when%20a%20save%20fails%20or%20must%20wait&part=SETUP-NEW-01%20Organisation%20setup%3A%20messages%20when%20a%20save%20fails%20or%20must%20wait)</sub>

### 4. Staff step: when a role cannot be added, changed or removed

**🟠 Not from Figma: our own design**

Small messages and notes while an admin chooses, adds, renames or deletes roles in the Staff and Sponsored Members steps.

- Under the field: "This Role is already in the List"
- Under the field: "A Role with this name already exists in the other Members list. Choose a different name."
- Edit panel with nothing to edit: "The default Roles cannot be changed. Only Roles you add can be edited."
- Message, role in use: "[role] is still used by uploaded Members or files. Delete or change those rows first, then remove the Role from your selection."
- Message, role held by people: "This Role is assigned to Members. Remove it from them first."
- Message, role is gone: "One of the selected Roles no longer exists. Refresh the page and select again.", "This Role no longer exists. Refresh and try again."
- Message, not added: "Role could not be Added. Try again."
- Message, fixed role: "This Role cannot be changed or deleted"
- The window and the edit panel on a phone

**The new role has a name that is already in the list; the message shows as a red toast.** (computer)

<img src="../pictures/organisation-and-admin/role-messages-01-computer.png" alt="The new role has a name that is already in the list; the message shows as a red toast.">

**The Edit Role panel when there are only default roles.** (computer)

<img src="../pictures/organisation-and-admin/role-messages-02-computer.png" alt="The Edit Role panel when there are only default roles.">

**The person took a role out of the selection, but uploaded people still use it.** (computer)

<img src="../pictures/organisation-and-admin/role-messages-03-computer.png" alt="The person took a role out of the selection, but uploaded people still use it.">

<sub>[Rules and Figma links](../sections/organisation-and-admin/role-messages.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%20step%3A%20when%20a%20role%20cannot%20be%20added%2C%20changed%20or%20removed&part=SETUP-NEW-03%20Staff%20step%3A%20when%20a%20role%20cannot%20be%20added%2C%20changed%20or%20removed)</sub>

### 5. Uploading people: the file is not right

**🟠 Not from Figma: our own design**

An admin uploads a list of people as a CSV file (a simple table file). When ICE cannot use the file, it says why and what to do.

- Wrong kind of file: "Choose a .csv file", "This is not a CSV file. Export your sheet as CSV and try again"
- Empty: "This file is empty. Choose a CSV with Members in it", "This file has a header but no Members. Add rows and upload it again"
- Letters cannot be read: "This file is not UTF-8. Save it as CSV UTF-8 and upload it again"
- Too big: "This file is too large. The limit is [size]", "This file has too many rows. The limit is [number] rows per file"
- Too many files: "You can upload up to [number] files. Remove one and try again"
- A column: "Unknown column "[column]". Use only the columns of the CSV Template", "Column "[column]" is missing. Add it to the first row", "Column "[column]" appears more than once. Keep one"
- A row: "Row [number] could not be read. Check its quotes and columns", "Row [number] has a cell longer than [number] characters"
- Roles in a row: "Row [number] lists more than [number] Roles in one cell", "Row [number] has a Role name longer than [number] characters", "Row [number] has a Role name with characters that are not allowed"
- Too many roles: "This file would add more than [number] different Roles. Reduce the number of Role names (see row [number])"
- A role that does not fit: "Row [number] names a different Role than this file is for", "Your CSV has a Role that is not in your Role List. Add the Role first, or correct the CSV."
- Not now: "This list cannot be changed right now. Refresh and try again.", "This upload no longer exists. Refresh and try again.", "Member uploads are unavailable right now. Try again later."
- The upload card with the longest message, on a computer and a phone

**We ask you:**

- Today each of these is a short message at the bottom. Should the reason stay on the upload card, so that people can read it while they correct the file?

**The chosen file is not a CSV file.** (computer)

<img src="../pictures/organisation-and-admin/csv-file-refused-01-computer.png" alt="The chosen file is not a CSV file.">

**ICE names the column that it does not know.** (computer)

<img src="../pictures/organisation-and-admin/csv-file-refused-02-computer.png" alt="ICE names the column that it does not know.">

**The longest message: the file would add too many roles.** (computer)

<img src="../pictures/organisation-and-admin/csv-file-refused-03-computer.png" alt="The longest message: the file would add too many roles.">

<sub>[Rules and Figma links](../sections/organisation-and-admin/csv-file-refused.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Uploading%20people%3A%20the%20file%20is%20not%20right&part=ICE-01.09.31%20Uploading%20people%3A%20the%20file%20is%20not%20right)</sub>

### 6. Adding people one by one, Add Roles and Review: messages

**🟠 Not from Figma: our own design**

Besides a file, an admin can type people in one by one, then give them roles and review the list. These are the messages on the way.

- Message "Staff Member Added"
- Red message: "Staff Member could not be Added. Try again."
- Message "Edit has been Saved Successfully"
- Message "Member has been Deleted Successfully"
- Add Roles and Review: a role with nobody in it, "Empty!"
- Phone layout of the form, Add Roles and Review

**On the Review page a person was deleted.** (computer)

<img src="../pictures/organisation-and-admin/add-people-one-by-one-01-computer.png" alt="On the Review page a person was deleted.">

<sub>[Rules and Figma links](../sections/organisation-and-admin/add-people-one-by-one.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Adding%20people%20one%20by%20one%2C%20Add%20Roles%20and%20Review%3A%20messages&part=ICE-01.09.22%20Adding%20people%20one%20by%20one%2C%20Add%20Roles%20and%20Review%3A%20messages)</sub>

## Loading, empty and could not load

A short text and maybe a small picture, inside a page that is already designed.

### 7. Preview CSV: empty, nothing found, and "Discard your changes?"

**🟠 Not from Figma: our own design**

In the Upload step an admin opens a window with all uploaded people and corrects cells in the table.

- Empty: "No members have been uploaded yet"
- Nothing found: "No members match your search"
- Only rows with possible errors: the red count card is pressed, read aloud as "Show only members with possible errors"
- Hint: "Click directly on any cell to edit. Press Enter to save or Escape to Cancel."
- Closing with cells not saved: "Discard your changes?", buttons "Cancel" and "Discard"
- Message "Changes Saved Successfully"
- The rows while loading
- The window on a phone

**The red card is pressed: only the rows with a possible error show.** (computer)

<img src="../pictures/organisation-and-admin/csv-preview-states-01-computer.png" alt="The red card is pressed: only the rows with a possible error show.">

**The person closes the window with a changed cell that is not saved.** (computer)

<img src="../pictures/organisation-and-admin/csv-preview-states-02-computer.png" alt="The person closes the window with a changed cell that is not saved.">

**A search in the uploaded people that finds nobody.** (computer)

<img src="../pictures/organisation-and-admin/csv-preview-states-03-computer.png" alt="A search in the uploaded people that finds nobody.">

<sub>[Rules and Figma links](../sections/organisation-and-admin/csv-preview-states.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Preview%20CSV%3A%20empty%2C%20nothing%20found%2C%20and%20%22Discard%20your%20changes%3F%22&part=SETUP-NEW-04%20Preview%20CSV%3A%20empty%2C%20nothing%20found%2C%20and%20%22Discard%20your%20changes%3F%22)</sub>

### 8. Zones step: the words on the zone cards

**🟡 Partly from Figma: the states listed here are ours**

In setup a person chooses zones, the big areas of ICE, from cards. Figma shows "Lorem Ipsum" as the text on each card. We wrote real words.

- Each card with its real text
- A card with a text of two or three lines
- The same cards on a phone

**We ask you:**

- Do these words fit on the card?

*Not built yet, so there is no picture.*

<sub>[Rules and Figma links](../sections/organisation-and-admin/zone-card-words.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Zones%20step%3A%20the%20words%20on%20the%20zone%20cards&part=ICE-01.105.58%20Zones%20step%3A%20the%20words%20on%20the%20zone%20cards)</sub>

### 9. Nomad setup: loading, failed and refused

**🟠 Not from Figma: our own design**

A Nomad (a person with no organisation) has a short setup of their own: choose zones, then go live.

- Loading: a loader, no text
- Failed: the reason and "Try again"
- Not a Nomad: "Personal setup is only for a NOMAD Membership"
- A zone is gone: "This Zone is not offered. Refresh and try again."
- A zone that must be chosen: "A Mandatory Zone cannot be set to Maybe Later", "Select the Mandatory Zones before you Go Live"
- Two choices at once: "A Zone cannot be selected and deferred at once. Refresh and try again."
- Done already: "Your NOMAD Membership is already active"
- Too early: "Finish the setup and Go Live first"
- Phone layout

**The page could not load; the person can try again.** (computer)

<img src="../pictures/organisation-and-admin/nomad-setup-states-01-computer.png" alt="The page could not load; the person can try again.">

**The person goes on without the zones that everybody needs.** (computer)

<img src="../pictures/organisation-and-admin/nomad-setup-states-02-computer.png" alt="The person goes on without the zones that everybody needs.">

**Go Live was refused because a mandatory zone is missing.** (computer)

<img src="../pictures/organisation-and-admin/nomad-setup-states-03-computer.png" alt="Go Live was refused because a mandatory zone is missing.">

**Choosing zones on a phone.** (phone)

<img src="../pictures/organisation-and-admin/nomad-setup-states-04-phone.png" alt="Choosing zones on a phone." width="300">

<sub>[Rules and Figma links](../sections/organisation-and-admin/nomad-setup-states.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Nomad%20setup%3A%20loading%2C%20failed%20and%20refused&part=ICE-01.12.09%20Nomad%20setup%3A%20loading%2C%20failed%20and%20refused)</sub>

### 10. Admin pages you drew: loading, empty, failed, saved and phone

**🟡 Partly from Figma: the states listed here are ours**

Figma draws these admin pages when all is well: Organisation, one member, edit a member. Their other moments have no frame.

- Organisation: loading, failed, saved, no second Admin Controller yet
- One member: loading, failed, no longer in the organisation, no roles yet, a suspended member
- Edit a member: wrong value under a field, saving, saved, failed, leaving without saving
- Each page for a person who may only look
- Phone layout of each page
- One member, changing which zones the person may use: a field for the reason, the same one-line field as in the suspend window. It may stay empty

**We ask you:**

- The admin file has 24 frames named "Welcome-Knektu" and 10 named "Setting Up Process". We know only their names, and we think they are old. A: old, we ignore them. B: current, we compare our admin pages with them.

*Not built yet, so there is no picture.*

<sub>[Rules and Figma links](../sections/organisation-and-admin/admin-pages-states.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Admin%20pages%20you%20drew%3A%20loading%2C%20empty%2C%20failed%2C%20saved%20and%20phone&part=ICE-01.60.03%20Admin%20pages%20you%20drew%3A%20loading%2C%20empty%2C%20failed%2C%20saved%20and%20phone)</sub>

### 11. My Hub: empty zone card, and contact card saved

**🟠 Not from Figma: our own design**

Two small moments on My Hub, the first page after sign-in: a zone card with nothing in it, and the end of the first set-up of the person's contact card.

- Zone card with nothing in it: "Empty!"
- Message "Your Contact Card Set up Successfully"
- The contact card could not be saved: a red message with the reason
- In the card window, fields that are off: "Only Admin Control can edit disabled fields"
- Phone layout

**My Hub with the window "Setting Up My Contact Card" open. Fields that are switched off say "Only Admin Control can edit disabled fields".** (computer)

<img src="../pictures/organisation-and-admin/my-hub-small-states-01-computer.png" alt="My Hub with the window 'Setting Up My Contact Card' open. Fields that are switched off say 'Only Admin Control can edit disabled fields'.">

**Some fields of the contact card can only be changed by Admin Control.** (computer)

<img src="../pictures/organisation-and-admin/my-hub-small-states-02-computer.png" alt="Some fields of the contact card can only be changed by Admin Control.">

**The contact card was saved.** (computer)

<img src="../pictures/organisation-and-admin/my-hub-small-states-03-computer.png" alt="The contact card was saved.">

**The contact card window on a phone.** (phone)

<img src="../pictures/organisation-and-admin/my-hub-small-states-04-phone.png" alt="The contact card window on a phone." width="300">

<sub>[Rules and Figma links](../sections/organisation-and-admin/my-hub-small-states.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=My%20Hub%3A%20empty%20zone%20card%2C%20and%20contact%20card%20saved&part=SETUP-NEW-05%20My%20Hub%3A%20empty%20zone%20card%2C%20and%20contact%20card%20saved)</sub>

## Small details on a page

One button, chip, row or label on a page that is already designed.

### 12. Nomad setup: the steps Subscription Details and Security

**🟠 Not from Figma: planned by us**

The row of steps in the setup of a Nomad (a person with no organisation) names two steps that have no page. Either they leave the row, or they get a page.

- The row with two steps, "Zone Selection" and "Go Live", each taking half of the width
- Or: a Security page for a Nomad
- Or: a Subscription Details page for a Nomad, later, when payments start

**We ask you:**

- Do you have a page in mind behind "Subscription Details" and "Security" for a Nomad? If yes, we build it. If no, both names leave the row until payments start.

*Not built yet, so there is no picture.*

<sub>[Rules and Figma links](../sections/organisation-and-admin/nomad-setup-empty-steps.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Nomad%20setup%3A%20the%20steps%20Subscription%20Details%20and%20Security&part=ICE-01.12.04%20Nomad%20setup%3A%20the%20steps%20Subscription%20Details%20and%20Security)</sub>

### 13. ICE operator: "Enter an organisation" in the side rail

**🟠 Not from Figma: planned by us**

An ICE operator is our own staff. They can enter a customer's organisation to help. The entry is in the account menu today; this adds it to the organisation pop-up in the side rail.

- The organisation pop-up with "Enter an organisation" at the end
- The same for an operator with no organisation of their own

*Not built yet, so there is no picture.*

<sub>[Rules and Figma links](../sections/organisation-and-admin/operator-entry-in-the-rail.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=ICE%20operator%3A%20%22Enter%20an%20organisation%22%20in%20the%20side%20rail&part=ICE-01.09.37%20ICE%20operator%3A%20%22Enter%20an%20organisation%22%20in%20the%20side%20rail)</sub>
