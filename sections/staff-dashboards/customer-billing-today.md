# Customer billing page: every text and state of today

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

The page Billings and Plans in Account Settings, as it is built now. This part lists each text and state, so nothing is lost. The new designs are the parts about billing in the section "Billing, support and system emails".

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Customer%20billing%20page%3A%20every%20text%20and%20state%20of%20today&part=ICE-01.11.21%20Customer%20billing%20page%3A%20every%20text%20and%20state%20of%20today)

> This is a screen for customers, so it needs your design. The new designs of these screens belong to the parts in the section "Billing, support and system emails".

## Screens and states to draw

- Page "Billings & Plans" with "Refresh": one card "Current Plan" per organisation, "Your Current Plan is [plan]", labels "Standard plan" and "Active organisation"
- On the card: "My usage" and, for an admin, "Organisation usage"; "[used] of [limit]", "Unlimited" or "No usage limits apply"; rows "File storage", "Data contacts", "Card requests", "Call minutes"
- No organisation: "You are not in any organisation yet"
- Loading, each card on its own
- One card could not load: "This part of your account is not available right now. Try again later." with "Try again"
- Empty: "No saved payment methods yet"
- Empty: "No invoices found"
- Window "Upgrade Plan": "Choose the plan for [organisation]. It changes now.", or "No other plan is available"
- Toast: "[organisation] is now on [plan]"
- Confirm "Cancel the subscription?": "[organisation] keeps its plan until the end of this period, then moves to its standard plan.", button "Keep plan". The second half of this text must change
- Toast: "The plan ends on [date]"
- "Payment Methods": "Credit/Debit/ATM Card", "Paypal account", "Card Number", "Expiry Date", "CVV Code", "Save card for future billing?"
- "My Cards": "Primary", "Card expires at [date]", "Edit Card", "Set as primary card"
- Confirm "Delete this payment method?": "[name]'s payment method is removed from your account." The word "your account" must become the organisation
- Card errors: "Enter a valid card number", "Enter a date as MM/YY that has not passed", "Enter the 3 or 4 digit code"
- Toasts: "Payment method saved", "Card updated", "Payment method deleted"
- Billing address: "Billing Email Address", "TAX ID", "VAT Number", "Zip Code" (must become "Postcode")
- Toast: "Billing address saved"
- "Invoices": "Search invoices", filter "All statuses" with "Paid", "Sent", "Draft", "Partial payment", "Past due"
- Invoice columns: number, status, "Client", "Total", "Issued Date", "Balance", "Action" with "Download invoice [number]"

## Rules the design must follow

- ICE is free at launch. The plan and usage cards are real; cards, address and invoices use sample data and are hidden until payments start.
- One card that could not load never hides the others.
- Only an admin of the organisation sees the buttons to upgrade and to cancel.
- The card, the billing address and the invoices belong to the organisation, not to one person.
- There is no free or standard plan to fall back to once payments start.
- An upgrade charges the difference at once, so the amount must show first.
- Planned: the page of Stripe, the outside payment service, takes the card, so most of the card form goes. There is no PayPal.
- Planned: the invoice list loses "Client", "Draft" and "Partial payment" and gets "Failed" and "Refunded".
- British words: Postcode, not Zip Code.

## Nearest frames in Figma (not this part itself)

- [Billings and Plans, copied from a template and marked as pending](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=6134-216630)
- [Billings and Plans with payments](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=6134-293409)
- [Early concept: upgrade](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-138945)
- [Nearest frame: list of invoices](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=12407-456697)

## What it looks like today

**Billing page today, for someone in several organisations. The payment parts could not load** (computer)

<img src="../../pictures/billing-and-support/billing-page-at-launch-01-computer.png" alt="Billing page today, for someone in several organisations. The payment parts could not load">

**The same page on a phone** (phone)

<img src="../../pictures/billing-and-support/billing-page-at-launch-02-phone.png" alt="The same page on a phone" width="300">

**Plan card for an admin, with their own usage and the organisation's usage** (computer)

<img src="../../pictures/billing-and-support/billing-page-at-launch-03-computer.png" alt="Plan card for an admin, with their own usage and the organisation's usage">

**Billing address form today, with test data** (computer)

<img src="../../pictures/billing-and-support/payment-and-plan-windows-01-computer.png" alt="Billing address form today, with test data">

---
<sub>Our list number: ICE-01.11.21, ICE-01.99.15.03</sub>
