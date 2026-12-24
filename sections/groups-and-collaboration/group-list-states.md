# Groups: loading, more groups and the marks on a card

[All sections](../../README.md) › [Groups, Management Info and Collaboration shell](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

A Collab Group is a group of ICE users who work together. These are the states of the group pages while they load, and when more groups cannot load at the end of a list. Each group card also has a small mark that says if the group is open, closed or hidden.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Groups%3A%20loading%2C%20more%20groups%20and%20the%20marks%20on%20a%20card&part=ICE-01.57.29%20Groups%3A%20loading%2C%20more%20groups%20and%20the%20marks%20on%20a%20card)

> Correction: Figma does draw the mark for a hidden group. It is the small ghost on the card "Nanomedicine Lab" in the frame "My Groups, second frame". Only the three help texts are ours. Loading and refreshing are built. When more groups cannot load, the error takes the place of the groups already on the page today. The groups must stay, with the message under them; that is not built yet.

Small: loading, empty and could not load. It is also on the [quick check page](../../quick-check/groups-and-collaboration.md) of this section.

## Texts and states to check

- List loading: grey card shapes
- List refreshing: a spinner over the old groups, which stay
- More groups loading: a spinner in the last card of the list
- More groups could not load, with "Try again"
- The page of one group while it loads: a grey block
- The member list of a group while it loads: grey rows
- "Choose members" in the new-group panel while it loads: grey rows
- The three marks on a card with their help text when the mouse is over them: "Open Group", "Closed Group", "Hidden Group"
- The first load failed: the message with "Try again" in place of the list; the page header, tabs, search and filters stay
- Too many tries while more groups load: the groups stay and "Try again" is grey until the wait ends
- New Requests, when only the person's own groups could not load: the requests stay, the group filter and "Create New Group" are grey, and one message with "Try again" shows
- My Group Holder, another tab is chosen: grey cards, never the groups of the tab before
- Announcements: more could not load; the loaded ones stay, with the message and "Try again" under them
- Shared Media: more files could not load; the loaded ones stay, with the message and "Try again" under them
- Members tab and "Choose members": some of the people could not load; the ones already there stay, with the message and "Try again" under them
- All of these on a phone

## Rules the design must follow

- When more groups cannot load, the groups on the page stay and a message with Try again shows under them.
- While a search runs, the groups already on the page stay under a spinner.
- The same message works in every group list: all groups, my groups, new requests, the group card holder and invitations.
- Only the members of a hidden group can see it.
- Uses the shared look of the section Shared pieces.
- Announcements, Shared Media, the Members tab and "Choose members" follow the same rule as the group lists: what is loaded stays.
- When ICE refreshes a page by itself and that fails, nothing changes on the screen and no message shows.
- When the person may no longer see the group, or the group is gone, the message takes the place of the page.
- One problem shows one message, not two.
- A request the person answered or cancelled leaves the list at once. The rest of the list stays.
- After another kind of file is chosen in Shared Media, the files of the kind before do not show.

## Nearest frames in Figma (not this part itself)

- [Collaboration Groups, nearest frame](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=23162-427140)
- [My Groups](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=23162-427144)
- [My Groups, second frame, with the hidden mark (a small ghost) on "Nanomedicine Lab"](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=23177-455916)
- [The marks on a card: locked, unlocked and hidden](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=23101-420387)

## What it looks like today

**All groups are loading, with grey card shapes.** (computer)

<img src="../../pictures/groups-and-collaboration/group-list-states-01-computer.png" alt="All groups are loading, with grey card shapes.">

**The page of one group is loading, with grey shapes.** (computer)

<img src="../../pictures/groups-and-collaboration/group-list-states-02-computer.png" alt="The page of one group is loading, with grey shapes.">

**The people to choose for a new group are loading, with grey rows.** (computer)

<img src="../../pictures/groups-and-collaboration/group-list-states-03-computer.png" alt="The people to choose for a new group are loading, with grey rows.">

**The marks on the cards, with the help text "Closed Group" under the mouse.** (computer)

<img src="../../pictures/groups-and-collaboration/group-list-states-04-computer.png" alt="The marks on the cards, with the help text 'Closed Group' under the mouse.">

---
<sub>Our list number: ICE-01.57.29, ICE-01.57.08, ICE-01.57.08.03, ICE-01.57.08.05, ICE-01.57.08.06, ICE-01.57.08.09, ICE-01.57.06.02, ICE-01.57.06.03</sub>
