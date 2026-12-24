# Incoming call in its own small window

[All sections](../../README.md) › [Inside a call](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please check and approve** · Built with our own simple design · Needed for launch

When someone calls you, a small separate window opens at the bottom right of your screen. It rings and shows only the caller. You accept with video, accept with audio, or decline.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Incoming%20call%20in%20its%20own%20small%20window&part=ICE-01.22.02.09%20Incoming%20call%20in%20its%20own%20small%20window)

> The product owner chose this on purpose: an incoming call opens in its own separate window at the bottom right, looks exactly like the minimized call, and keeps the card that Figma draws. Figma shows that card inside the page, at the top right. Please keep the separate window. He also decided that muting never silences a call. The question after Decline, the step that allows the window, and the notes about a second call and a declined call have their own parts. Built today: no "Call Declined" message shows after a decline; the window just closes.

## Screens and states to draw

- The small window with the caller's picture and name, "is calling you", "Accept with video", "Accept with audio" and "Decline Call"
- The title of the window: "... is calling you", or "Incoming ICE call" when the name is not known
- A caller with no picture, and a caller with a very long name
- The browser does not allow the window: the same card shows inside the page
- The computer's own alert when ICE is in the background: "... is calling you", "Accept here joins with audio. Open ICE to join with video.", "Accept" and "Decline"
- You declined: the short message "Call Declined"
- Accept or decline did not work: "Action failed. Please try again."
- The call was answered on another device: the window closes
- Calling again after the first ring was closed
- The incoming call on a phone

## Rules the design must follow

- Only one incoming call window is open at a time.
- The window shows only the caller, not the other people in the call.
- While the window is open, no second card shows inside the page.
- The window looks like the small window of a minimized call.
- The tab's title blinks with the caller's name while ICE is hidden behind other windows.
- Muting a chat or its notifications never silences an incoming call.
- While do not disturb is on, incoming calls are declined as busy.

## In Figma

- [The incoming call card itself. Figma draws it inside the page, at the top right](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=15485-526120)
- [The note about calls that come while you are in another section](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=15485-527878)
- [Nearest frame, not this part itself: the written rules for calls](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=22106-414242)

## What it looks like today

**An incoming call when the browser does not allow a separate window: the card shows inside the page, with "is calling you", "Accept with video", "Accept with audio" and "Decline Call" (phone browser, October build).** (phone)

<img src="../../pictures/inside-a-call/incoming-call-window-01-phone.png" alt="An incoming call when the browser does not allow a separate window: the card shows inside the page, with 'is calling you', 'Accept with video', 'Accept with audio' and 'Decline Call' (phone browser, October build)." width="300">

**The small window of an incoming call, with the caller and the three answers.** (computer)

<img src="../../pictures/inside-a-call/incoming-call-window-ringing.png" alt="The small window of an incoming call, with the caller and the three answers.">

**A caller with no picture and a very long name.** (computer)

<img src="../../pictures/inside-a-call/incoming-call-window-long-name-no-picture.png" alt="A caller with no picture and a very long name.">

**The browser does not allow the window, so the same card shows inside the page.** (computer)

<img src="../../pictures/inside-a-call/incoming-call-window-04-computer.png" alt="The browser does not allow the window, so the same card shows inside the page.">

**An incoming call on a phone.** (phone)

<img src="../../pictures/inside-a-call/incoming-call-window-05-phone.png" alt="An incoming call on a phone." width="300">

---
<sub>Our list number: ICE-01.22.02.09, ICE-01.53.06</sub>
