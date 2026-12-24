# Contacts notifications panel

[All sections](../../README.md) › [ICE Contacts and Data Contacts](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

A panel in ICE Contacts that lists news about cards, such as a new card request or an accepted one. It opens from the Notifications button on the card requests page.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Contacts%20notifications%20panel&part=ICE-01.52.35%20Contacts%20notifications%20panel)

> Figma has no frame for this panel. The bell in the page header is another part. Built today: the panel has four kinds of line: "New Card Request", "Card Request Accepted", "Card Request Declined" and "Reciprocal Card Sharing Declined". A request sent again and a card taken back have no line of their own.

## Screens and states to draw

- Button "Notifications" with the unread number, and without one
- Panel "Contact Notifications" with new and seen lines
- Tabs "All", "Unread" and "Seen"
- One line of each kind: "New Card Request", "Card Request Accepted", "Card Request Declined", "Reciprocal Card Sharing Declined", a request sent again, a shared card taken back
- Button "Mark as Seen" on a line, and could not be marked
- Empty: "No contact notifications"
- Loading, and could not load
- "Previous" and "Next" under a long list
- After accepting a request
- The panel on a phone

## Rules the design must follow

- Opening a request marks it as seen.
- After a request is accepted, the button says "Go to Card Holder" (the cards other people shared with you).
- "Reciprocal Card Sharing Declined" means: the other person took your card but did not send theirs. Plainer words are welcome.
- The line about a card taken back names nobody.

## What it looks like today

**The contact notifications panel with new lines and lines already seen.** (computer)

<img src="../../pictures/contacts/contacts-notifications-01-computer.png" alt="The contact notifications panel with new lines and lines already seen.">

**The contact notifications panel with nothing in it.** (computer)

<img src="../../pictures/contacts/contacts-notifications-02-computer.png" alt="The contact notifications panel with nothing in it.">

**The contact notifications could not load.** (computer)

<img src="../../pictures/contacts/contacts-notifications-03-computer.png" alt="The contact notifications could not load.">

**The contact notifications panel on a phone.** (phone)

<img src="../../pictures/contacts/contacts-notifications-04-phone.png" alt="The contact notifications panel on a phone." width="300">

---
<sub>Our list number: ICE-01.52.35</sub>
