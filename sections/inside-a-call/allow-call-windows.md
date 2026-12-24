# Allow call windows: the pop-up permission step

[All sections](../../README.md) › [Inside a call](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

The browser must allow small windows before an incoming call can open in one. This step asks for it, checks that it works, and says what to do when the browser blocks it.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Allow%20call%20windows%3A%20the%20pop-up%20permission%20step&part=Allow%20call%20windows%3A%20the%20pop-up%20permission%20step)

> The product owner chose this on purpose: there is a step "Enable call windows" that asks the browser for permission, with an alert of the computer when the permission is refused. Figma has no frame for it. The banner on the calls page that starts this step also has a part in the section about calls and calendar. Ships as built; the new design can come after launch.

## Screens and states to draw

- The offer: "Get incoming calls in their own window and as system alerts, even when this tab is in the background" with "Enable call windows" and a close X
- The browser's own question about alerts, which opens over the page
- Checking: "Checking whether call windows can open…", with the button switched off
- Blocked: "Pop-ups are blocked for this site. Click the blocked pop-up icon in the address bar and choose “Always allow pop-ups”, or allow them in your browser's site settings" with "Check again"
- It worked: the short message "Call Alerts Turned On"
- The same three results as one line in the call settings: "Call windows are on: an incoming call opens in its own window", "Call windows are not set up yet. Turn on call alerts to test pop-ups for this site.", and the blocked line
- The phone layout, stacked

## Rules the design must follow

- The offer shows until the browser has been asked, and again when small windows are blocked.
- Closing the offer hides it.
- When the browser refuses the window, an incoming call still shows as a card in the page and as an alert of the computer.

## Nearest frames in Figma (not this part itself)

- [Nearest frame, not this part itself: the calls page, where the offer stands at the top](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=16160-391969)

## What it looks like today

**The step that asks for call windows, blocked by the browser: "Pop-ups are blocked for this site" in red, how to allow them, and "Check again" (phone browser, October build).** (phone)

<img src="../../pictures/inside-a-call/allow-call-windows-01-phone.png" alt="The step that asks for call windows, blocked by the browser: 'Pop-ups are blocked for this site' in red, how to allow them, and 'Check again' (phone browser, October build)." width="300">

**The offer to turn on call windows, on the ICE Calls page.** (computer)

<img src="../../pictures/inside-a-call/allow-call-windows-02-computer.png" alt="The offer to turn on call windows, on the ICE Calls page.">

**The browser blocks pop-ups: how to allow them, with "Check again".** (computer)

<img src="../../pictures/inside-a-call/allow-call-windows-03-computer.png" alt="The browser blocks pop-ups: how to allow them, with 'Check again'.">

**The offer on a phone, stacked.** (phone)

<img src="../../pictures/inside-a-call/allow-call-windows-04-phone.png" alt="The offer on a phone, stacked." width="300">

