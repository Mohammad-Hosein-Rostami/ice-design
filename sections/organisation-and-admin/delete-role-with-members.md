# Staff step: delete a role that people hold

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

In the Staff step an admin deletes a role that uploaded people already have. ICE first asks which role these people move to.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Staff%20step%3A%20delete%20a%20role%20that%20people%20hold&part=SETUP-NEW-02%20Staff%20step%3A%20delete%20a%20role%20that%20people%20hold)

> Only the part that moves people is ours. No picture was found. We could not check the newer Fix Errors pages yet; if you already drew this there, send us the link.

Small: small windows that ask something. It is also on the [quick check page](../../quick-check/organisation-and-admin.md) of this section.

## Texts and states to check

- Window for one role: "Are you sure you want to Delete this Role?", "Members hold this Role. Choose the Role they move to, then Delete."
- Window for several roles: "Are you sure you want to Delete these Roles?", "Members hold these Roles. Choose the Role they all move to, then Delete."
- Field "Move Members to", empty: "Select Role"; and the open list of roles
- Buttons "No" and "Delete"; "Delete" is off until a role is chosen
- Red, no role left: "No other Role is left for their Members to move to. Keep at least one Role."
- Red, changed meanwhile: "Someone was given this Role while it was being deleted, so nothing changed. Try again."
- Phone layout

## Rules the design must follow

- Nobody is left without a role.
- When nobody holds the role, the plain question that you drew stays.
- The Sponsored Members step has the same screens, with "Sponsored Member" in place of "Staff Member".
- It must work in a phone browser down to 360 px wide.
- English only at launch.

## Nearest frames in Figma (not this part itself)

- [The plain question, drawn, with No and Delete](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=4720-284975)
- [Newer Fix Errors pages: Select Staff Roles. Not checked yet](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10903-625626)

## What it looks like today

**People hold this role, so ICE asks which role they move to before it is deleted.** (computer)

<img src="../../pictures/organisation-and-admin/delete-role-with-members-01-computer.png" alt="People hold this role, so ICE asks which role they move to before it is deleted.">

**Two roles go at once; the open list shows the roles their people can move to.** (computer)

<img src="../../pictures/organisation-and-admin/delete-role-with-members-02-computer.png" alt="Two roles go at once; the open list shows the roles their people can move to.">

**Someone got the role while it was being deleted, so nothing changed.** (computer)

<img src="../../pictures/organisation-and-admin/delete-role-with-members-03-computer.png" alt="Someone got the role while it was being deleted, so nothing changed.">

---
<sub>Our list number: SETUP-NEW-02</sub>
