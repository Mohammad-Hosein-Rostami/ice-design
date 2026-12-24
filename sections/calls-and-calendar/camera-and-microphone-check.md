# Connecting, with the camera and microphone check

[All sections](../../README.md) › [ICE Calls and calendar](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

While a call connects, ICE checks the camera and microphone. When one does not work, the page says why and lets you call anyway.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Connecting%2C%20with%20the%20camera%20and%20microphone%20check&part=ICE-01.22.02.07%20Connecting%2C%20with%20the%20camera%20and%20microphone%20check)

> The product owner chose this on purpose: there is no "Calling… Cancel call" layer inside the call. The caller just waits in the call. Our own page is dark and Figma's is light. Ships as built; the new design can come after launch.

## Screens and states to draw

- "Preparing your call…" with "Cancel"
- "Calling [name]…" with "Cancel"
- "Connecting…" with "Cancel"
- "Check your camera and microphone": "Camera or microphone access is blocked in your browser settings"
- The same title: "No camera or microphone was found"
- The same title: "This browser can't use a camera or microphone"
- The three buttons of the check: "Call anyway", "Try again", "Back"
- The page on a phone

## Rules the design must follow

- A missing camera or microphone never stops the call.
- The page closes by itself once the call is ready. The caller then waits in the call and hears it ring.

## Nearest frames in Figma (not this part itself)

- [Nearest frame, not this part itself: the call screen and its notes](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=22054-411898)
- [Nearest frame, not this part itself: "Calling James Baker", an older light page with round coloured buttons](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=1049-148099)

## What it looks like today

**Calling a person, with Cancel.** (computer)

<img src="../../pictures/calls-and-calendar/camera-and-microphone-check-01-computer.png" alt="Calling a person, with Cancel.">

**The browser blocks the camera or microphone; you can call anyway.** (computer)

<img src="../../pictures/calls-and-calendar/camera-and-microphone-check-02-computer.png" alt="The browser blocks the camera or microphone; you can call anyway.">

**No camera or microphone was found.** (computer)

<img src="../../pictures/calls-and-calendar/camera-and-microphone-check-03-computer.png" alt="No camera or microphone was found.">

**The blocked camera or microphone message on a phone.** (phone)

<img src="../../pictures/calls-and-calendar/camera-and-microphone-check-04-phone.png" alt="The blocked camera or microphone message on a phone." width="300">

---
<sub>Our list number: ICE-01.22.02.07, ICE-01.22.02</sub>
