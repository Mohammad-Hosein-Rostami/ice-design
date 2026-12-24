# Staff dashboard: arriving, and when the role has ended

[All sections](../../README.md) › [ICE staff dashboard](README.md)

**🟠 Not from Figma: planned by us**

**Please check and approve** · Not built yet · Needed for launch

A staff member signs in and lands on their own dashboard. If the authenticator app is missing, or the role has ended, a page says so and shows the next step.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%20dashboard%3A%20arriving%2C%20and%20when%20the%20role%20has%20ended&part=ICE-01.106%20Staff%20dashboard%3A%20arriving%2C%20and%20when%20the%20role%20has%20ended)

> For your information: we design this ourselves. No drawing needed; tell us if something looks wrong. Decided: the authenticator app is a must for all staff. Waits for the product owner: whether one account may be both staff and customer. The "Where do you want to go?" page may not be needed.

## Screens and states to draw

- After sign-in: loading, then the person's own dashboard
- Only if one account may be both staff and customer: "Where do you want to go?" with "Staff dashboard" and the person's organisations
- The role ended while a page was open: "Your staff role has ended. You can still use ICE as a normal member." with "Go to ICE"
- Signed out: "Please sign in again"
- The authenticator app is not set up: "Set up your authenticator app first. The staff pages open only with it.", button "Set up the app"
- The app is set up, but this sign-in was made without it: "Your app is ready. Sign in again with it to open the staff pages.", button "Sign out and sign in again"
- ICE could not check the app: the reason, with "Try again"
- Warning two minutes before a quiet sign-out: the same window as for an Admin Controller

## Rules the design must follow

- Staff go straight to their dashboard. They never see the profile picker or an organisation first.
- Planned: a staff account is separate from a customer account, so the "Where do you want to go?" page is not needed.
- Planned: the set-up steps are the same windows as in Account Settings, Security. There is no "later" button.
- Planned: when a role ends, everything on the screen goes away at once.
- Nobody can give themselves a staff role.
- Planned: staff are warned after 13 quiet minutes and signed out after 15.
- After signing in again, the staff page the person wanted opens.
- If the app is turned off while staff pages are open, their content is replaced by the message at once.
- The entry "ICE staff" stays in the user menu in both states.

## Nearest frames in Figma (not this part itself)

- [Nearest frame: account side menu. The set-up windows belong to its Security page](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=6990-256468)

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.106, ICE-01.106.06</sub>
