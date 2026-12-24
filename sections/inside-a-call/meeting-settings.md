# Call settings for the host, with start muted

[All sections](../../README.md) › [Inside a call](README.md)

**🟠 Not from Figma: planned by us**

**Please draw** · Not built yet · Needed for launch

A Settings tab in the call's people panel, only for the owner of the call. The same settings are in the form that plans a meeting.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Call%20settings%20for%20the%20host%2C%20with%20start%20muted&part=ICE-01.22.02.19%20Call%20settings%20for%20the%20host%2C%20with%20start%20muted)

> The product owner chose this on purpose: the call has "start muted" and a limit of 100 people. Decided: the rows about microphone, camera, chat and "The host comes first" come at launch. The number for start muted is our choice so far. The tab with today's rows is built. Start muted and the blocked list are not. Figma has no settings for the host of a call.

## Screens and states to draw

- The tab "Call Settings" with all rows
- "Lock the meeting"
- "Join Policy": "Invitees Only" or "Lobby"
- "Screen Sharing": "Everyone" or "Host and Co-hosts"
- "Max participants", empty and with a number
- A wrong number: "Enter A Number Of 1 Or More"
- The list of blocked people with "Unblock": with people, empty, and could not load
- "Save Changes", saving, "Call Settings Saved" and could not save
- Someone else changed the settings: "Call Conflict. Please Try Again." with "Reload Settings"
- The same rows in the planning form
- The tab on a phone
- A row: people in the call may use the microphone, everyone or only the hosts
- A row: people in the call may use the camera, everyone or only the hosts
- The row "Who can write in the chat" with everyone, hosts, or nobody
- The row "The host comes first", on and off
- One row "Start muted from person" with a number. 0 means that everybody arrives muted
- The help text under "Max participants": "Leave empty for 100"
- "Save Changes" is off while a field holds no number
- The person who arrives muted: one small notice that says so

## Rules the design must follow

- Only the owner of the call sees this tab.
- Most people allowed is 100.
- The host and co-hosts can always use their own microphone and camera.
- Switching back to everyone turns nobody's microphone or camera on.
- A call between two people has no such rows.
- The row about the chat shows only for a call that has its own chat. A call from a group chat follows the rules of that chat.
- "The host comes first" is off until the host switches it on.
- When it is switched on during a call, the people inside stay.
- Start muted turns off the microphone only, never the camera. People can unmute themselves.
- At first the fifth person and everyone after arrive muted (planned, not confirmed).
- Someone who chose to join with the microphone off gets no notice and is never turned on.
- When someone else saved first, the host's own changes stay in the fields.
- A call between two people has neither this tab nor "Lock the meeting".

## Questions for you

- Which short words fit the two rows for the microphone and the camera?

## Nearest frames in Figma (not this part itself)

- [Nearest frame, not this part itself: the personal settings panel, "Advanced Setting"](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=5463-198922)

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.22.02.19, ICE-01.53.38, ICE-01.53.69, ICE-01.53.70, ICE-01.53.71, ICE-01.53.84</sub>
