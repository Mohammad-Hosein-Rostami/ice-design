# Quick check: ICE Contacts and Data Contacts

[Start](../README.md) › [All quick checks](README.md)

34 small things: words, confirm windows, small states. Nothing here needs a new page design. Read, look, and tell us only what to change.

### [✅ Answer for this whole page](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Quick%20check%3A%20ICE%20Contacts%20and%20Data%20Contacts&part=Quick%20check%3A%20ICE%20Contacts%20and%20Data%20Contacts)

Choose *Approved as it is*, or write the changes in the notes with the number and name of the part, such as "3, Delete one of my cards: the button says Remove". What you do not mention counts as approved; a question stays open until you answer it.

## Small windows that ask something

A confirm window: check the question and the names of the buttons.

### 1. Remove a card from your holder, and the notice to its owner

**🟡 Partly from Figma: the states listed here are ours**

A card holder is the place where a person keeps the cards other people shared with them. Removing one takes two windows in a row: first an information window, then a second question. After that, the card's owner gets a notice.

- First window: what will happen, with the new text
- Second window: the last question, with the new text
- Removing, and could not remove
- Short message after: "'<Name>' Deleted from Your Contact Card Holder"
- The notice the card's owner gets
- First window, new text: the card leaves your card holder; if they have your card, it leaves theirs too, and they are told. Nothing about personal data and nothing to agree to
- Second window, with the same two facts
- The other person removed the cards first, or deleted the card: the window closes and no error stays on the page

**We ask you:**

- Where should the notice show: in the bell, by email, or both? The bell reaches people who are in ICE. Email also reaches people who are away.
- Are two windows in a row still needed? One window is quicker. Two make a mistake less likely.

*Not built yet, so there is no picture.*

<sub>[Rules and Figma links](../sections/contacts/card-removed-notice.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Remove%20a%20card%20from%20your%20holder%2C%20and%20the%20notice%20to%20its%20owner&part=ICE-01.52.02.01%20Remove%20a%20card%20from%20your%20holder%2C%20and%20the%20notice%20to%20its%20owner)</sub>

### 2. Delete one of my cards

**🟠 Not from Figma: our own design**

The question that comes up before a person deletes one of their own cards.

- The question: "Are you sure you want to Delete this Card?" with "Delete" and "Cancel"
- Deleting: the button works and cannot be pressed again
- Could not be deleted
- Short message after: "Contact Card Deleted"

**The question before one of your cards is deleted.** (computer)

<img src="../pictures/contacts/delete-my-card-01-computer.png" alt="The question before one of your cards is deleted.">

**The card could not be deleted.** (computer)

<img src="../pictures/contacts/delete-my-card-02-computer.png" alt="The card could not be deleted.">

**The short message after a card is deleted.** (computer)

<img src="../pictures/contacts/delete-my-card-03-computer.png" alt="The short message after a card is deleted.">

<sub>[Rules and Figma links](../sections/contacts/delete-my-card.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Delete%20one%20of%20my%20cards&part=ICE-01.52.40%20Delete%20one%20of%20my%20cards)</sub>

### 3. Data Contacts: delete a record, and undo

**🟡 Partly from Figma: the states listed here are ours**

Data Contacts are private records a person keeps about people who may not use ICE. This is the question before a record is deleted, and the messages after it.

- The question: "Are You sure You want to delete This Contact?" with "Delete" and "Cancel"
- Could not be deleted
- Undo did not work: the reason in the same message, with "Retry"
- Undo has to wait: "Too many requests. Try again in <number> seconds"

**The question before a person is deleted from Data Contacts.** (computer)

<img src="../pictures/contacts/data-contacts-delete-01-computer.png" alt="The question before a person is deleted from Data Contacts.">

**The person could not be deleted.** (computer)

<img src="../pictures/contacts/data-contacts-delete-02-computer.png" alt="The person could not be deleted.">

**The person was deleted, and "Undo" did not work.** (computer)

<img src="../pictures/contacts/data-contacts-delete-03-computer.png" alt="The person was deleted, and 'Undo' did not work.">

<sub>[Rules and Figma links](../sections/contacts/data-contacts-delete.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Data%20Contacts%3A%20delete%20a%20record%2C%20and%20undo&part=ICE-01.56.13%20Data%20Contacts%3A%20delete%20a%20record%2C%20and%20undo)</sub>

### 4. Take back a card you shared

**🟡 Partly from Figma: the states listed here are ours**

After somebody accepted your card, you can take it back out of their card holder (the cards other people shared with them). The button is on the accepted request, in the list of sent requests.

- Button "Remove Shared Cards" on an accepted request
- The question before it
- Working, and could not be removed
- Short message after: "Shared Cards Removed"
- The question with the new text: your card leaves their card holder and they are told; if you have their card, it leaves your card holder too

**We ask you:**

- Which question stays? Figma's names the person, which is clearer. Ours also fits when several cards go at once.

**An accepted request with its "Remove Shared Cards" button.** (computer)

<img src="../pictures/contacts/remove-shared-cards-01-computer.png" alt="An accepted request with its 'Remove Shared Cards' button.">

**The question before your shared cards are taken back.** (computer)

<img src="../pictures/contacts/remove-shared-cards-02-computer.png" alt="The question before your shared cards are taken back.">

**The short message after your shared cards are taken back.** (computer)

<img src="../pictures/contacts/remove-shared-cards-03-computer.png" alt="The short message after your shared cards are taken back.">

**Your shared cards could not be taken back.** (computer)

<img src="../pictures/contacts/remove-shared-cards-04-computer.png" alt="Your shared cards could not be taken back.">

<sub>[Rules and Figma links](../sections/contacts/remove-shared-cards.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Take%20back%20a%20card%20you%20shared&part=ICE-01.52.24%20Take%20back%20a%20card%20you%20shared)</sub>

### 5. Leave a form with unsaved edits

**🟠 Not from Figma: our own design**

A question that comes up when a person closes a card or a record before saving. There is also a softer reminder for when only the Notes were not saved.

- Close the card form: "If you Close this now, before Saving, your Edits will be Lost. Are you sure you want to Close?"
- Leave any other form in Contacts or Data Contacts
- Reminder: only the Notes are not saved
- The same on a phone
- Edit My Card, saved one tab while another tab still has changes: a short message, and the window stays open on the next changed tab

**We ask you:**

- Which buttons should every form use: "Save Changes" and "Discard Changes", or "Continue editing" and "Delete Selection"? Figma has both. The first pair lets people save on the way out.

**Closing "Edit My Card" before saving asks first.** (computer)

<img src="../pictures/contacts/leave-with-unsaved-edits-01-computer.png" alt="Closing 'Edit My Card' before saving asks first.">

**Leaving the form of a scanned card asks whether to save.** (computer)

<img src="../pictures/contacts/leave-with-unsaved-edits-02-computer.png" alt="Leaving the form of a scanned card asks whether to save.">

**Closing "Edit My Card" before saving, on a phone.** (phone)

<img src="../pictures/contacts/leave-with-unsaved-edits-03-phone.png" alt="Closing 'Edit My Card' before saving, on a phone." width="300">

<sub>[Rules and Figma links](../sections/contacts/leave-with-unsaved-edits.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Leave%20a%20form%20with%20unsaved%20edits&part=ICE-01.52.17%20Leave%20a%20form%20with%20unsaved%20edits)</sub>

## Short messages and texts

Only words: a message, a line under a field, a bell row or an email. Check the wording.

### 6. QR code messages, and "saved your card" in the bell

**🟡 Partly from Figma: the states listed here are ours**

People can scan each other's QR code to add a card to their card holder (the cards other people shared with them). These messages show when a scan cannot add a card. When it works, the owner of the code gets a line in the bell.

- You scanned your own code, planned text: "This is your own QR code."
- You have no card yet, planned text: "Create your own card first, then scan again." with a link to My Card
- Line in the bell of the person whose code was scanned: "<Name> saved your card"
- All scan messages on a phone, with the drawn ones: already have it, too old, not found
- The question "Do you want to share your contact card with <Name>?": Accept while the person's own cards load
- The same question when the cards could not load, with the button "Retry"; Decline still works

**After a good scan, the question whether to share your own card back.** (phone)

<img src="../pictures/contacts/qr-scan-messages-01-phone.png" alt="After a good scan, the question whether to share your own card back." width="300">

**Scanning a QR code that has expired.** (phone)

<img src="../pictures/contacts/qr-scan-messages-02-phone.png" alt="Scanning a QR code that has expired." width="300">

<sub>[Rules and Figma links](../sections/contacts/qr-scan-messages.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=QR%20code%20messages%2C%20and%20%22saved%20your%20card%22%20in%20the%20bell&part=ICE-01.52.03.03%20QR%20code%20messages%2C%20and%20%22saved%20your%20card%22%20in%20the%20bell)</sub>

### 7. Business card scan is not available

**🟠 Not from Figma: planned by us**

People can take a photo of a paper business card, and ICE reads the details from it. This part is what they see when that service is not ready.

- The business card panel with only "Add manually" and one line that scanning is not available
- The panel while ICE checks if scanning works: the buttons show as loading
- Scanning stops while the person takes the photos: the same line, with "Add manually"
- Photo could not be read: "Could not read that image. Try another photo of the business card."
- The same on a phone

**We ask you:**

- Is one line in the panel enough, or do you want a small picture with it?

*Not built yet, so there is no picture.*

<sub>[Rules and Figma links](../sections/contacts/card-scan-not-available.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Business%20card%20scan%20is%20not%20available&part=ICE-01.52.04.03%20Business%20card%20scan%20is%20not%20available)</sub>

### 8. Card holder: a sharing change was not saved

**🟠 Not from Figma: planned by us**

In the card holder (the cards other people shared with you), a person can change what each contact sees of their own card. This is the message when that change could not be saved.

- The window "Edit Your Permissions" while it saves
- The same window when nothing could be saved, with the reason
- The window when its choices could not load, with the button "Retry"
- Saved: the short message "Changes Saved"
- The same on a phone

*Not built yet, so there is no picture.*

<sub>[Rules and Figma links](../sections/contacts/card-permission-save-error.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Card%20holder%3A%20a%20sharing%20change%20was%20not%20saved&part=ICE-01.52.10.01%20Card%20holder%3A%20a%20sharing%20change%20was%20not%20saved)</sub>

### 9. Add a card: errors in the form

**🟠 Not from Figma: our own design**

What people see when the form for a new card has a mistake, or when the card could not be saved.

- Field missing or too long, with the text under the field
- Phone number hint: "International format: choose the country code, then type the number"
- Phone number wrong: "Enter the number in international format, for example +44 7700 900123"
- The card could not be saved: a red box above the buttons, with the reason
- Error on a tab that is not open
- The same on a phone

**A new card with a mobile number that is not valid.** (computer)

<img src="../pictures/contacts/add-card-errors-01-computer.png" alt="A new card with a mobile number that is not valid.">

**The new card could not be saved: a red box says so.** (computer)

<img src="../pictures/contacts/add-card-errors-02-computer.png" alt="The new card could not be saved: a red box says so.">

**The new card could not be saved, on a phone.** (phone)

<img src="../pictures/contacts/add-card-errors-03-phone.png" alt="The new card could not be saved, on a phone." width="300">

**A new business card saved with nothing filled in: each missing field says so.** (computer)

<img src="../pictures/contacts/add-card-errors-04-computer.png" alt="A new business card saved with nothing filled in: each missing field says so.">

<sub>[Rules and Figma links](../sections/contacts/add-card-errors.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Add%20a%20card%3A%20errors%20in%20the%20form&part=ICE-01.52.37%20Add%20a%20card%3A%20errors%20in%20the%20form)</sub>

### 10. Share a card: short messages

**🟡 Partly from Figma: the states listed here are ours**

When a person shares their card or accepts one, a short message says what happened. Sent, Not sent and Added are drawn. The ones below are not.

- Could not be shared: "Your Contact Card was not shared"
- Something else failed: "Something went wrong. Please try again later."
- Share pressed with no card chosen: "You must select at least 1 item(s)"
- Two cards chosen, one still to check: "Now you need to Edit Permissions on Your other Card"
- You did not take the other person's card: "'<Name>' will be Notified that you Declined to Accept"

**Pressing "Share" before a card is chosen.** (computer)

<img src="../pictures/contacts/share-card-messages-01-computer.png" alt="Pressing 'Share' before a card is chosen.">

**The card could not be shared.** (computer)

<img src="../pictures/contacts/share-card-messages-02-computer.png" alt="The card could not be shared.">

**The short message after you decline a card request.** (computer)

<img src="../pictures/contacts/share-card-messages-03-computer.png" alt="The short message after you decline a card request.">

<sub>[Rules and Figma links](../sections/contacts/share-card-messages.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Share%20a%20card%3A%20short%20messages&part=ICE-01.52.22%20Share%20a%20card%3A%20short%20messages)</sub>

### 11. ICE Contacts: when an action fails

**🟠 Not from Figma: our own design**

A short message shows when something a person did in ICE Contacts could not be done. Each action needs its own words, so people know what did not happen.

- Could not save
- Could not delete
- Could not send again
- Could not mark as seen
- A field is wrong: "Check the highlighted fields"
- Offline: "You are offline — reconnect and try again"
- Too many tries: "Too many requests — wait before trying again"
- The person has left: "This person is no longer available on ICE"
- Plan limit reached: "You have reached your plan's limit for this. See Billing in your account."

**A contact action while there is no internet connection.** (computer)

<img src="../pictures/contacts/contacts-failure-messages-01-computer.png" alt="A contact action while there is no internet connection.">

**A contact action after too many tries in a short time.** (computer)

<img src="../pictures/contacts/contacts-failure-messages-02-computer.png" alt="A contact action after too many tries in a short time.">

**A contact action for a person who is no longer on ICE.** (computer)

<img src="../pictures/contacts/contacts-failure-messages-03-computer.png" alt="A contact action for a person who is no longer on ICE.">

<sub>[Rules and Figma links](../sections/contacts/contacts-failure-messages.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=ICE%20Contacts%3A%20when%20an%20action%20fails&part=ICE-01.52.48%20ICE%20Contacts%3A%20when%20an%20action%20fails)</sub>

### 12. My Card: short success messages

**🟠 Not from Figma: our own design**

Short messages that show after a person changes, adds or chooses one of their own cards.

- After an edit: "Changes Saved"
- After a new card: "New Card Added"
- After choosing the default card: "New Card Set as Your First Default Card" (or Second, and so on)

**The short message after a card is changed.** (computer)

<img src="../pictures/contacts/my-card-success-messages-01-computer.png" alt="The short message after a card is changed.">

**The short message after a new card is added.** (computer)

<img src="../pictures/contacts/my-card-success-messages-02-computer.png" alt="The short message after a new card is added.">

**The short message after a new card becomes your first default card.** (computer)

<img src="../pictures/contacts/my-card-success-messages-03-computer.png" alt="The short message after a new card becomes your first default card.">

<sub>[Rules and Figma links](../sections/contacts/my-card-success-messages.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=My%20Card%3A%20short%20success%20messages&part=ICE-01.52.30%20My%20Card%3A%20short%20success%20messages)</sub>

### 13. Data Contacts: "this may be a duplicate" before saving

**🟠 Not from Figma: planned by us**

A Data Contact is a private record about somebody who may not use ICE. When a person saves one that looks like a record they already have, a window tells them first.

- The window on save: it names the record that is already there, with "go back" and "save anyway"
- Company and Role with the required mark, and the hint that a dash is fine for an unknown role
- A scan that found no company or role: both fields are marked
- The same on a phone

**We ask you:**

- Should the window link to the record that is already there? It helps people compare, but it takes them away from the form.

*Not built yet, so there is no picture.*

<sub>[Rules and Figma links](../sections/contacts/duplicate-warning-while-typing.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Data%20Contacts%3A%20%22this%20may%20be%20a%20duplicate%22%20before%20saving&part=ICE-01.52.01.04%20Data%20Contacts%3A%20%22this%20may%20be%20a%20duplicate%22%20before%20saving)</sub>

### 14. Scanning: camera blocked, no picture, and hints

**🟠 Not from Figma: our own design**

Messages over the camera while a person scans a QR code or a paper business card.

- Camera blocked, QR code: "Camera access is required to scan a QR code. Allow camera permission in your browser settings."
- Camera blocked, business card: "Camera access is required to scan your business card. Allow camera permission in your browser settings."
- No picture: "Could not capture an image. Make sure the camera is ready and try again."
- Hint, not sharp: "The camera couldn’t focus properly. Hold steady or adjust the distance."
- Hint, held at an angle: "Hold the camera directly in front of the QR code for a better scan"
- Hint, part of the code is hidden: "Part of the QR code is covered or damaged. Uncover it or use an intact code."
- All of these on a phone

**Scanning a business card with the camera blocked. Both frames, front and reverse side, say "Camera access is required to scan your business card. Allow camera permission in your browser settings."** (computer)

<img src="../pictures/contacts/scan-camera-messages-01-computer.png" alt="Scanning a business card with the camera blocked. Both frames, front and reverse side, say 'Camera access is required to scan your business card. Allow camera permission in your browser settings.'">

**Scanning a business card while the camera is blocked.** (computer)

<img src="../pictures/contacts/scan-camera-messages-02-computer.png" alt="Scanning a business card while the camera is blocked.">

**The hint when the business card is blurred.** (computer)

<img src="../pictures/contacts/scan-camera-messages-03-computer.png" alt="The hint when the business card is blurred.">

**The hint when the business card is held at a wrong angle, on a phone.** (phone)

<img src="../pictures/contacts/scan-camera-messages-04-phone.png" alt="The hint when the business card is held at a wrong angle, on a phone." width="300">

**Scanning a QR code while the camera is blocked.** (computer)

<img src="../pictures/contacts/scan-camera-messages-05-computer.png" alt="Scanning a QR code while the camera is blocked.">

<sub>[Rules and Figma links](../sections/contacts/scan-camera-messages.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Scanning%3A%20camera%20blocked%2C%20no%20picture%2C%20and%20hints&part=ICE-01.52.03.04%20Scanning%3A%20camera%20blocked%2C%20no%20picture%2C%20and%20hints)</sub>

### 15. Scanning: short messages

**🟠 Not from Figma: our own design**

Short messages that come and go while a person scans or uploads a card.

- "Business card uploaded"
- "QR code detected on the captured image"
- "Unable to share your Contact Card. Please try again."

**The short message after a business card is uploaded.** (computer)

<img src="../pictures/contacts/scan-short-messages-01-computer.png" alt="The short message after a business card is uploaded.">

**The short message when the chosen picture holds a QR code.** (computer)

<img src="../pictures/contacts/scan-short-messages-02-computer.png" alt="The short message when the chosen picture holds a QR code.">

**Your card could not be shared back after a scan.** (computer)

<img src="../pictures/contacts/scan-short-messages-03-computer.png" alt="Your card could not be shared back after a scan.">

<sub>[Rules and Figma links](../sections/contacts/scan-short-messages.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Scanning%3A%20short%20messages&part=ICE-01.52.04.02%20Scanning%3A%20short%20messages)</sub>

### 16. Data Contacts: the file cannot be used

**🟠 Not from Figma: our own design**

Data Contacts are private records a person keeps about people who may not use ICE. People can add many at once from a CSV file (a simple spreadsheet). These messages show under the file field when the file cannot be used.

- Too big: "The CSV file is too large"
- Wrong kind of file: "Upload a valid CSV file using the template"
- Offline: "Unable to connect. Check your connection and try again"
- The same on a phone

**The CSV file is too large.** (computer)

<img src="../pictures/contacts/csv-file-refused-01-computer.png" alt="The CSV file is too large.">

**The file is not a CSV made with the template.** (computer)

<img src="../pictures/contacts/csv-file-refused-02-computer.png" alt="The file is not a CSV made with the template.">

**The CSV file could not be sent without a connection.** (computer)

<img src="../pictures/contacts/csv-file-refused-03-computer.png" alt="The CSV file could not be sent without a connection.">

**The file is not a valid CSV, on a phone.** (phone)

<img src="../pictures/contacts/csv-file-refused-04-phone.png" alt="The file is not a valid CSV, on a phone." width="300">

<sub>[Rules and Figma links](../sections/contacts/csv-file-refused.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Data%20Contacts%3A%20the%20file%20cannot%20be%20used&part=ICE-01.56.03%20Data%20Contacts%3A%20the%20file%20cannot%20be%20used)</sub>

### 17. Data Contacts: template download message

**🟠 Not from Figma: our own design**

People can download an empty example file before they add many Data Contacts (private records about people who may not use ICE) at once. A small card at the bottom right shows the download.

- Download running: file name, a moving line without a percentage, and a close button
- Download finished
- Download failed: the card closes and a short error message shows
- Several downloads at once, up to five

**The CSV template is being downloaded.** (computer)

<img src="../pictures/contacts/csv-template-download-message-01-computer.png" alt="The CSV template is being downloaded.">

**The CSV template is downloaded.** (computer)

<img src="../pictures/contacts/csv-template-download-message-02-computer.png" alt="The CSV template is downloaded.">

**The CSV template could not be downloaded.** (computer)

<img src="../pictures/contacts/csv-template-download-message-03-computer.png" alt="The CSV template could not be downloaded.">

<sub>[Rules and Figma links](../sections/contacts/csv-template-download-message.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Data%20Contacts%3A%20template%20download%20message&part=ICE-01.56.05.09%20Data%20Contacts%3A%20template%20download%20message)</sub>

### 18. My Card: the message about the School card, and the Marketing text

**🟠 Not from Figma: planned by us**

On My Card, a message points a person to their card in School, a separate part of ICE for schools. This is its link, its close button and the small window that asks which organisation to open. The part also holds the text of the Marketing switch, which says whether a contact may send marketing.

- The message with a working link
- The message without a link, for a person with no School profile
- A small window at the link: choose one of several organisations
- Marketing switch on: a text that says this person may send you marketing
- Marketing switch off: a text that says this person may not
- The same on a phone

*Not built yet, so there is no picture.*

<sub>[Rules and Figma links](../sections/contacts/my-card-parent-card-message.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=My%20Card%3A%20the%20message%20about%20the%20School%20card%2C%20and%20the%20Marketing%20text&part=ICE-01.52.50.01%20My%20Card%3A%20the%20message%20about%20the%20School%20card%2C%20and%20the%20Marketing%20text)</sub>

## Loading, empty and could not load

A short text and maybe a small picture, inside a page that is already designed.

### 19. ICE Contacts lists: loading, error and nothing found

**🟠 Not from Figma: our own design**

ICE Contacts is where people find other ICE users and keep the cards they shared. These states take the place of the people list, the card holder and the card requests while they load, when they fail, and when a search finds nobody.

- Loading: grey card shapes
- More rows loading: a small spinner under the list
- Could not load: "Unable to load contacts — try again", with the button "Try again"
- No access: "You do not have access to ICE Contacts"
- Offline: "You are offline — reconnect and try again"
- Too many requests: "Too many requests — wait before trying again"
- Search finds nobody in the people list
- Search finds nobody in the card holder
- Search or filter with no result, in every list: "No results for "<search>"" with "Clear search and filters"
- All of these on a phone

**ICE Contacts while the people are still loading.** (computer)

<img src="../pictures/contacts/contacts-list-loading-and-no-results-01-computer.png" alt="ICE Contacts while the people are still loading.">

**ICE Contacts when the list could not load, with "Try again".** (computer)

<img src="../pictures/contacts/contacts-list-loading-and-no-results-02-computer.png" alt="ICE Contacts when the list could not load, with 'Try again'.">

**A search in ICE Contacts that finds nobody.** (computer)

<img src="../pictures/contacts/contacts-list-loading-and-no-results-03-computer.png" alt="A search in ICE Contacts that finds nobody.">

**ICE Contacts on a phone for somebody without access.** (phone)

<img src="../pictures/contacts/contacts-list-loading-and-no-results-04-phone.png" alt="ICE Contacts on a phone for somebody without access." width="300">

<sub>[Rules and Figma links](../sections/contacts/contacts-list-loading-and-no-results.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=ICE%20Contacts%20lists%3A%20loading%2C%20error%20and%20nothing%20found&part=ICE-01.52.09.02%20ICE%20Contacts%20lists%3A%20loading%2C%20error%20and%20nothing%20found)</sub>

### 20. Data Contacts: error, no access, wait and offline

**🟠 Not from Figma: our own design**

Data Contacts are private records a person keeps about people who may not use ICE. These states take the place of the list when it cannot be shown.

- Loading
- Could not load: "Unable to load Data Contacts. Try again", with the button "Retry"
- No access, inside the page: "You don’t have access to Data Contacts" in a calm blue box
- No access, as a full page: "Access Denied" and "You don't have permission to access this page"
- Too many requests: "Too many requests. Try again in <number> seconds"
- Offline: "Unable to connect. Check your connection and try again"
- All of these in dark colours and on a phone

**We ask you:**

- On the no access page, should the filters, Export and Upload buttons stay or go? Today they stay. Removing them makes it clear that nothing works here.

**No access** (computer)

<img src="../pictures/contacts/data-contacts-list-states-01-computer.png" alt="No access">

**No access, dark colours (needs its own colours for the text)** (computer)

<img src="../pictures/contacts/data-contacts-list-states-02-computer.png" alt="No access, dark colours (needs its own colours for the text)">

**No access, on a narrow phone in Arabic** (phone)

<img src="../pictures/contacts/data-contacts-list-states-03-phone.png" alt="No access, on a narrow phone in Arabic" width="300">

**No access as a full page: a Sponsored member who opens the page by its address** (computer)

<img src="../pictures/contacts/data-contacts-list-states-04-computer.png" alt="No access as a full page: a Sponsored member who opens the page by its address">

<sub>[Rules and Figma links](../sections/contacts/data-contacts-list-states.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Data%20Contacts%3A%20error%2C%20no%20access%2C%20wait%20and%20offline&part=ICE-01.52.09.03%20Data%20Contacts%3A%20error%2C%20no%20access%2C%20wait%20and%20offline)</sub>

### 21. My Card: loading

**🟠 Not from Figma: our own design**

My Card shows the person's own cards on the left and the chosen card on the right. This is what they see while the cards load.

- Loading: three grey cards on the left, grey lines on the right
- Could not load: a red box in place of the whole page, "Unable to load contacts — try again", with "Try again"
- Both on a phone

**We ask you:**

- The error text says "contacts", but this page shows the person's own cards. Which words fit better?

**My Card while your cards are still loading.** (computer)

<img src="../pictures/contacts/my-card-loading-01-computer.png" alt="My Card while your cards are still loading.">

**My Card when your cards could not load.** (computer)

<img src="../pictures/contacts/my-card-loading-02-computer.png" alt="My Card when your cards could not load.">

**My Card still loading on a phone.** (phone)

<img src="../pictures/contacts/my-card-loading-03-phone.png" alt="My Card still loading on a phone." width="300">

<sub>[Rules and Figma links](../sections/contacts/my-card-loading.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=My%20Card%3A%20loading&part=ICE-01.52.39%20My%20Card%3A%20loading)</sub>

### 22. Data Contacts: search finds nothing

**🟡 Partly from Figma: the states listed here are ours**

Data Contacts are private records a person keeps about people who may not use ICE. This shows when a search or a filter matches no record.

- Search finds nothing: "No results for "<search>""
- Filters match nothing: "No results found", with the button "Clear search and filters"
- Both on a phone

**A search in Data Contacts that finds nobody.** (computer)

<img src="../pictures/contacts/data-contacts-no-results-01-computer.png" alt="A search in Data Contacts that finds nobody.">

**Filters in Data Contacts that match nobody.** (computer)

<img src="../pictures/contacts/data-contacts-no-results-02-computer.png" alt="Filters in Data Contacts that match nobody.">

**A search in Data Contacts that finds nobody, on a phone.** (phone)

<img src="../pictures/contacts/data-contacts-no-results-03-phone.png" alt="A search in Data Contacts that finds nobody, on a phone." width="300">

<sub>[Rules and Figma links](../sections/contacts/data-contacts-no-results.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Data%20Contacts%3A%20search%20finds%20nothing&part=ICE-01.56.12%20Data%20Contacts%3A%20search%20finds%20nothing)</sub>

### 23. Personal setup could not load

**🟠 Not from Figma: our own design**

On the first sign-in, My Hub (the home page) leads a person through setting up their account and card. This is what they see when that setup cannot be read, or when a finished step cannot be saved.

- Loading: the page is blank today and needs a loading look
- Could not load: a notice in place of the page, with "Try again"
- A step could not be saved: a red short message with the reason
- The same on a phone

**Your personal setup could not load, with "Try again".** (computer)

<img src="../pictures/contacts/personal-setup-not-loaded-01-computer.png" alt="Your personal setup could not load, with 'Try again'.">

**The last step of the tour could not be saved.** (computer)

<img src="../pictures/contacts/personal-setup-not-loaded-02-computer.png" alt="The last step of the tour could not be saved.">

**Your personal setup could not load, on a phone.** (phone)

<img src="../pictures/contacts/personal-setup-not-loaded-03-phone.png" alt="Your personal setup could not load, on a phone." width="300">

<sub>[Rules and Figma links](../sections/contacts/personal-setup-not-loaded.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Personal%20setup%20could%20not%20load&part=Personal%20setup%20could%20not%20load)</sub>

### 24. Card holder: one person's cards are loading

**🟠 Not from Figma: our own design**

In the card holder (the cards other people shared with you), a click on a person opens a narrow window with their cards. This is that window before the cards are there.

- Loading
- Could not load: "Unable to load contacts — try again", with "Try again"
- The person has left: "This person is no longer available on ICE"
- The same on a phone

**A card from your card holder while it is still loading.** (computer)

<img src="../pictures/contacts/holder-card-loading-01-computer.png" alt="A card from your card holder while it is still loading.">

**A card from your card holder still loading, on a phone.** (phone)

<img src="../pictures/contacts/holder-card-loading-02-phone.png" alt="A card from your card holder still loading, on a phone." width="300">

**A card from your card holder could not load.** (computer)

<img src="../pictures/contacts/holder-card-loading-03-computer.png" alt="A card from your card holder could not load.">

**A card of a person who is no longer on ICE.** (computer)

<img src="../pictures/contacts/holder-card-loading-04-computer.png" alt="A card of a person who is no longer on ICE.">

<sub>[Rules and Figma links](../sections/contacts/holder-card-loading.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Card%20holder%3A%20one%20person%27s%20cards%20are%20loading&part=ICE-01.52.33%20Card%20holder%3A%20one%20person%27s%20cards%20are%20loading)</sub>

### 25. My QR code: loading, failed and too old

**🟠 Not from Figma: our own design**

The panel "Share My QR Code" on the scan page shows a person's own code, so others can scan it and get their card.

- Loading: a grey square
- Could not load, with "Try again"
- The code got too old while the page was open
- The same on a phone

**The panel on the left while the code loads** (computer)

<img src="../pictures/contacts/my-qr-code-states-01-computer.png" alt="The panel on the left while the code loads">

<sub>[Rules and Figma links](../sections/contacts/my-qr-code-states.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=My%20QR%20code%3A%20loading%2C%20failed%20and%20too%20old&part=ICE-01.52.03.05%20My%20QR%20code%3A%20loading%2C%20failed%20and%20too%20old)</sub>

### 26. Data Contacts: loading and errors in one record

**🟠 Not from Figma: our own design**

Data Contacts are private records a person keeps about people who may not use ICE. A record opens in a side panel to view or edit it. These are the states of that panel when it is not ready or a save does not work.

- Loading, in the view and in the edit panel
- The record is gone: "This contact is no longer available"
- Somebody changed it in the meantime: "This action conflicts with a recent change. Refresh and try again"
- Wrong fields: "Check the highlighted fields and try again"
- Text under a field: "This field is required", "Enter a valid email address", "This value is already in use", "Check this value"
- The same on a phone

**We ask you:**

- One text says "Refresh and try again", but the panel has no button for that. Add a button, or change the text? A button is quicker for people. New text needs no new control.
- A note in Figma says "Sliders may change to this design". We think a slider is the panel that comes in from the side when you open or edit a contact. Do all these panels follow the newer design? A: yes. B: no, they stay as drawn, and the note can go.

**A person's details still loading.** (computer)

<img src="../pictures/contacts/data-contact-record-states-01-computer.png" alt="A person's details still loading.">

**The person was deleted by somebody else.** (computer)

<img src="../pictures/contacts/data-contact-record-states-02-computer.png" alt="The person was deleted by somebody else.">

**Somebody else changed the person at the same time.** (computer)

<img src="../pictures/contacts/data-contact-record-states-03-computer.png" alt="Somebody else changed the person at the same time.">

**The server refused two fields, on a phone.** (phone)

<img src="../pictures/contacts/data-contact-record-states-04-phone.png" alt="The server refused two fields, on a phone." width="300">

<sub>[Rules and Figma links](../sections/contacts/data-contact-record-states.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Data%20Contacts%3A%20loading%20and%20errors%20in%20one%20record&part=ICE-01.56.11%20Data%20Contacts%3A%20loading%20and%20errors%20in%20one%20record)</sub>

## Small details on a page

One button, chip, row or label on a page that is already designed.

### 27. Data Contacts: export button and sorting

**🟠 Not from Figma: our own design**

Data Contacts are private records a person keeps about people who may not use ICE. People can download the list as a CSV file (a simple spreadsheet) and choose the order of the list.

- Export button "Export CSV": ready, working
- Export failed: "Unable to connect. Check your connection and try again"
- Empty list: the export button is off
- Column headings as buttons: not sorted, A to Z, and Z to A
- Both on a phone

**We ask you:**

- We plan to put sorting in the column headings, because it saves space. Does that also work for you on a phone, or do you want a separate control there?

**The Export CSV button at the top right (the list itself is closed for this person)** (computer)

<img src="../pictures/contacts/data-contacts-export-and-sort-01-computer.png" alt="The Export CSV button at the top right (the list itself is closed for this person)">

<sub>[Rules and Figma links](../sections/contacts/data-contacts-export-and-sort.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Data%20Contacts%3A%20export%20button%20and%20sorting&part=ICE-01.56.05%20Data%20Contacts%3A%20export%20button%20and%20sorting)</sub>

### 28. Page tips: the first pop-up

**🟡 Partly from Figma: the states listed here are ours**

ICE has short tours that explain a page. They start from the T button in the header. This first pop-up shows once, on the first visit to Data Contacts or My Hub.

- First pop-up on Data Contacts and on My Hub: check it against the frame
- The next steps of each tour, with their final words
- The pop-up on a phone

**We ask you:**

- What are the final words of each step, and which part of the page does each step point at?
- What should the first line say to a Nomad (a person with no organisation)? It names an organisation today.

**The welcome window of the page tips on Data Contacts.** (computer)

<img src="../pictures/contacts/page-tips-welcome-01-computer.png" alt="The welcome window of the page tips on Data Contacts.">

**The welcome window of the page tips on a phone.** (phone)

<img src="../pictures/contacts/page-tips-welcome-02-phone.png" alt="The welcome window of the page tips on a phone." width="300">

**The first window of the page tips on My Hub.** (computer)

<img src="../pictures/contacts/page-tips-welcome-03-computer.png" alt="The first window of the page tips on My Hub.">

<sub>[Rules and Figma links](../sections/contacts/page-tips-welcome.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Page%20tips%3A%20the%20first%20pop-up&part=ICE-01.56.06%20Page%20tips%3A%20the%20first%20pop-up)</sub>

### 29. Card details: Message, ICE Calls, and no number of contacts

**🟡 Partly from Figma: the states listed here are ours**

Figma shows a line such as "53 Contacts" in a person's card details. ICE does not have this number, so the line shows only a dash today. The same window gets working Message and ICE Calls rows.

- Card details without the line, with the space closed up
- The same on My Card, which has the line too
- Message and ICE Calls as rows to press, when the person allowed them
- The same two rows as plain text, when they are not allowed, and on a person's own card
- A card with several phone numbers, emails and websites: all of them show, and the card scrolls

**My Card today: "Message" and "ICE Calls" are plain text on the person's own card, and the line for the number of contacts still shows only a dash.** (computer)

<img src="../pictures/contacts/contact-count-left-out-01-computer.png" alt="My Card today: 'Message' and 'ICE Calls' are plain text on the person's own card, and the line for the number of contacts still shows only a dash.">

**My Card today for a sponsored member: the same plain "Message" and "ICE Calls" rows, and the dash in place of the number of contacts.** (computer)

<img src="../pictures/contacts/contact-count-left-out-02-computer.png" alt="My Card today for a sponsored member: the same plain 'Message' and 'ICE Calls' rows, and the dash in place of the number of contacts.">

**My Card with a dash in place of the number of contacts.** (computer)

<img src="../pictures/contacts/contact-count-left-out-03-computer.png" alt="My Card with a dash in place of the number of contacts.">

**Another person's card with a dash in place of the number of contacts.** (computer)

<img src="../pictures/contacts/contact-count-left-out-04-computer.png" alt="Another person's card with a dash in place of the number of contacts.">

<sub>[Rules and Figma links](../sections/contacts/contact-count-left-out.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Card%20details%3A%20Message%2C%20ICE%20Calls%2C%20and%20no%20number%20of%20contacts&part=ICE-01.52.08%20Card%20details%3A%20Message%2C%20ICE%20Calls%2C%20and%20no%20number%20of%20contacts)</sub>

### 30. Scan page for Sponsored members

**🟠 Not from Figma: our own design**

Sponsored members (outside people an organisation brings in) see a shorter scan page: only the two QR code panels. The business card panel is not there.

- Scan page with two panels, on a computer
- The same on a phone

**Two panels only; the QR code is still loading** (computer)

<img src="../pictures/contacts/scan-page-sponsored-members-01-computer.png" alt="Two panels only; the QR code is still loading">

<sub>[Rules and Figma links](../sections/contacts/scan-page-sponsored-members.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Scan%20page%20for%20Sponsored%20members&part=ICE-01.56.18%20Scan%20page%20for%20Sponsored%20members)</sub>

### 31. Data Contacts: Enquiry Status without a value

**🟡 Partly from Figma: the states listed here are ours**

Data Contacts are private records a person keeps about people who may not use ICE. Figma shows a line "Enquiry Status" with a value in each record. At launch, ICE has no value for it.

- The line "Enquiry Status" without a value, in the view panel
- The same line in the edit panel, where it cannot be changed

*Not built yet, so there is no picture.*

<sub>[Rules and Figma links](../sections/contacts/enquiry-status-empty.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Data%20Contacts%3A%20Enquiry%20Status%20without%20a%20value&part=ICE-01.56.16%20Data%20Contacts%3A%20Enquiry%20Status%20without%20a%20value)</sub>

### 32. Data Contacts: how the contact was added

**🟠 Not from Figma: planned by us**

Data Contacts are private records a person keeps about people who may not use ICE. Each record says how it was added: typed by hand, from a file, or from a scanned card. This is that line on the forms.

- Add form: "Manual Entry", read-only
- Edit form: the saved method, read-only
- Check form of a scanned card: "Scan of card", read-only
- A record with no method: a dash

*Not built yet, so there is no picture.*

<sub>[Rules and Figma links](../sections/contacts/data-contacts-entry-method.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Data%20Contacts%3A%20how%20the%20contact%20was%20added&part=ICE-01.56.17.01%20Data%20Contacts%3A%20how%20the%20contact%20was%20added)</sub>

### 33. Contacts: readable small text and links that are easy to press

**🟠 Not from Figma: planned by us**

Small changes on Data Contacts and My Card so that everybody can read the text and press the links, also with a keyboard, a screen reader or a finger.

- Data Contacts, light colours: small grey text one step darker
- Blue and red numbers in the list summary one step darker
- My Card: links with a larger area to press; nothing moves on the page
- My Card: Message and ICE Calls as plain text until they can be used
- My Card in Arabic: the arrows point the other way

*Not built yet, so there is no picture.*

<sub>[Rules and Figma links](../sections/contacts/contacts-readable-and-easy-to-press.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Contacts%3A%20readable%20small%20text%20and%20links%20that%20are%20easy%20to%20press&part=ICE-01.56.19.01%20Contacts%3A%20readable%20small%20text%20and%20links%20that%20are%20easy%20to%20press)</sub>

### 34. Switch "Show my card to other Nomads"

**🟠 Not from Figma: planned by us**

A Nomad (a person with no organisation) decides if other Nomads they do not know may see their card.

- The switch, off and on, with one line that explains it

*Not built yet, so there is no picture.*

<sub>[Rules and Figma links](../sections/contacts/show-my-card-to-nomads.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Switch%20%22Show%20my%20card%20to%20other%20Nomads%22&part=Switch%20%22Show%20my%20card%20to%20other%20Nomads%22)</sub>
