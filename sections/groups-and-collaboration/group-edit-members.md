# Groups: members in the edit panel

[All sections](../../README.md) › [Groups, Management Info and Collaboration shell](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

A Collab Group is a group of ICE users who work together. In the edit panel, "Add/Remove Members" lets people who manage the group add and remove members. The owner can also make a member an admin.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Groups%3A%20members%20in%20the%20edit%20panel&part=ICE-01.57.03%20Groups%3A%20members%20in%20the%20edit%20panel)

> The product owner said yes to these rules about who can do what. "Set as admin" is drawn but does not work yet. Decided: only the owner makes admins.

## Screens and states to draw

- "Add/Remove Members" with the line "Select below to Add or remove Members Within the group"
- The menu of a member: "Set as admin" and remove
- The question before a member is removed. Not built: today the member goes at once
- Some members could not be removed: a message names them and says that the rest is saved. Not built
- Short messages (toasts) for removed, made admin and no longer admin. No words yet
- The same on a phone
- The menu of an admin says "Remove as admin"
- In every list of members: the owner's row says "Owner", the row of each admin says "Admin"
- New-group panel: a chosen person marked "Admin" before the invitation goes out
- "Add Members" panel: the menu on a ticked person; taking the tick away also takes the mark "Admin" away
- Edit panel: a person who is added but not saved yet, marked "Admin"
- What an admin of the group sees: no admin lines in the menus, and no "Remove" on another admin
- A person who is only invited: no admin line in the menu
- Making or removing an admin failed: the row goes back to what it was, with a message
- The new picture could not be saved: the message says this too, and the picture stays chosen for another try

## Rules the design must follow

- The owner and the admins can rename the group, add members and remove members.
- Uses the shared look of the section Shared pieces.
- Only the owner can make a member an admin or take the role away.
- Planned: two different words, "Owner" and "Admin". Figma shows "Admin" for the owner.
- Planned: for a member the change is saved at once, not with "Save". For a person who is not saved yet, it goes with "Save".
- When some members could not be removed, the edit panel stays open. Typed text, a new picture and newly added people stay.
- The member list in the panel then shows who is really in the group.
- A person who had already left counts as removed and is not named.
- When everything worked, the usual short message shows and the panel closes.
- In the member list the button "Share" (send your card) is missing only on the owner's row, no longer on every admin's row.

## In Figma

- [Add members](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=23661-440222)
- [A member shown as admin while a group is made](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=23177-440386)
- [The window of one member](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=23656-436112)
- [Your rule for the person who makes the group](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=23239-434554)

## What it looks like today

**The menu of a member in the edit panel has only "Remove".** (computer)

<img src="../../pictures/groups-and-collaboration/group-edit-members-01-computer.png" alt="The menu of a member in the edit panel has only 'Remove'.">

**The person chooses new members for a group that exists.** (computer)

<img src="../../pictures/groups-and-collaboration/group-edit-members-02-computer.png" alt="The person chooses new members for a group that exists.">

**In a new group, the menu of a member has "Set as Admin" and "Remove".** (computer)

<img src="../../pictures/groups-and-collaboration/group-edit-members-03-computer.png" alt="In a new group, the menu of a member has 'Set as Admin' and 'Remove'.">

**The members in the edit panel on a phone.** (phone)

<img src="../../pictures/groups-and-collaboration/group-edit-members-04-phone.png" alt="The members in the edit panel on a phone." width="300">

---
<sub>Our list number: ICE-01.57.03, ICE-01.57.03.02, ICE-01.57.08.08</sub>
