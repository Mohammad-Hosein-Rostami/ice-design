# Admin: members list and its actions

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**🟠 Not from Figma: planned by us**

**Please choose** · Waits for a decision · Needed for launch

The page where an Admin Controller (a person who runs the organisation in ICE) sees everyone in the organisation, and can suspend, bring back or remove a person. You have drawn two of its windows, named "Deactivate" and "Activate".

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Admin%3A%20members%20list%20and%20its%20actions&part=ICE-01.22.01.06%20Admin%3A%20members%20list%20and%20its%20actions)

> The product owner chose this on purpose: the actions suspend, reinstate and remove, the reason that the person sees, and Figma's status words in place of ours. Open for the product owner: the drawn Deactivate text also promises that billing stops for this person. Is that promise true? Not certain: an older rule says this page opens only after Go Live; today it opens before, with the line above. The Invitations tab will become a page of its own: see "Admin: the Invitations page, with its groups". A link takes its place here. No picture was found.

## Screens and states to draw

- The list: title "Members", line "Everyone in your organisation, and the Invitations still open", tabs "Members" and "Invitations", field "Search by name or email"
- Status filter, open: today "All statuses", "Active", "Suspended"; the new status words below replace these
- Row menu: "Suspend" or "Reinstate", and "Remove"
- Loading: grey rows
- Empty: "There are no members yet"
- Nothing found: "No members match your search"
- Failed: the reason and "Try again"
- Line before Go Live: "You can suspend, remove and re-invite people once your organisation goes live."
- Suspend window: only the reason field and the final words are missing. Ours: "Suspend [name]?", "[name] can't enter the organisation until you reinstate them. Their Zones and roles stay.", "Cancel", "Suspend"
- Reinstate window: only the final words are missing. Ours: "Reinstate [name]?", "[name] can enter the organisation again, with the same Zones and roles.", "Cancel", "Reinstate"
- Remove window, not drawn: "Remove [name]?", "[name] leaves the organisation with their Zones, roles and controls. This can't be undone.", "Cancel", "Remove"
- The reason field in these windows: "Reason (optional)", "The member sees this reason. Up to 500 characters."
- Messages when it worked: "[name] is suspended", "[name] is reinstated", "[name] is removed"
- Refused, yourself: "You can't do this to your own membership"
- Refused, an admin: "An Admin Controller can't be suspended or removed here"
- Refused, too early: "Members can be suspended or removed only after the organisation goes live"
- Changed meanwhile: "This member is no longer active. The list is up to date now.", "This member is not suspended. The list is up to date now.", "This member is no longer in the organisation. The list is up to date now."
- Phone layout

## Rules the design must follow

- Statuses: Active, Pending, Not Invited, Disabled.
- A suspended person keeps the membership and can be brought back. Removing ends it.
- The reason is optional, and the person sees it.
- Admins cannot suspend or remove each other, or themselves.
- The HR and Administration roles can only read.
- A suspended person can still sign in to ICE and use other organisations.
- Suspend, reinstate and remove work only after Go Live.
- It must work in a phone browser down to 360 px wide.
- English only at launch.

## Questions for you

- Keep our members list, or rebuild it like the Figma page (count cards Total, Staff, Sponsored; columns Name, Email, Type, Privilege, Status)? Keeping ours means drawing it in Figma; rebuilding means we follow the frame and only suspend and bring back need drawing.
- Your two windows say "Deactivate" and "Activate", and their grey text is marked "(Change It)". Which words are final: yours, or our "Suspend" and "Reinstate"? The same words then go in the menu, the messages and the notices.

## Nearest frames in Figma (not this part itself)

- [Members page](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8873-188476)
- [Deactivate User Profile: the suspend window, drawn; its text is marked "(Change It)"](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9472-20283)
- [Activate User Profile: the bring-back window, drawn; its text is marked "(Change It)"](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9468-274775)
- [The status names](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9566-202614)
- [The count cards and staff summary](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9453-16535)
- [To-do list for the admin pages](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9457-190635)
- [Style for the short messages: after a role change](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8934-207880)

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.22.01.06, ICE-01.60.02, ICE-01.22.01</sub>
