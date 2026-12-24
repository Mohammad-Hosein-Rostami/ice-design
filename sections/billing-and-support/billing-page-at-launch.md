# Billing page during the free period

[All sections](../../README.md) › [Billing, support and system emails](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please draw** · Not built yet · Needed for launch

In account settings, a person opens Billings and Plans to see their plan and how much they use. ICE is free at launch, so this version has no cards or payments and says when the free period ends.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Billing%20page%20during%20the%20free%20period&part=ICE-01.23.01%20Billing%20page%20during%20the%20free%20period)

> A billing page with plan and usage is built. The launch version, with the payment parts hidden and the notice added, is not. The product owner chose this on purpose: only plan, limits and usage at launch, no payments. Figma draws the full page with payments.

## Screens and states to draw

- Page for an admin: "Your Current Plan is [plan]", marks "Standard plan" and "Active organisation", "My usage", "Organisation usage" and the free-period notice
- Page for an ordinary member: only their own usage and the notice
- Page for someone who belongs to several organisations: one block for each
- Usage rows: "File storage", "Data contacts", "Card requests", "Call minutes", each with "[used] of [limit]"
- No limit: "Unlimited" and "No usage limits apply"
- Empty: "You are not in any organisation yet"
- One part could not load: "Usage is not available right now. Try again later." with the button "Try again"
- Loading: grey bars
- The same pages on a phone

## Rules the design must follow

- ICE is free at launch, and payments start on 15 February 2027.
- Usage is counted from the first day, with no limits during the free period.
- An admin sees the plan and the usage of the whole organisation.
- An ordinary member sees only their own usage.
- Cards, billing address and invoices stay hidden until payments start.
- The page tells people that the free period will end, and when.
- Each organisation has its own block with plan and usage.
- Uses the shared look of the section Shared pieces.

## In Figma

- [Nearest frame: Billings and Plans with payments. The free version has no frame](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=6134-293409)
- [Early concept: usage overview](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=4075-138348)

## What it looks like today

**Billing page today, for someone in several organisations. The payment parts will be hidden at launch** (computer)

<img src="../../pictures/billing-and-support/billing-page-at-launch-01-computer.png" alt="Billing page today, for someone in several organisations. The payment parts will be hidden at launch">

**The same page on a phone** (phone)

<img src="../../pictures/billing-and-support/billing-page-at-launch-02-phone.png" alt="The same page on a phone" width="300">

**Plan card for an admin, with their own usage and the organisation's usage** (computer)

<img src="../../pictures/billing-and-support/billing-page-at-launch-03-computer.png" alt="Plan card for an admin, with their own usage and the organisation's usage">

**Billing page today: plan and usage at the top, payment parts that are not ready below** (computer)

<img src="../../pictures/billing-and-support/billing-page-at-launch-04-computer.png" alt="Billing page today: plan and usage at the top, payment parts that are not ready below">

**The same page on a phone** (phone)

<img src="../../pictures/billing-and-support/billing-page-at-launch-05-phone.png" alt="The same page on a phone" width="300">

---
<sub>Our list number: ICE-01.23.01, ICE-01.18.11</sub>
