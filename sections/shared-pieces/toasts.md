# Toast: the short message at the top

[All sections](../../README.md) › [Shared pieces: one look for every small thing](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

A small box that appears for a moment and tells a person what happened: done, warning, failed or for information. One approved look here covers every screen named below. A text in [square brackets] changes, for example [name].

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Toast%3A%20the%20short%20message%20at%20the%20top&part=Toast%3A%20the%20short%20message%20at%20the%20top)

> The product owner chose this on purpose: call toasts sit under the header on a phone, starring an email shows no toast, "New In Person Meeting has been Set Successfully" keeps Figma's words, and an edited meeting says "In-person Meeting Updated". For the product owner: should short success texts replace the long ones everywhere, also where Figma has the long one? Checked on your toast sheet on 24 December: several success texts are there in other words, for example "Your Contact Card has now been Sent to 'James Baker'" where ICE says "Your Contact Card Sent to '[name]'". The question about short or long success texts decides which words stay.

## Screens and states to draw

- Information: one line and two lines, on a computer and on a phone. Success and warning are on your sheet; for an error the sheet has the look, but only the word "None!"
- Two lines on a computer (two lines on a phone are on your sheet)
- Two or three toasts at once
- A toast over an open window or side panel
- A toast with a button, for example "Undo" (a toast with the link "Privacy policy" is on your sheet)
- Texts, everywhere, saved: "Changes Saved"
- Texts, everywhere, failed: "Something went wrong. Try again."; "Action failed. Please try again."; "You don't have permission to do this"; "We can't check your access right now, so actions are paused. Try again in a moment."; "Some details are not valid. Check them and try again."; "This value is not valid. Check it and try again."; "This action is not allowed"; "Too many attempts. Try again later."; "You have reached your plan's limit for this. See Billing in your account."; "Your storage is full. Free up space or ask your admin for more."; "Usage is not available right now. Try again later."
- Texts, Account: "Profile Picture Updated"; "Profile Picture Removed"; "New code sent"; "Notifications Reset"; "Access removed"; "Device signed out"; "Other sign-ins ended: [number]"; "Password changed and other devices signed out"; "Password reset and other devices signed out"; "Two-factor authentication turned on"; "Two-factor authentication turned off"; "API key revoked"; "Email Account Added"; "Default Email Account Changed"; "Email Account Removed"; "[service] Connected"; "[service] Disconnected"; "[network] Account Linked"; "[network] Account Unlinked"; "Logout Failed"
- Texts, Billing and Support: "Payment method saved"; "Payment method deleted"; "Card updated"; "Billing address saved"; "The plan ends on [date]"; "[organisation] is now on [plan]"; "Request [number] sent"; "Reply sent"; "Request closed"
- Texts, header and side menus: "New Quick Link Added"; "Check your email to view and accept the invitation."; "Couldn't switch profile. Please try again." (planned)
- Texts, Contacts, done: "New Card Added"; "Contact Card Deleted"; "New Card Set as Your [organisation] Default Card"; "Card Request Resent"; "Card Request Cancelled"; "Shared Cards Removed"; "'[name]' Added to Your Card Holder"; "'[name]' Deleted from Your Contact Card Holder"; "Your Contact Card Sent to '[name]'"; "Business card uploaded"; "Business card added to Data Contacts"; "Contact Deleted" with "Undo"; "Contact Restored"; "Data Contacts Added"; "CSV File Uploaded"; "Company Created"; "Role Added"; "Role Deleted"; "Roles Deleted"
- Texts, Contacts, warning or failed: "'[name]' will be Notified that you Declined to Accept their Card"; "Now you need to Edit Permissions on Your other Card"; "Your Contact Card was not shared"; "Unable to share your Contact Card. Please try again."; "You have reached the resend limit for this Card Request"; "Unable to load contacts. Try again"; "Too many requests. Try again in [number] seconds"; "Fill out at least one field"
- Texts, Messages and Email: "Email sent"; "Draft saved"; "Draft discarded"; "Marked as read"; "Marked as unread"; "Flags updated"; "Moved to trash"; "Moved to inbox"; "Moved to junk"; "Permanently deleted"; "Topic Created"; "Topic Renamed"; "Topic Deleted"; "'[file]' Deleted"; "File Downloaded"
- Texts, Groups: "New Group Created & Invitations Sent"; "All Invitations Sent"; "You have Joined the Group"; "You Joined [group]"; "Request to Join [group] Sent"; "You have Re-applied"; "You Left '[group]'"; "'[group]' Deleted"; "You have Declined to Join the Group"; "New Announcement Sent"; "Announcement Edited"; "Announcement Deleted"; "Announcement Archived"; "Announcement Unarchived"; "'[name]' Added to '[group]'"; "Request of '[name]' to Join '[group]' Declined"; "Your Request Cancelled"; "Your Request Resent"; "Category Saved"; "Category Deleted"; "File Uploaded"; "Media Deleted"
- Texts, Calendar: "New In Person Meeting has been Set Successfully"; "In-person Meeting Updated"; "Event Created"; "Event Updated"; "Event Deleted"; "New Task Created"; "Task Updated"; "Task Deleted"; "New Reminder Created"; "Reminder Updated"; "Reminder Deleted"; "[meeting] Was Updated"; "[meeting] Was Cancelled"
- Texts, Calls, what happened: "Hand Raised"; "Hand Lowered"; "Reaction Sent"; "Guest Admitted"; "Guest Denied"; "All Guests Admitted"; "Invited to Call"; "Mute Request Sent"; "Unmute Request Sent"; "Unmute Allowed"; "Unmute Blocked"; "Co-Host Added"; "Co-Host Removed"; "[name] Removed"; "User Blocked"; "User Unblocked"; "Meeting Locked"; "Meeting Unlocked"; "You Are Now the Host"; "New Host Assigned"; "Microphone Switched"; "Camera Switched"; "Speaker Switched"; "Captions On"; "Captions Off"; "Recording Saved"; "Recording Deleted"; "Call Continued In Another Tab"
- Texts, Calls, failed or warning: "Call Not Found"; "Call Already Ended"; "Could Not Connect to Call"; "Unable to join the call. Please try again."; "Screen Sharing Access Denied"; "Someone Else is Already Sharing"; "Screen Sharing Stopped Because Nothing Was Updating"; "Microphone is in use by another app. Close it and try again."; "Camera is in use by another app. Close it and try again."; "Microphone Disconnected"; "You are talking while muted"; "Noisy Microphone Detected"; "Recording Failed to Start"; "Could Not Start Captions"; "That contact is busy on another call"
- Texts, Setup and admin pages, done (as they are today): "Edits have been Saved Successfully"; "Role has been Added to the List Successfully"; "Role has been Deleted Successfully"; "Completed CSV has been Uploaded Successfully"; "CSV Template has been Downloaded Successfully"; "Member has been Deleted Successfully"; "[zone] Set Up Process has been Completed Successfully"; "Zone Controller has been Assigned Successfully"; "Staff Member Added"; "Invitations Saved"; "Logo Uploaded"; "Logo Removed"; "[name] is suspended"; "[name] is reinstated"; "[name] is removed"; "The invitation to [email] is sent again"; "The invitation to [email] is cancelled"
- Texts, Setup and admin pages, warning or failed: "Saving your changes. Try again in a moment."; "We could not save your progress. Try again."; "[zone] cannot be finished yet. Assign a controller to the zone and to every enabled module first."; "This Zone is mandatory and cannot be removed"; "Role could not be Added. Try again."; "Staff Member could not be Added. Try again."; "This member is no longer active. The list is up to date now."; "This invitation was just sent. You can resend it in [number] seconds."

## Rules the design must follow

- Where it sits today: top centre, 118 px from the top of the page. On a phone, call toasts sit right under the header.
- How long it stays today: 5 seconds. There is no close button.
- More than one at a time: the newest goes below the others, 56 px apart.
- From the Figma sheet, computer: as wide as its text, 46 px high, text 14 px. Phone: about 307 px wide, 44 px high for one line and 64 px for two, text 12 px.
- From the Figma sheet, both: corners 6 px, icon 20 px on the left, text #424242. Success is #F4FBF6 with a green #28A745 tick; warning is #FEF8F2 with an orange "!".
- The sheet does not say where a toast sits, how long it stays, or how an information toast looks. Today information uses the orange warning look.
- Green is for done. Orange is for something declined, cancelled or not sent.
- A toast of one sentence has no full stop.
- Drawn on the sheet: messages about contact cards, business cards, Data Contacts, email, groups, chats, copied text, calls, recording, screen sharing, new meetings, Quick Links and My Sidebar.
- Your notes on the sheet: no toast on a phone for a starred item, a new Quick List or My Sidebar, and none on the web for copied text. Recording and screen sharing may become alerts.
- Starring an email shows no toast.
- An error about one field stays under that field. An error in an open window stays in the window.
- "Too many attempts" has a part of its own in the portal section: "Too many tries" message.
- It must work in a phone browser down to 360 px wide.

## Questions for you

- How should an information toast look? The sheet has none.
- Success texts: short ("Changes Saved") or long ("Edits have been Saved Successfully")? Your rule from August was short, but the sheet and the setup pages still use long ones. One style would make all of ICE read the same.
- Is 5 seconds right for every toast, or should errors stay longer or have a close button?
- Should recording and screen sharing messages become alerts, as your note on the sheet suggests? If yes, please draw the alert.
- Beside each toast on the sheet stands a green tick, a red cross or a black question mark. What do they mean? A: tick = approved, cross = do not use, question mark = not decided. Then we leave out those with a cross and ask you about those with a question mark. B: something else, please say what.
- Every red toast on the sheet says only "None!". Are our error texts in the list above right, or do you want other words?

## In Figma

- [Toast sheet, with a Mobile and a Desktop column](https://www.figma.com/design/RfUt2E2bkp0b6T3lcjQcrd/?node-id=21819-149696)
- [A success toast in Collaboration](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=34990-444010)
- ["Contact Deleted" with "Undo"](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=3391-181871)
- [Short notices drawn for the phone and not used on the web](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=39250-447319)
- [Toasts of Quick Links](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4-37359)
- [Toast after setting an in-person meeting](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=1105-108107)

## What it looks like today

**Error toast on a computer** (computer)

<img src="../../pictures/shared-pieces/toasts-01-computer.png" alt="Error toast on a computer">

**Error toast on a phone** (phone)

<img src="../../pictures/shared-pieces/toasts-02-phone.png" alt="Error toast on a phone" width="300">

**Success toast over a panel** (computer)

<img src="../../pictures/shared-pieces/toasts-03-computer.png" alt="Success toast over a panel">

**Two-line error toast above an open window** (computer)

<img src="../../pictures/shared-pieces/toasts-04-computer.png" alt="Two-line error toast above an open window">

**Long error toast on a phone, over an open window** (phone)

<img src="../../pictures/shared-pieces/toasts-05-phone.png" alt="Long error toast on a phone, over an open window" width="300">

