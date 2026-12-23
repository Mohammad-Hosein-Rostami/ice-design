# Storage page, with storage per member

[All sections](../../README.md) › [ICE Cloud, Nomad, School and Time Table](README.md)

**Please redesign** · Built with our own simple design · Needed for launch

ICE Cloud is where people keep and share files. The Storage page shows how much space files take. Each person sees their own storage; an admin also sees the whole organisation below it, member by member.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Storage%20page%2C%20with%20storage%20per%20member&part=ICE-01.19.01.07%20Storage%20page%2C%20with%20storage%20per%20member)

> The product owner chose this on purpose: each person sees their own use, and an admin also sees the total. The admin page is built. The page for every person is agreed but not built yet; today only admins can open Storage. Open for the product owner: is there one limit for the whole organisation only, or may an admin also give a member their own limit? The redraw can come after launch.

## Screens and states to draw

- Storage page for an ordinary person: "[size] of [size] used", or "[size] used" when there is no limit
- A line under the cards that says what else counts: the trash, older versions and files in Organisation. No words yet
- Storage page for an admin, with the organisation part below: "Where your organisation's ICE Cloud storage goes. Each copy and each version counts in full, as the storage limit counts them."
- Three cards of the organisation part: "Files", "In the trash" and "Older versions", each with "[number] items"
- List "Members by storage used" with "Name", "Used", "Limit" and "No limit"
- A member who has no name: "A member without a name"
- Nobody has files yet: "No one has stored files yet"
- Give one member their own limit
- Line for damaged files, for an admin. The words are in the part "A damaged file"
- One part could not load while the rest still shows, with "Try again"
- The page on a phone

## Rules the design must follow

- Everyone sees their own storage first.
- Only an admin sees the organisation part.
- ICE sets one limit for the organisation, and an admin can give a member their own limit.
- When there is a limit, the text reads "X of Y"; when there is none, it reads "X used".
- Four cards split the space: Images, Videos, Documents and Others.
- When one part fails, it shows Try again and the other parts stay.
- Uses the shared look of the section Shared pieces.

## In Figma

- [Storage page](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2645-91479)
- [Nearest frame: second storage frame. The list per member has no frame](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2659-98669)

*Built. The picture is still to come.*

---
<sub>Our list number: ICE-01.19.01.07, ICE-01.11.01</sub>
