# Staff: help someone who cannot sign in

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**🟠 Not from Figma: planned by us**

**Please check and approve** · Not built yet · Needed for launch

The ICE operator (a member of ICE's own staff) uses this when a person has lost the phone with their sign-in codes or can no longer open their email. After an identity check, the operator resets the second sign-in step or changes the sign-in email.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%3A%20help%20someone%20who%20cannot%20sign%20in&part=ICE-01.106.07.04%20Staff%3A%20help%20someone%20who%20cannot%20sign%20in)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. The support desk for answering requests is built. The reset tool is not. The authenticator app is hidden for now, so everything here about a lost phone and "Reset two-step sign-in" is not needed now. The help for a lost mailbox stays.

## Screens and states to draw

- "People" in the menu of the ICE operator's own space
- Find one person: one field, the exact email or the person's id. Below it, the resets that wait, with "Runs on" and "Stop"
- The person's page: name, email, phone, last sign-in, two-step sign-in on or off, organisations
- Two actions: "Reset two-step sign-in" and "Change the sign-in email"
- The window, step 1: check the person
- The window, step 2: ticket reference and what will happen, with the date
- A reset that waits, with its date and "Stop the reset"
- Nobody found, and no actions allowed
- The page on a phone
- Step 1, a member of an organisation: "Which Admin Controller confirmed this person?" with a list
- Step 1, a Nomad with a lost phone: "Send a code to the sign-in email", a field for the code the person reads out, and the box "I checked this person myself". Without the box the next step stays closed
- Step 1, a Nomad with a lost mailbox: a code from their own app, or "I checked this person in another way"
- Step 1, changing the email: the new address and the code sent to it come first
- Step 2: who gets an email, that the person is signed out everywhere, and "This happens now" or "This happens on [date] unless the person signs in before"
- Step 3: done, or the date it will run
- Wrong or old code; "Send again" with a countdown
- The new address is already taken: the error stands at its field

## Rules the design must follow

- Only ICE operators can open this tool.
- Nothing changes before the check of the person is finished.
- For a member of an organisation, an Admin Controller (the person who runs an organisation in ICE) tells the operator that the request is real. The operator picks who confirmed. Nothing waits then.
- For a Nomad (a person with no organisation) with a lost phone: a code to their sign-in email, the operator's own check, then 72 hours.
- For a Nomad with a lost mailbox: a code from their sign-in app, or the operator's own check and 7 days.
- A new sign-in email is always proven first with a code sent to it.
- The operator gives a ticket reference (the number of the support request) for every action, and every action is recorded.
- English only at launch.
- Only the check that fits this person is shown.
- The password window opens over this window at the first step that needs it, and again after 5 minutes. Everything typed stays.
- Dates are in the operator's own time zone, and the zone is named.
- If the answer got lost on the way, the page shows the waiting reset. It never starts a second one.

## Nearest frames in Figma (not this part itself)

- [Nearest frame: Help page](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=10992-342976)
- [Nearest frame: Help page, second frame](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=40325-460446)
- [Nearest frame: questions and answers page](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=40505-473237)

## What it looks like

**The support desk today, when it cannot load. The reset tool is not in it yet** (computer)

<img src="../../pictures/billing-and-support/support-reset-tool-01-computer.png" alt="The support desk today, when it cannot load. The reset tool is not in it yet">

**The support desk today with a list of requests from made-up test people** (phone)

<img src="../../pictures/billing-and-support/support-reset-tool-02-phone.png" alt="The support desk today with a list of requests from made-up test people" width="300">

**One support request today, from a made-up test person** (phone)

<img src="../../pictures/billing-and-support/support-reset-tool-03-phone.png" alt="One support request today, from a made-up test person" width="300">

---
<sub>Our list number: ICE-01.106.07.04, ICE-01.106.07.08</sub>
