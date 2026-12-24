# Someone declined your call, or is busy

[All sections](../../README.md) › [Inside a call](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

You called someone and wait in the call. A small notice says that they declined or are busy. Your call screen stays as it is.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Someone%20declined%20your%20call%2C%20or%20is%20busy&part=Someone%20declined%20your%20call%2C%20or%20is%20busy)

> The product owner chose this on purpose: declining only sends a small notice, with "Call again" in one-to-one calls, and the caller stays in the call. Figma has no frame for it. Our choice so far: no "Call again" for a group. An open point for the product owner: there is also a full screen "... declined the call" (in the section about calls and calendar). When should people see the full screen, and when the small notice? The results "busy" and "unavailable" are not connected yet. Ships as built; the new design can come after launch.

Small: short messages and texts. It is also on the [quick check page](../../quick-check/inside-a-call.md) of this section.

## Texts and states to check

- One-to-one: "... declined your call" with "Call again"
- One-to-one: "... is on another call" with "Call again"
- One-to-one: "... is unavailable" with "Call again"
- Group: "... declined"
- Group: "... and 1 other declined" and "... and 2 others declined"
- The phone layout, full width

## Rules the design must follow

- A declined call never ends your call, never replaces the screen and never sends you to another page.
- The notice goes away after 10 seconds.
- "Call again" shows only in one-to-one calls.
- In a group call only the host and co-hosts see who declined, added together in one notice.
- Someone who blocked you shows as "unavailable", never as "blocked".

## Nearest frames in Figma (not this part itself)

- [Nearest frame, not this part itself: the call screen and its notes](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=22054-411898)

## What it looks like today

**The other person declined your call, with "Call again".** (computer)

<img src="../../pictures/inside-a-call/someone-declined-01-computer.png" alt="The other person declined your call, with 'Call again'.">

**The other person is on another call.** (computer)

<img src="../../pictures/inside-a-call/someone-declined-02-computer.png" alt="The other person is on another call.">

**The same notice on a phone, full width.** (phone)

<img src="../../pictures/inside-a-call/someone-declined-03-phone.png" alt="The same notice on a phone, full width." width="300">

**Three people declined a group call.** (computer)

<img src="../../pictures/inside-a-call/someone-declined-04-computer.png" alt="Three people declined a group call.">

