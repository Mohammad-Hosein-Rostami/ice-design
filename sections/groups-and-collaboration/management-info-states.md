# Management Information: loading and error

[All sections](../../README.md) › [Groups, Management Info and Collaboration shell](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

Management Information (M.I.) shows counts for the organisation, such as calls and messages. These states show while the counts load, or when they fail.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Management%20Information%3A%20loading%20and%20error&part=ICE-01.49.12%20Management%20Information%3A%20loading%20and%20error)

> The rules marked Planned still wait for a final yes from the product owner.

Small: loading, empty and could not load. It is also on the [quick check page](../../quick-check/groups-and-collaboration.md) of this section.

## Texts and states to check

- Overview loading: a spinner in the place of the counts
- One count could not load: a mark in its card, and the other cards stay
- The whole page could not load: "This report is currently unavailable. Try again later" with the button "Try again"
- The same after too many tries: "Try again" is grey and waits
- A detail page (contact cards or data contacts) loading
- A detail page could not load, with "Try again"
- All of these on a phone

## Rules the design must follow

- There is no empty state. A count with nothing to show is 0.
- Planned: launch has plain counts only, with no report to download.
- Planned: the page is for Admin Controllers (they run the organisation), Zone Controllers (they each run one zone) and people whose role includes M.I.
- Uses the shared look of the section Shared pieces.

## Nearest frames in Figma (not this part itself)

- [Statistics page, nearest frame](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=13076-344527)
- [Statistics page, second frame](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=13067-340488)
- [Note: no report in phase 1](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=12404-450335)
- [Your note: M.I. has no empty state](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=39778-451736)

## What it looks like today

**The Overview waits for its counts, with grey shapes in the cards.** (computer)

<img src="../../pictures/groups-and-collaboration/management-info-states-01-computer.png" alt="The Overview waits for its counts, with grey shapes in the cards.">

**The Overview could not load, and the person can try again.** (computer)

<img src="../../pictures/groups-and-collaboration/management-info-states-02-computer.png" alt="The Overview could not load, and the person can try again.">

**After too many tries, "Try again" is grey until the waiting time is over.** (computer)

<img src="../../pictures/groups-and-collaboration/management-info-states-03-computer.png" alt="After too many tries, 'Try again' is grey until the waiting time is over.">

**Data Contacts could not load on a phone.** (phone)

<img src="../../pictures/groups-and-collaboration/management-info-states-04-phone.png" alt="Data Contacts could not load on a phone." width="300">

---
<sub>Our list number: ICE-01.49.12, ICE-01.49.04</sub>
