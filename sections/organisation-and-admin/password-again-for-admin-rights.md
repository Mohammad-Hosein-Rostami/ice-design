# Password again before giving admin rights or changing roles

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**🟠 Not from Figma: planned by us**

**Please draw** · Not built yet · Needed for launch

In an organisation that is live, an admin names someone to run a zone or a module, changes the email of a named admin, or changes roles or security settings. ICE asks for the password, then saves by itself.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Password%20again%20before%20giving%20admin%20rights%20or%20changing%20roles&part=ICE-01.09.32%20Password%20again%20before%20giving%20admin%20rights%20or%20changing%20roles)

> The words for this place are not written yet. The product owner chose this on purpose: the password is asked again. The authenticator app is hidden for now, so it is not offered.

## Screens and states to draw

- Window: why ICE asks, field for the password, "Cancel" and the button to go on
- After the password: the window shows where the code goes (email)
- Type the code, with "send again"
- Wrong code, and too soon to send again
- Wrong password: the message under the field
- While it checks and saves
- The same window opened from the roles, permissions, zone and Security pages
- After "Cancel": the form is as before, not saved
- Phone layout

## Rules the design must follow

- The password comes first, then always a code, as at sign-in.
- The choice of a text message stays hidden until text messages work.
- Only in an organisation that is live; before Go Live nothing is asked.
- It asks when naming a Zone or Module Controller (a person who runs one zone or one module), and when naming, correcting or resending an admin.
- It also asks for every change to roles: making, renaming and removing a role, what a role may do, and giving a member a role or taking it away.
- It asks for changes on the Security page, and before a zone is turned off.
- Taking away the right to run a zone or a module asks nothing.
- After the right password the save runs by itself; the person does not press Save again.
- It is the same window as in account settings: one look everywhere.
- It must work in a phone browser down to 360 px wide.
- English only at launch.

## Nearest frames in Figma (not this part itself)

- [Nearest frame: the Zones step, where a controller is named](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=6836-171634)

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.09.32, ICE-01.09.35</sub>
