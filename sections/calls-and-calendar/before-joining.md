# Before joining: get ready, wait to be let in

[All sections](../../README.md) › [ICE Calls and calendar](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

The steps before you enter a call. You set your camera and microphone and press "Join Now". If you were not invited, you wait in the waiting room until a host lets you in.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Before%20joining%3A%20get%20ready%2C%20wait%20to%20be%20let%20in&part=ICE-01.22.02.08%20Before%20joining%3A%20get%20ready%2C%20wait%20to%20be%20let%20in)

> The product owner chose this on purpose: the "Audio only" switch is not here, as in Figma. It is in the More menu during the call. He also chose that the host is asked only for calls with a waiting room. The waiting screen follows a frame. The refused, too long and ended screens, the blocked access box and the words on the button have none. The browser text has the technical word "WebRTC"; a simpler text is welcome. Ships as built; the new design can come after launch.

## Screens and states to draw

- Get ready: camera, microphone and speaker, with a small moving bar for "Microphone level"
- On a phone: the people in the call as small pictures, "+3" for the rest, and "See all", which opens the full list
- The words on the Join button while it works, one after the other: "Registering you for the call…", "Preparing your call connection…", "Initializing call media…", "Connecting to the call server…", "Joining the room…"
- Joining did not work, with the button "Reconnect"
- Access is blocked: "Microphone Access Denied", "Camera Access Denied" or "Camera and Microphone Access Denied" / "Allow camera and microphone access in your browser settings, then try again" / "Try Again"
- The browser cannot make calls: "This browser can't make calls (no WebRTC). Use a current Chrome, Edge, Firefox or Safari."
- The browser cannot share: "Screen sharing isn't available in this browser"
- "Waiting to Join..." / "Please wait, the meeting host will let you in soon", with "Leave"
- "Still waiting?" / "The host has not responded yet. You can ask to join again.", with "Ask to join again"
- "Join Request Denied" / "A host denied your request to join this call", with "You can ask again in 30 s" counting down
- The final no: "Join Request Denied" / "The host declined your request to join", with "Return to ICE Calls"
- "You Cannot Join": a host does not let you in
- The call is over: "This call has ended" / "Nobody is in this call any more", with "Return to ICE Calls"
- The call is not there: the message "Call Not Found", then back to ICE Calls
- "Waiting for the host", with your own picture, the microphone and camera buttons, and "Leave" (not built)
- The host arrives: you get in by yourself
- The host arrives and the call also has a waiting room: the text changes to the one of the waiting room
- Someone in the waiting room while no host is there: the text says so
- While you wait, the call is cancelled, ends, is locked or is full

## Rules the design must follow

- Invited people skip the waiting room.
- A request waits 10 minutes, then the person can ask again.
- There are 30 seconds between two requests.
- The third refusal is final.
- A person can join with no camera or microphone.
- The host is asked only for calls that have a waiting room, and only for people who really asked to come in.
- There is no "Audio only" switch here.
- There is no meeting password.
- No text promises encryption.
- The owner of the call never waits.
- When the host leaves again, the people inside stay.

## Nearest frames in Figma (not this part itself)

- [Waiting to Join](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=22069-412689)
- [Ready to Join?](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=22069-412571)
- [Ready to Join?, with the button at rest](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=24303-451246)

## What it looks like today

**"Join Request Denied" on a phone: a host said no, "You can ask again in 26 s." counts down, with "Return to ICE Calls" (October build).** (phone)

<img src="../../pictures/calls-and-calendar/before-joining-01-phone.png" alt="'Join Request Denied' on a phone: a host said no, 'You can ask again in 26 s.' counts down, with 'Return to ICE Calls' (October build)." width="300">

**"You Cannot Join" on a phone: a host blocked the person from joining this call, with "Return to ICE Calls" (October build).** (phone)

<img src="../../pictures/calls-and-calendar/before-joining-02-phone.png" alt="'You Cannot Join' on a phone: a host blocked the person from joining this call, with 'Return to ICE Calls' (October build)." width="300">

**Get ready: your own picture, the camera and microphone buttons, and Join Now.** (computer)

<img src="../../pictures/calls-and-calendar/before-joining-03-computer.png" alt="Get ready: your own picture, the camera and microphone buttons, and Join Now.">

**On a phone, See all opens the list of people who are in the call.** (phone)

<img src="../../pictures/calls-and-calendar/before-joining-04-phone.png" alt="On a phone, See all opens the list of people who are in the call." width="300">

**Waiting until a host lets you in.** (computer)

<img src="../../pictures/calls-and-calendar/before-joining-05-computer.png" alt="Waiting until a host lets you in.">

**A host refused the request; you can ask again after a short wait.** (computer)

<img src="../../pictures/calls-and-calendar/before-joining-06-computer.png" alt="A host refused the request; you can ask again after a short wait.">

---
<sub>Our list number: ICE-01.22.02.08, ICE-01.53.71</sub>
