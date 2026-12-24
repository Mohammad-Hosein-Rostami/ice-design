# Staff: closed accounts, and opening one again

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**🟠 Not from Figma: planned by us**

**Please check and approve** · Not built yet · Needed for launch

A person who deleted their ICE account can still ask to have it back for 30 days. Here an ICE operator sees the accounts that wait to be erased and opens one again when the person asks.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%3A%20closed%20accounts%2C%20and%20opening%20one%20again&part=ICE-01.63.37%20Staff%3A%20closed%20accounts%2C%20and%20opening%20one%20again)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. No frame exists. The email that tells the person their account is back has its own part in the section about emails.

## Screens and states to draw

- Page "Closed accounts" in the staff menu: a table with "User id", "Person id", "Closed on", "Erased on" and "Days left", the soonest on top
- "Days left" on the last day: "today"
- A copy button beside each id
- Line above the table: the list holds no names; an account is found by its email in the window
- Button "Restore an account" above the table, and on each row with the id filled in
- Window: "Email address or User id", the ticket reference, and the box "I checked that the request came from this account's own email address." The button is off without the box; then the password check
- After it: "The account is open again. The person can sign in with their old password."
- Error: there is no such account
- Error: the account is not closed, or is already open again
- Error: the erasing has begun
- Error: it was already erased
- Error: another sign-in of the same person is being erased
- The answer got lost: "We do not know if it worked", and the list is read again
- Empty: "No closed accounts are waiting."
- Very many: "Only the first 1000 are shown"
- Loading, and could not load with "Try again"
- The list and the window on a phone

## Rules the design must follow

- Only ICE operators can open this page.
- A closed account is erased after 30 days. After that nobody can bring it back.
- Each error has its own words, and what was typed stays.
- Dates are in the operator's own time zone, and the zone is named.
- The support desk has no shortcut to this page.
- Every change is recorded in the staff log.
- Planned: every change asks for a ticket reference, then for the password and the code from the authenticator app.

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.63.37</sub>
