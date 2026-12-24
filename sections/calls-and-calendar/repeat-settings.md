# Repeat settings

[All sections](../../README.md) › [ICE Calls and calendar](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

The fields for a repeating event: how often, in which time zone and until when. You can also skip or move one date.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Repeat%20settings&part=ICE-01.22.02.32%20Repeat%20settings)

> Ships as built; the new design can come after launch. "From today on" has its own part. These calendar pictures were taken with a stand-in font; the real site uses Poppins.

## Screens and states to draw

- The fields, empty and filled in: "Repeat Settings", "Time Zone", "Repeat until (optional)"
- The help lines: "Repeats keep the same local time in this zone, also across daylight saving changes" and "The last day is included. Leave empty to repeat without an end."
- "Skip or Move One Occurrence", with nothing changed: "No changed occurrences"
- Skip one date: "Occurrence", "Change" set to "Skip", and "Add"
- Move one date: "Change" set to "Move", with "New date", "New start", "New end", and "Add"
- The list of changed dates: "[date] is skipped", "[date] moves to [new date]", "[date] has its own changes", each with "Undo"
- Mistakes in a move: "Pick the new date and start time", "The new end must be after the new start"
- Mistakes in the series: "Unknown time zone. Pick one from the list.", "The end date cannot be before the first meeting", "One of the changed occurrences is not valid"

## Rules the design must follow

- The meeting keeps its local time when the clocks change.
- The end date is optional, and the last day is included.
- A series takes up to 366 changed dates.
- A title has at most 200 characters, and an event lasts at most 31 days.
- The time zone and the rhythm cannot change once single dates have their own changes.

## Nearest frames in Figma (not this part itself)

- [Nearest frame, not this part itself: the form that plans a meeting](https://www.figma.com/design/jvQC5b3sDup04ln8hxphFt/?node-id=578-94112)

## What it looks like today

**The form of a weekly call, with the repeat settings and "Skip or Move One Occurrence"** (computer)

<img src="../../pictures/calls-and-calendar/repeat-settings-01-computer.png" alt="The form of a weekly call, with the repeat settings and 'Skip or Move One Occurrence'">

---
<sub>Our list number: ICE-01.22.02.32</sub>
