# Bell: loading, empty, could not load and more

[All sections](../../README.md) › [Account settings, bell and mini sidebar](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

The states of the notification list that opens from the bell. Figma draws only the full list.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Bell%3A%20loading%2C%20empty%2C%20could%20not%20load%20and%20more&part=ICE-01.18.23%20Bell%3A%20loading%2C%20empty%2C%20could%20not%20load%20and%20more)

> Try again and the always-there See all are planned, not built yet. The product owner chose this on purpose: the chip stays at 0, View Invitation points to the email, and the tabs show only the person's own ecosystems. Our choice so far: no tabs with one ecosystem, and the name of the organisation only for people in several. Built today: the bell always shows four tabs: "All", "Innovation", "School" and "Health".

## Screens and states to draw

- Loading: grey rows
- No notifications: "There isn't any data to show"
- Could not load: "Something went wrong. Please try again later." with the button "Try again"
- More at the end of the list: the button "Load More"
- More could not load, with the rows still there
- The chip "[n] New", also with "0 New"
- Hints on the buttons: "Delete Notification", "Mark All As Read", "Mark All As Unread", "Mute Notifications", "Unmute Notifications"
- After "View Invitation", a toast: "Check your email to view and accept the invitation."
- The link "See all"
- List without tabs

## Rules the design must follow

- Tabs are All plus only the ecosystems the person belongs to (Innovation, School and so on).
- There is no Health tab.
- If loading more fails, the rows already on the screen stay.
- See all is always there, also when the list is empty or could not load.
- The New chip always shows, also at 0.
- View Invitation only marks the row as read and points to the email; the person accepts in the email.
- Uses the shared look of the section Shared pieces.

## Questions for you

- With only one ecosystem, should the tabs disappear? We plan to hide them.
- Should a row name the organisation? We plan to show it only for people in several organisations.

## In Figma

- [Bell, the version we follow](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=43127-550183)
- [Bell, another version](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=43130-550254)
- [Bell, another version](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=43143-596530)
- [The look of a toast (other words)](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=34990-444010)

## What it looks like today

**The notification panel while it loads.** (computer)

<img src="../../pictures/account-and-notifications/bell-states-01-computer.png" alt="The notification panel while it loads.">

**The notification panel with nothing in it.** (computer)

<img src="../../pictures/account-and-notifications/bell-states-02-computer.png" alt="The notification panel with nothing in it.">

**The notification panel when the list could not load.** (computer)

<img src="../../pictures/account-and-notifications/bell-states-03-computer.png" alt="The notification panel when the list could not load.">

**After "View Invitation", a message sends the person to their email.** (computer)

<img src="../../pictures/account-and-notifications/bell-states-04-computer.png" alt="After 'View Invitation', a message sends the person to their email.">

---
<sub>Our list number: ICE-01.18.23</sub>
