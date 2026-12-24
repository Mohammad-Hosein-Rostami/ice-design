# Admin: Security page and Activity Log

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**🟠 Not from Figma: planned by us**

**Please draw** · Not built yet · Needed for launch

Two pages for the admin after setup. Security holds the organisation's sign-in rules; the Activity Log shows who did what.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Admin%3A%20Security%20page%20and%20Activity%20Log&part=ICE-01.09.06%20Admin%3A%20Security%20page%20and%20Activity%20Log)

> The three screens behind the Security page's buttons have no frame; we make simple ones first. The words are not written yet. The product owner chose this on purpose: every security switch of the design, and the admin extras that have no frame, come before launch.

## Screens and states to draw

- Security, three cards: sign-in rules, two-step sign-in ("Always on", with the methods), and sessions
- Security: the button "Methods" opens a window with one sentence for each method and a link to the person's own security page
- Security: the button "Edit Policy" becomes "View policy" and opens the full list of rules
- Security: the button "Manage Admins" goes to the Members page. The box says who helps when no admin can sign in
- Security: loading, no access, and could not load with "Try again"
- Activity Log: loading, failed
- Activity Log: empty, and nothing found with these filters
- Activity Log: details of one event
- Activity Log: export running, ready, failed, too many events (choose a shorter time), and nothing to export
- Phone layouts

## Rules the design must follow

- Only the Admin Controller (the person who runs the organisation) sees both pages.
- Planned: the Security page only shows the rules. They are the same for every organisation, so there is nothing to switch.
- No sample numbers from the frame, such as "12 Active Terminals": ICE does not have them.
- Every switch the design shows really works, or is hidden.
- Hardware Token, Multi-Sign Approval and IP Allowlist are hidden at launch.
- Two-step sign-in is on by default for admins.
- A password has at least 12 characters.
- Admins are signed out after 15 quiet minutes.
- A trusted device skips two-step sign-in for 30 days.
- Exporting data asks for the password again.
- The log can be filtered by category and date, and exported as a CSV file. The search box and the result filter of the design come after launch: today the log keeps only changes that worked, and it cannot be searched (our plan, not confirmed yet).
- Each event is one plain sentence that names what it was about: "turned off the Content zone".
- A person who left is shown as "former member".
- On a phone each event is a card.
- It must work in a phone browser down to 360 px wide.
- English only at launch.

## Nearest frames in Figma (not this part itself)

- [Security page](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9458-206882)
- [Activity Log](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9458-207271)
- [Empty rules strip for Security](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9458-206880)
- [Empty rules strip for Activity Log](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9458-207269)
- [Map of the admin pages](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8633-183967)

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.09.06, ICE-01.09.06.02, ICE-01.09.33, ICE-01.09.06.08, ICE-01.09.33.02, ICE-01.09.33.03</sub>
