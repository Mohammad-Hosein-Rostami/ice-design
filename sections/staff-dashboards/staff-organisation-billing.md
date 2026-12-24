# Staff: billing of one organisation

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**🟠 Not from Figma: planned by us**

**Please check and approve** · Not built yet · Launch or later: not decided

A tab on the page of one organisation. An ICE operator (a member of ICE's own staff) sees the payments and invoices, makes a trial longer, gives a discount or refunds an invoice.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%3A%20billing%20of%20one%20organisation&part=ICE-01.106%20Staff%3A%20billing%20of%20one%20organisation)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. Waits for the product owner: whether ICE gives discounts at all, whether an operator may make a trial longer and by how long at most, and whether this tab must be ready at launch or when payments start. The refund page of the School area is something else.

## Screens and states to draw

- Page: "State" (Free period, Trial until, Paid, Payment failed, Blocked, Ends on), "Renews on", "Monthly or yearly", "Seats used", "Card ends in [last 4]", "Billing contacts"
- Invoices: "Number", "Date", "State", "Open"
- Actions: "Make the trial longer", "Give a discount", "Refund", "Open in Stripe"
- Trial window: "Trial ends on [date]", "New end date", "Reason" and the ticket
- Toast: "The trial now ends on [date]"
- Error: "The trial has already ended"
- Refund window "Refund invoice [number]": "All of it" or "A part" with an amount, "Reason", the ticket and the button "Refund". It repeats the organisation and the invoice
- Toast: "Refund sent. The bank needs a few days."
- Error: "More than was paid"
- Error: "Already refunded"
- Error: "Stripe could not do this"
- Discount window: "Discount", "For how long", "Reason" and the ticket
- Toast: "Discount saved"
- List "Discounts" with "End"
- No invoices, loading, and could not load
- The page on a phone

## Rules the design must follow

- Only ICE operators can open this page.
- Staff do billing work from operator accounts in this dashboard.
- Payments run through Stripe, an outside payment service.
- Only ICE staff can give a refund. A refund cannot be undone, and it always needs a reason.
- The customer gets the "refund sent" email, or the banner that the trial was made longer.
- There are no credits and no free plan.
- Planned: only the last four digits of a card show, never more.
- Planned: a discount is its own line on the customer's invoice.
- Planned: the tab stays hidden until payments start on 15 February 2027.
- Planned: every change asks for a ticket reference, then for the password and the code from the authenticator app.

## Nearest frames in Figma (not this part itself)

- [Early concept: business overview. Use the card layout only](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-136854)

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.106</sub>
