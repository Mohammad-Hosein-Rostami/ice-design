# Payment method, billing address and plan windows

[All sections](../../README.md) › [Billing, support and system emails](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · After launch

Here a customer adds or changes a card, fills in the billing address, moves to a larger or smaller plan, or cancels. It opens from the billing page once payments start.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Payment%20method%2C%20billing%20address%20and%20plan%20windows&part=ICE-01.23.02%20Payment%20method%2C%20billing%20address%20and%20plan%20windows)

> The windows are built with sample data only and are hidden at launch. Prices are not final, so use placeholder amounts. It is still open whether Stripe's own page takes the card details, so it is best to wait for that before drawing the card windows. The exact words above are the ones in the windows we built; they may change if Stripe's own page takes the card details.

## Screens and states to draw

- Payment methods: list, add, update, and none yet
- Card has expired
- Billing address and billing information, also when details are missing
- Upgrade: choose a plan, review and success
- Downgrade: review
- Cancel: confirm, and cancellation is planned for a date
- Reactivate before that date
- No seats left, with Buy more seats
- Yearly or monthly choice
- Billing details form: organisation name, address, VAT number and billing contacts
- Change between monthly and yearly
- Choose who keeps a seat when the new plan has fewer seats
- The upgrade failed
- Add a card: "Card Number", "Expiry Date" ("MM/YY"), "CVV Code", "Save card for future billing?"
- Field errors: "Enter a valid card number", "Enter a date as MM/YY that has not passed", "Enter the 3- or 4-digit code"
- No cards: "No saved payment methods yet"
- A card in the list: "Primary", "Card expires on [date]"
- Window "Edit Card", with "Set as primary card"
- Confirm: "Delete this payment method?", "[name]'s payment method is removed from your account."
- Confirm: "Cancel the subscription?", "[organisation] keeps its plan until the end of this period, then moves to its standard plan.", buttons "Keep plan" and "Cancel Subscription"
- Toast: "Payment method saved"
- Toast: "Payment method deleted"
- Toast: "Card updated"
- Toast: "Billing address saved"
- Toast: "The plan ends on [date]"
- Error: "Your payment provider declined this payment method. Try another one."
- Error: "This payment method was removed. Refresh the list."
- Error: "You can't change this organisation's plan"

## Rules the design must follow

- Payments run through Stripe, an outside payment service.
- Planned: Stripe's own page takes the card details, so ICE has fewer windows to draw.
- Planned: people pay by card, Apple Pay or Google Pay; there is no PayPal.
- A plan can be paid monthly or yearly.
- An upgrade starts at once and the customer pays only the difference.
- A downgrade starts at the next renewal.
- A cancelled plan stays active until the end of the paid period.
- Until that day the customer can reactivate it for free.
- Only ICE staff can give a refund, so there is no refund button for customers.
- When all seats are used, a new invite is stopped and ICE offers more seats.
- Organisations see prices without VAT and a separate VAT line.
- There are no credits to buy or spend.
- The card, the billing address and the invoices belong to the organisation, not to one person.
- At first only customers in the UK can buy, and they pay in pounds.
- The customer sees the exact amount before a change.
- Planned: from yearly to monthly starts at the next renewal; from monthly to yearly starts at once.
- Planned: when the smaller plan is below what the organisation uses, ICE keeps all data and only stops new items above the limit.
- Uses the shared look of the section Shared pieces.

## Questions for you

- Figma says "Billings and Plans" and "TAX ID". The usual English is "Billing and Plans" and "Tax ID". A: keep yours. B: change them everywhere, in Figma too.

## Nearest frames in Figma (not this part itself)

- [Upgrade plan and cancel subscription, copied from a template](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=6134-216630)
- [Early concept: payment methods](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-138495)
- [Early concept: update payment method](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-138023)
- [Early concept: card has expired](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-137658)
- [Early concept: no payment method](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-137288)
- [Early concept: billing information](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-138448)
- [Early concept: billing information of an organisation](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-137687)
- [Early concept: billing details are missing](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-137247)
- [Early concept: upgrade](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-138945)
- [Early concept: upgrade success](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-137515)
- [Early concept: downgrade review](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-137484)
- [Early concept: confirm cancellation](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-137460)
- [Early concept: cancellation planned for a date](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-137432)
- [Early concept: reactivate](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-137405)
- [Nearest frame for seats: subscription page of an organisation](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9703-202155)
- [Early concept: upgrade failed](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-137576)
- [The page behind these windows](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=6134-293409)
- [The look of a toast (other words)](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=34990-444010)

## What it looks like today

**Billing address form today, with test data** (computer)

<img src="../../pictures/billing-and-support/payment-and-plan-windows-01-computer.png" alt="Billing address form today, with test data">

**Billing address form today, with test data** (phone)

<img src="../../pictures/billing-and-support/payment-and-plan-windows-02-phone.png" alt="Billing address form today, with test data" width="300">

---
<sub>Our list number: ICE-01.23.02, ICE-01.11.09</sub>
