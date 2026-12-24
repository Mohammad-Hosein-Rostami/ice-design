# Staff: small help actions for a person

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**🟠 Not from Figma: planned by us**

**Please check and approve** · Not built yet · Needed for launch

Four actions on a person's page for the ICE operator (a member of ICE's own staff): send an invitation again, send a password-reset email, let someone try to sign in again, and restore a deleted account.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%3A%20small%20help%20actions%20for%20a%20person&part=ICE-01.106%20Staff%3A%20small%20help%20actions%20for%20a%20person)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. Waits for the product owner: whether restoring an account belongs on this page. The unlock button may not be needed, because the pause ends by itself after a while.

## Screens and states to draw

- Confirm: "Send the invitation to [email] again?"
- Toast: "Invitation sent again"
- Error: "It was already accepted"
- Error: "It was taken back by the organisation"
- Error: "Wait [seconds] seconds before sending again"
- Confirm "Send a password-reset email to [email]?": "Only the person sees the link. You never see or choose a password."
- Toast: "Password-reset email sent"
- Error: "This person signs in through another service, so ICE has no password for them"
- Label on the person's page: "Sign-in paused until [time]"
- Confirm: "Let [name] try again now?"
- Toast: "[name] can sign in again"
- Label on the person's page: "Deleted. Erased for good on [date]"
- Confirm "Restore [name]'s account?" with the ticket
- Toast: "The account is open again"
- Error: "It was already erased"
- The windows on a phone

## Rules the design must follow

- Only ICE operators can use these actions.
- Planned: staff cannot change the email or the role in an invitation.
- Staff never see or set a password.
- Unlocking changes neither the password nor the two-step sign-in.
- The password-reset email is the one that exists today.
- Customers are told today that ICE can restore a deleted account within 30 days.
- Planned: the restore action is here. The person asks from their sign-in email and gets an email when the account is back.

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.106</sub>
