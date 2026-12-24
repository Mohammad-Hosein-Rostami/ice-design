# Support desk

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**🟠 Not from Figma: our own design**

**Please check and approve** · Built with our own simple design · Needed for launch

The page where ICE's own staff see everyone's requests for help, open one, answer it and close it. Today it sits in the account menu; it moves into the staff dashboard.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Support%20desk&part=ICE-01.18.22%20Support%20desk)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. The desk is built with our own simple look. Files, search, the Category filter, "Waiting since" and the three links are not built. The message for people who are not ICE staff still has an older text today.

## Screens and states to draw

- List "Support desk": filter "Status" with "Waiting for support", "Answered" and "Closed"; buttons "Refresh" and "Load more"
- List columns: "Number", "Subject", "Person", "Organisation", "Category" ("Account", "Billing", "Technical problem", "Other"), "Last update". A missing value shows a dash
- List, empty: "Nothing here"
- List, new for the dashboard: search by number or person, a filter for Category, and a column "Waiting since"
- One request: title "[number]: [subject]" and "Refresh"
- One request, card about the person: "Person", "Sign-in email", "Organisation", "Language"
- One request, new for the dashboard: three links beside the person, "Open person", "Open organisation" and "Ask for access"
- Conversation with the box "Message" and the buttons "Reply" and "Close request". Each message shows its writer; a staff member who left shows as "Former staff member"
- Confirm: "Close this request? You can't reply to it afterwards."
- Closed: "This request is closed and takes no more replies"
- Toast: "Reply sent"
- Toast: "Request closed"
- Error: "This request was not found. Refresh the list."
- Error: "This request has reached its message limit and takes no more replies"
- Error: "Support is not available right now. Try again later."
- List and conversation could not load: the reason, with "Try again"
- Loading: list and conversation
- For anyone who is not ICE staff: "This page is for ICE staff"
- Files in a request, only if they are allowed: "Attach a file", "Uploading", "Remove", "Download"
- Files, refused: "This file type is not allowed", "This file is too large", "This file was blocked because it may be harmful"
- List and conversation on a phone
- List: the new category "Report"
- One request of the category "Report": a second card "Reported person" with the name and the id with a copy button
- The same card when the person is gone: "This person's account is gone"

## Rules the design must follow

- Only the ICE operator (a member of ICE's own staff) can use it; anyone else sees a message.
- The list opens on requests that wait for support. New requests appear by themselves.
- Staff see each other's names.
- Planned: people still send support requests, and they still read "ICE Support" as the sender of a reply.
- Planned: the list scrolls sideways on a phone, as today.
- A reply that could not be sent keeps its text.
- If the person closes the request in the meantime, the confirm window closes by itself and the closed message shows.
- Planned: the three links carry the request's number along as the ticket reference.
- If files are allowed, every file is checked for viruses before staff can open it.
- Planned: a file that a person adds to a request needs no extra permission to open.
- Requests of other categories have no such card.
- The name of the reported person is never in the list or in the page title.

## Nearest frames in Figma (not this part itself)

- [Nearest frame only: Help](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=10992-342976)
- [Nearest frame only: Help](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=40325-460446)
- [Nearest frame only: common questions](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=40505-473237)

## What it looks like today

**List could not load** (computer)

<img src="../../pictures/account-and-notifications/support-desk-01-computer.png" alt="List could not load">

**A conversation, seen by ICE staff** (computer)

<img src="../../pictures/account-and-notifications/support-desk-02-computer.png" alt="A conversation, seen by ICE staff">

**List could not load, on a phone** (phone)

<img src="../../pictures/account-and-notifications/support-desk-03-phone.png" alt="List could not load, on a phone" width="300">

**List on a phone** (phone)

<img src="../../pictures/account-and-notifications/support-desk-04-phone.png" alt="List on a phone" width="300">

**A conversation on a phone** (phone)

<img src="../../pictures/account-and-notifications/support-desk-05-phone.png" alt="A conversation on a phone" width="300">

---
<sub>Our list number: ICE-01.18.22, ICE-01.63.39</sub>
