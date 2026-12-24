# Quick check: Account settings, bell and mini sidebar

[Start](../README.md) › [All quick checks](README.md)

19 small things: words, confirm windows, small states. Nothing here needs a new page design. Read, look, and tell us only what to change.

### [✅ Answer for this whole page](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Quick%20check%3A%20Account%20settings%2C%20bell%20and%20mini%20sidebar&part=Quick%20check%3A%20Account%20settings%2C%20bell%20and%20mini%20sidebar)

Choose *Approved as it is*, or write the changes in the notes with the number and name of the part, such as "3, Delete one of my cards: the button says Remove". What you do not mention counts as approved; a question stays open until you answer it.

## Small windows that ask something

A confirm window: check the question and the names of the buttons.

### 1. Remove your phone number

**🟠 Not from Figma: our own design**

When a person clears their phone number, this window asks for their current password before the number is removed.

- Asks for the password: "Remove your phone number?", "You will no longer be able to sign in with this number. Enter your password to remove it.", field "Password", buttons "Cancel" and "Remove"
- Wrong password: "This password is wrong, so your number was not removed. Check it and try again."
- The window on a phone
- Too many tries, under the password: "Too many attempts. Try again in [time]."

**The window that removes the phone number** (computer)

<img src="../pictures/account-and-notifications/phone-remove-01-computer.png" alt="The window that removes the phone number">

**Wrong password in the window** (computer)

<img src="../pictures/account-and-notifications/phone-remove-02-computer.png" alt="Wrong password in the window">

<sub>[Rules and Figma links](../sections/account-and-notifications/phone-remove.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Remove%20your%20phone%20number&part=ICE-01.18.04%20Remove%20your%20phone%20number)</sub>

### 2. Delete your account: the password field

**🟡 Partly from Figma: the states listed here are ours**

The last window before an account is closed now also asks for the current password. Figma draws this window without it.

- Window with the password field: "Are You Sure You Want to Delete Your ICE Account?", "Your account closes at once. ICE support can restore it within 30 days; after that, all your data is permanently removed.", field "Password", buttons "Cancel" and "Delete Account"
- Wrong password: "This password is wrong, so your account was not deleted. Check it and try again."
- Too many tries: "Too many attempts. Try again later."
- Refused, above the password field: "Your account can't be deleted yet", "You are the last Admin Controller or Authorised Person of an organisation. Give this role to someone else first, then delete your account."
- Goodbye page: "We're sad to see you are leaving ICE 💔", "ICE support can restore your account within 30 days; after that, all your data is permanently removed. If you ever want to return, we'd love to have you back!"
- Goodbye page with the exact date the account will be erased, in place of "30 days"
- The window on a phone, with the full button text
- Too many tries, with the time, under the password: "Too many attempts. Try again in [time]."

**Wrong password in the delete window** (computer)

<img src="../pictures/account-and-notifications/delete-account-password-01-computer.png" alt="Wrong password in the delete window">

**Too many tries** (computer)

<img src="../pictures/account-and-notifications/delete-account-password-02-computer.png" alt="Too many tries">

**The window on a phone; the button text is cut** (phone)

<img src="../pictures/account-and-notifications/delete-account-password-03-phone.png" alt="The window on a phone; the button text is cut" width="300">

**Refused: the last person with this role** (computer)

<img src="../pictures/account-and-notifications/delete-account-password-04-computer.png" alt="Refused: the last person with this role">

**Refused, on a phone; the button text is cut** (phone)

<img src="../pictures/account-and-notifications/delete-account-password-05-phone.png" alt="Refused, on a phone; the button text is cut" width="300">

<sub>[Rules and Figma links](../sections/account-and-notifications/delete-account-password.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Delete%20your%20account%3A%20the%20password%20field&part=ICE-01.18.07%20Delete%20your%20account%3A%20the%20password%20field)</sub>

## Short messages and texts

Only words: a message, a line under a field, a bell row or an email. Check the wording.

### 3. Notifications tab: saved, reset and blocked browser

**🟠 Not from Figma: our own design**

The small messages of the Notifications tab: after saving, after going back to the first settings, and when the browser cannot show notifications.

- Toast: "Changes Saved"
- Toast: "Notifications Reset", after the button "Reset to Default"
- The browser cannot do it: "This browser cannot show notifications"
- The browser needs a yes: "We need Permission from your Browser to Show Notifications"
- Count beside a zone (an area of ICE, such as Contacts): "[n] Enabled" and "All Enabled"
- Switches locked while they are being saved
- The same on a phone

**Notifications tab on a phone: "We need Permission from your Browser to Show Notifications" with "Request Permission", and "All Enabled" beside each zone.** (phone)

<img src="../pictures/account-and-notifications/notifications-saved-and-blocked-browser-01-phone.png" alt="Notifications tab on a phone: 'We need Permission from your Browser to Show Notifications' with 'Request Permission', and 'All Enabled' beside each zone." width="300">

**Notification settings right after saving.** (computer)

<img src="../pictures/account-and-notifications/notifications-saved-and-blocked-browser-02-computer.png" alt="Notification settings right after saving.">

**While the settings are being saved, every switch is locked.** (computer)

<img src="../pictures/account-and-notifications/notifications-saved-and-blocked-browser-03-computer.png" alt="While the settings are being saved, every switch is locked.">

**The message after going back to the default settings.** (computer)

<img src="../pictures/account-and-notifications/notifications-saved-and-blocked-browser-04-computer.png" alt="The message after going back to the default settings.">

**The message in a browser that cannot show notifications.** (computer)

<img src="../pictures/account-and-notifications/notifications-saved-and-blocked-browser-05-computer.png" alt="The message in a browser that cannot show notifications.">

<sub>[Rules and Figma links](../sections/account-and-notifications/notifications-saved-and-blocked-browser.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Notifications%20tab%3A%20saved%2C%20reset%20and%20blocked%20browser&part=Notifications%20tab%3A%20saved%2C%20reset%20and%20blocked%20browser)</sub>

### 4. Account Settings: saved, half saved and city messages

**🟠 Not from Figma: our own design**

The messages after a person saves Account Settings. When one field could not be saved, only that field is marked. A city needs a country first.

- Toast: "Changes Saved"
- Half saved: red field with "Not saved: select Save Changes to try again", and the toast "Something went wrong. Try again."
- City without a country: "Choose a country to save the city"
- City list: a last row that adds a new name, "Add “[typed]”"
- The sign-in email, grey, because it cannot be changed here
- Half saved, on a phone

**One field was not saved** (computer)

<img src="../pictures/account-and-notifications/account-settings-saved-and-city-01-computer.png" alt="One field was not saved">

**One field was not saved, on a phone** (phone)

<img src="../pictures/account-and-notifications/account-settings-saved-and-city-02-phone.png" alt="One field was not saved, on a phone" width="300">

**A city without a country** (computer)

<img src="../pictures/account-and-notifications/account-settings-saved-and-city-03-computer.png" alt="A city without a country">

<sub>[Rules and Figma links](../sections/account-and-notifications/account-settings-saved-and-city.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Account%20Settings%3A%20saved%2C%20half%20saved%20and%20city%20messages&part=ICE-01.99.10%20Account%20Settings%3A%20saved%2C%20half%20saved%20and%20city%20messages)</sub>

### 5. Profile picture: warning, done and refused file

**🟡 Partly from Figma: the states listed here are ours**

Changing or removing the profile picture first shows a warning, because the picture on the person's Primary Card (their main contact card) changes too. A file that does not fit is refused.

- Menu: "Change Image", with "Upload New Photo" and "Remove Photo"
- Confirm: "Any changes you make here will affect your Primary Card", buttons "Cancel" and "Continue"
- Toast: "Profile Picture Updated"
- Toast: "Profile Picture Removed"
- Error, wrong kind of file: "This file type is not supported. Upload a PNG or JPEG image."
- Error, too big: "This file is too large. Choose a smaller file."
- Error, no other reason known: "This value is not valid. Check it and try again."
- Error: "There is no profile picture to remove"
- The warning on a phone

**The question before the picture is changed.** (computer)

<img src="../pictures/account-and-notifications/profile-picture-messages-confirm.png" alt="The question before the picture is changed.">

**The message after a new picture was saved.** (computer)

<img src="../pictures/account-and-notifications/profile-picture-messages-02-computer.png" alt="The message after a new picture was saved.">

**The message when the server does not accept the picture.** (computer)

<img src="../pictures/account-and-notifications/profile-picture-messages-03-computer.png" alt="The message when the server does not accept the picture.">

**The message after the picture was removed.** (computer)

<img src="../pictures/account-and-notifications/profile-picture-messages-04-computer.png" alt="The message after the picture was removed.">

<sub>[Rules and Figma links](../sections/account-and-notifications/profile-picture-messages.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Profile%20picture%3A%20warning%2C%20done%20and%20refused%20file&part=ICE-01.61.10%20Profile%20picture%3A%20warning%2C%20done%20and%20refused%20file)</sub>

### 6. Connections: messages of email accounts

**🟡 Partly from Figma: the states listed here are ours**

On Connections a person adds their own email accounts to ICE and picks a default one. These are the small windows, empty lines and toasts around that card.

- Toast: "Your New Email Account has been Added Successfully"
- Toast: "Your New Email Account has been Set as Default"
- Toast: "Your New Email Account has been Added to Your Card Successfully"
- Toast: "Your New Email Account has been Set as Default and Added to Your Card Successfully"
- Toast: "Email Account Removed"
- Toast: "Finish signing in at [provider] in the new tab"
- Confirm: "Remove [email]?"
- Badge on an account that is not finished: "Waiting for sign-in"
- Empty: "No default email account"
- Empty: "No other email accounts"
- Error: "Enter a valid email address"
- Error: "This email account is no longer connected"
- Loading: grey bars
- The card on a phone

**Connections page while these cards are not ready** (computer)

<img src="../pictures/account-and-notifications/connections-email-accounts-01-computer.png" alt="Connections page while these cards are not ready">

**The same page on a phone** (phone)

<img src="../pictures/account-and-notifications/connections-email-accounts-02-phone.png" alt="The same page on a phone" width="300">

<sub>[Rules and Figma links](../sections/account-and-notifications/connections-email-accounts.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Connections%3A%20messages%20of%20email%20accounts&part=ICE-01.07.10.05%20Connections%3A%20messages%20of%20email%20accounts)</sub>

### 7. Connections: messages of connected and social accounts

**🟠 Not from Figma: our own design**

On Connections a person links other services, such as a calendar service, and their social profiles. These are the small windows, errors and toasts of the two cards.

- Toast: "Finish connecting [service] in the new tab"
- Toast: "[service] Connected"
- Toast: "[service] Disconnected"
- Toast: "[network] Account Linked"
- Toast: "[network] Account Unlinked"
- Window "Add Account Link", with a wrong link: "Enter the https link to your profile"
- Confirm: "Unlink your [network] account?", button "Unlink"
- A network with no account: "Not Connected"
- Error: "This service was not found. Refresh the list."
- Error: "This social account is no longer linked"
- Loading: grey bars
- The cards on a phone

**Connected accounts: the services on the page and the social accounts, some linked.** (computer)

<img src="../pictures/account-and-notifications/connections-linked-accounts-01-computer.png" alt="Connected accounts: the services on the page and the social accounts, some linked.">

**Adding a social account, with the message for a link that is not valid.** (computer)

<img src="../pictures/account-and-notifications/connections-linked-accounts-02-computer.png" alt="Adding a social account, with the message for a link that is not valid.">

**The question before a social account is unlinked.** (computer)

<img src="../pictures/account-and-notifications/connections-linked-accounts-03-computer.png" alt="The question before a social account is unlinked.">

**Connected accounts on a phone.** (phone)

<img src="../pictures/account-and-notifications/connections-linked-accounts-04-phone.png" alt="Connected accounts on a phone." width="300">

<sub>[Rules and Figma links](../sections/account-and-notifications/connections-linked-accounts.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Connections%3A%20messages%20of%20connected%20and%20social%20accounts&part=ICE-01.07.02%20Connections%3A%20messages%20of%20connected%20and%20social%20accounts)</sub>

## Loading, empty and could not load

A short text and maybe a small picture, inside a page that is already designed.

### 8. Account Settings and Billing: loading and could not load

**🟡 Partly from Figma: the states listed here are ours**

What Account Settings and Billings and Plans show while they load, and when they could not load. Figma draws only the filled form.

- Loading: grey bars in the shape of the form
- Could not load: "Something went wrong. Please try again later." with the button "Try again"
- The country list could not load: the message stands at the Country field, and the rest of the form still works
- The same on a phone

**Account Settings on a computer when two parts could not load: "Support is not available right now. Try again later." with "Try again", and two red messages at the top.** (computer)

<img src="../pictures/account-and-notifications/account-pages-loading-error-01-computer.png" alt="Account Settings on a computer when two parts could not load: 'Support is not available right now. Try again later.' with 'Try again', and two red messages at the top.">

**The same Account Settings page on a phone: two parts could not load, with "Try again" and red messages at the top.** (phone)

<img src="../pictures/account-and-notifications/account-pages-loading-error-02-phone.png" alt="The same Account Settings page on a phone: two parts could not load, with 'Try again' and red messages at the top." width="300">

**Account settings when the details could not load, with a button to try again.** (computer)

<img src="../pictures/account-and-notifications/account-pages-loading-error-03-computer.png" alt="Account settings when the details could not load, with a button to try again.">

**Account settings while the address is still loading.** (computer)

<img src="../pictures/account-and-notifications/account-pages-loading-error-04-computer.png" alt="Account settings while the address is still loading.">

**Billings and plans when the page could not load.** (computer)

<img src="../pictures/account-and-notifications/account-pages-loading-error-05-computer.png" alt="Billings and plans when the page could not load.">

**The same message on a phone.** (phone)

<img src="../pictures/account-and-notifications/account-pages-loading-error-06-phone.png" alt="The same message on a phone." width="300">

<sub>[Rules and Figma links](../sections/account-and-notifications/account-pages-loading-error.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Account%20Settings%20and%20Billing%3A%20loading%20and%20could%20not%20load&part=ICE-01.07.23%20Account%20Settings%20and%20Billing%3A%20loading%20and%20could%20not%20load)</sub>

### 9. My Memberships: loading, empty and could not load

**🟠 Not from Figma: our own design**

What My Memberships shows while it loads, when there is nothing to show, and when it could not load.

- Loading: grey cards in the shape of the tree
- Nothing to show
- Could not load: "Something went wrong. Please try again later." with the button "Try again"
- Could not load, on a phone

**Could not load** (computer)

<img src="../pictures/account-and-notifications/memberships-loading-empty-error-01-computer.png" alt="Could not load">

**Could not load, on a phone** (phone)

<img src="../pictures/account-and-notifications/memberships-loading-empty-error-02-phone.png" alt="Could not load, on a phone" width="300">

**After Try again, on a phone** (phone)

<img src="../pictures/account-and-notifications/memberships-loading-empty-error-03-phone.png" alt="After Try again, on a phone" width="300">

**My Memberships while it loads.** (computer)

<img src="../pictures/account-and-notifications/memberships-loading-empty-error-04-computer.png" alt="My Memberships while it loads.">

<sub>[Rules and Figma links](../sections/account-and-notifications/memberships-loading-empty-error.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=My%20Memberships%3A%20loading%2C%20empty%20and%20could%20not%20load&part=ICE-01.18.10%20My%20Memberships%3A%20loading%2C%20empty%20and%20could%20not%20load)</sub>

### 10. Notifications tab: loading and could not load

**🟠 Not from Figma: our own design**

What the Notifications tab shows while it loads and when it could not load.

- Loading: grey bars in the shape of the list
- Could not load: "Something went wrong. Please try again later." with the button "Try again"
- Could not load, on a phone

**Could not load** (computer)

<img src="../pictures/account-and-notifications/notifications-loading-error-01-computer.png" alt="Could not load">

**Could not load, on a phone** (phone)

<img src="../pictures/account-and-notifications/notifications-loading-error-02-phone.png" alt="Could not load, on a phone" width="300">

**Notification settings while they load.** (computer)

<img src="../pictures/account-and-notifications/notifications-loading-error-03-computer.png" alt="Notification settings while they load.">

<sub>[Rules and Figma links](../sections/account-and-notifications/notifications-loading-error.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Notifications%20tab%3A%20loading%20and%20could%20not%20load&part=ICE-01.18.14%20Notifications%20tab%3A%20loading%20and%20could%20not%20load)</sub>

### 11. My Sidebar could not load

**🟠 Not from Figma: our own design**

My Sidebar is the menu a person arranges themselves. When it cannot load, they get the normal menu and no message.

- Text, one line above the normal menu: "Your sidebar could not be loaded", with "Try again"

**Today: it could not load and nothing says so** (computer)

<img src="../pictures/account-and-notifications/my-sidebar-failed-01-computer.png" alt="Today: it could not load and nothing says so">

**When it works** (computer)

<img src="../pictures/account-and-notifications/my-sidebar-failed-02-computer.png" alt="When it works">

<sub>[Rules and Figma links](../sections/account-and-notifications/my-sidebar-failed.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=My%20Sidebar%20could%20not%20load&part=ICE-01.18.26%20My%20Sidebar%20could%20not%20load)</sub>

## Small details on a page

One button, chip, row or label on a page that is already designed.

### 12. Extra rows in the account menu

**🟠 Not from Figma: our own design**

Three rows we added to the account menu: Support requests, Support desk and Enter an organisation. Everyone sees Support requests. Only an ICE operator (the account of ICE's own staff) sees the other two.

- Menu for a normal person: with "Support requests"
- Menu for an ICE operator: with "Support desk" and "Enter an organisation" too
- Enter an organisation page: the form
- Enter an organisation page: the calm message for anyone who is not an ICE operator

**Account menu of an ICE operator, with both support rows** (computer)

<img src="../pictures/account-and-notifications/sidebar-extra-rows-01-computer.png" alt="Account menu of an ICE operator, with both support rows">

**Account menu of a normal person, with Support requests** (computer)

<img src="../pictures/account-and-notifications/sidebar-extra-rows-02-computer.png" alt="Account menu of a normal person, with Support requests">

<sub>[Rules and Figma links](../sections/account-and-notifications/sidebar-extra-rows.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Extra%20rows%20in%20the%20account%20menu&part=ICE-01.18.01%20Extra%20rows%20in%20the%20account%20menu)</sub>

### 13. Refresh buttons in the page headers

**🟠 Not from Figma: our own design**

Security, Billings and Plans, Connections, Support requests and Support desk each have a Refresh button beside the page title. Figma has no such button.

- If it stays: page header with "Refresh", on a computer
- If it stays: "Refresh" turning while the page is read again
- If it stays: page header with "Refresh", on a phone

**We ask you:**

- Keep the Refresh button or remove it? Keeping it means one more button in five headers. Removing it means people reload the page themselves.

**Connections with Refresh at the top right** (computer)

<img src="../pictures/account-and-notifications/header-refresh-buttons-01-computer.png" alt="Connections with Refresh at the top right">

**Support requests with Refresh** (computer)

<img src="../pictures/account-and-notifications/header-refresh-buttons-02-computer.png" alt="Support requests with Refresh">

**On a phone Refresh takes the full width** (phone)

<img src="../pictures/account-and-notifications/header-refresh-buttons-03-phone.png" alt="On a phone Refresh takes the full width" width="300">

<sub>[Rules and Figma links](../sections/account-and-notifications/header-refresh-buttons.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Refresh%20buttons%20in%20the%20page%20headers&part=ICE-01.18.02%20Refresh%20buttons%20in%20the%20page%20headers)</sub>

### 14. Time zone in Account Settings

**🟠 Not from Figma: our own design**

A person picks their time zone here. It is a list like Language, on its own row under Post code and Language.

- Row "Time Zone" closed
- List open on a computer
- List open with a search
- List open on a phone

**The row in Account Settings** (computer)

<img src="../pictures/account-and-notifications/time-zone-01-computer.png" alt="The row in Account Settings">

**The list open** (computer)

<img src="../pictures/account-and-notifications/time-zone-02-computer.png" alt="The list open">

**Account Settings on a phone** (phone)

<img src="../pictures/account-and-notifications/time-zone-03-phone.png" alt="Account Settings on a phone" width="300">

**The list open on a phone** (phone)

<img src="../pictures/account-and-notifications/time-zone-04-phone.png" alt="The list open on a phone" width="300">

<sub>[Rules and Figma links](../sections/account-and-notifications/time-zone.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Time%20zone%20in%20Account%20Settings&part=ICE-01.18.05%20Time%20zone%20in%20Account%20Settings)</sub>

### 15. Notifications tab: the Mute row

**🟡 Partly from Figma: the states listed here are ours**

One switch that quiets everything. The text is "Mute Notifications: No pop-ups, sounds or badges. You still see every notice in the bell."

- Mute off: "Mute Notifications", "No pop-ups, sounds or badges. You still see every notice in the bell."
- Mute on
- The row on a phone, with full button texts

**We ask you:**

- Where does Mute sit: on this tab, in the bell's header next to Mark as read, or both? Today it is a row on this tab.

**Notifications tab with the Mute row** (computer)

<img src="../pictures/account-and-notifications/notifications-mute-01-computer.png" alt="Notifications tab with the Mute row">

**On a phone; button texts are cut** (phone)

<img src="../pictures/account-and-notifications/notifications-mute-02-phone.png" alt="On a phone; button texts are cut" width="300">

<sub>[Rules and Figma links](../sections/account-and-notifications/notifications-mute.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Notifications%20tab%3A%20the%20Mute%20row&part=ICE-01.18.13%20Notifications%20tab%3A%20the%20Mute%20row)</sub>

### 16. Mini sidebar: a member type you do not have

**🟠 Not from Figma: our own design**

The Member button in the mini sidebar opens a small menu with the member types: Nomad (a person with no organisation), Staff and Sponsored. Types the person does not have are grey.

- Menu with one type held and two grey
- The short hint on a grey type

**We ask you:**

- Figma has two versions of the Member menu. Which one is current?

**Menu of a staff member** (computer)

<img src="../pictures/account-and-notifications/member-type-not-held-01-computer.png" alt="Menu of a staff member">

**Menu of a Nomad** (computer)

<img src="../pictures/account-and-notifications/member-type-not-held-02-computer.png" alt="Menu of a Nomad">

<sub>[Rules and Figma links](../sections/account-and-notifications/member-type-not-held.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Mini%20sidebar%3A%20a%20member%20type%20you%20do%20not%20have&part=ICE-01.18.25%20Mini%20sidebar%3A%20a%20member%20type%20you%20do%20not%20have)</sub>

### 17. My Memberships without School

**🟡 Partly from Figma: the states listed here are ours**

Figma shows three cards: Innovation, School and Nomad (a person with no organisation). School is hidden at launch, so the row needs a look without it.

- Row with two cards: Innovation and Nomad
- Each of the two cards chosen
- The row on a phone

**Today, with School still there** (phone)

<img src="../pictures/account-and-notifications/memberships-without-school-01-phone.png" alt="Today, with School still there" width="300">

<sub>[Rules and Figma links](../sections/account-and-notifications/memberships-without-school.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=My%20Memberships%20without%20School&part=ICE-01.45.04%20My%20Memberships%20without%20School)</sub>

### 18. Bell: which version is current

**🟡 Partly from Figma: the states listed here are ours**

Figma has more than one version of the notification list that opens from the bell. We need to know which one to follow.

- Mark one version as current

**We ask you:**

- Is version 1 or version 2 current? Version 1 means no change. Version 2 may be newer, and moves Delete and Mute.

**The bell and its panel as they are built today, on a normal day.** (computer)

<img src="../pictures/account-and-notifications/bell-which-version-01-computer.png" alt="The bell and its panel as they are built today, on a normal day.">

<sub>[Rules and Figma links](../sections/account-and-notifications/bell-which-version.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Bell%3A%20which%20version%20is%20current&part=ICE-01.08%20Bell%3A%20which%20version%20is%20current)</sub>

### 19. Phone number: the country code list

**🟡 Partly from Figma: the states listed here are ours**

The list of country codes in the phone field. Near the bottom of the screen it opens upward. Figma has only the closed field.

- List open downward
- List open upward
- List with a search
- Hint under the field: "International format: choose the country code, then type the number"
- Error under the field: "Enter the number in international format, for example +44 7700 900123"
- The error on a phone

**Opens downward** (computer)

<img src="../pictures/account-and-notifications/country-code-list-01-computer.png" alt="Opens downward">

**Opens upward** (computer)

<img src="../pictures/account-and-notifications/country-code-list-02-computer.png" alt="Opens upward">

**Opens upward, in Arabic** (computer)

<img src="../pictures/account-and-notifications/country-code-list-03-computer.png" alt="Opens upward, in Arabic">

**Error under the phone field in Account Settings** (computer)

<img src="../pictures/account-and-notifications/country-code-list-04-computer.png" alt="Error under the phone field in Account Settings">

**The same error in the billing form, on a narrow phone** (phone)

<img src="../pictures/account-and-notifications/country-code-list-05-phone.png" alt="The same error in the billing form, on a narrow phone" width="300">

<sub>[Rules and Figma links](../sections/account-and-notifications/country-code-list.md) · [Answer only about this one](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Phone%20number%3A%20the%20country%20code%20list&part=ICE-01.07.46%20Phone%20number%3A%20the%20country%20code%20list)</sub>
