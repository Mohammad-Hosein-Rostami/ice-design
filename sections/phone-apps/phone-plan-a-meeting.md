# Planning a meeting on a phone: settings, repeating and what the form refuses

[All sections](../../README.md) › [Phone apps](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · After launch

The form "Schedule Call" plans a meeting. The basic form is drawn. The extra settings, the part for one date of a repeating meeting and the messages when it cannot be saved are not.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Planning%20a%20meeting%20on%20a%20phone%3A%20settings%2C%20repeating%20and%20what%20the%20form%20refuses&part=Planning%20a%20meeting%20on%20a%20phone%3A%20settings%2C%20repeating%20and%20what%20the%20form%20refuses)

> The website has no meeting password; both phone apps still have the field. It is not decided yet what the phone apps do. We read this in the apps; we have not looked at it on a phone. We looked for a frame by name only. If you already drew it, tell us where.

## Screens and states to draw

- Settings: "Meeting settings", "Waiting room (lobby)", "Time zone", "Repeat until". iPhone also: "Max participants", "Start Muted"
- Wrong time, both apps: "End time must be after start time." iPhone also: "Repeat end date must not be before the meeting."
- Another event at the same time, with "Open Calendar". Android: "This time conflicts with an existing event." iPhone: "Conflict with an existing event!"
- Saving, Android: "Saving". Not saved: "Could not save the meeting" on Android, "Couldn't save. Please try again." on iPhone
- People could not load, Android: "Could not load contacts"
- Not the host, iPhone: "Only the host can change the participant limit."
- Repeating meeting, bottom of the form: "Skip or move one occurrence", with "Skip", "Move", "Restore", "New day", "Apply move"
- After that: "Skipped: [date]", "Moved: [date] to [date]"; wrong time: "Move end time must be after start time."
- Only on iPhone: "Occurrence" and "Stop repeating on a date"
- "Delete meeting": "Delete this meeting? A repeating meeting is deleted with all its occurrences." iPhone also: "Couldn't delete. Please try again." and the toast "Meeting deleted"
- Please wait with this one: "Password (optional)", "Set password"

## Rules the design must follow

- The phone apps come after the web launch.
- Another event at the same time is a warning, with a way to the calendar.
- Skipping one date leaves the rest. Deleting the whole meeting removes the coming dates; past dates stay. The sentence "deleted with all its occurrences" needs new words.
- The form has the same choices as on the website.
- On the website, section "ICE Calls and calendar": see "Times the calendar forms do not take", "The time clashes with another item", "Repeating event: this one or all", "Delete an event: the plain question, and one date or all" and "Repeat settings".
- On the website, section "Inside a call": see "Call settings for the host, with start muted".

## In Figma

- [The form](https://www.figma.com/design/RfUt2E2bkp0b6T3lcjQcrd/?node-id=20561-67438)
- [Nearest frame: planning a call](https://www.figma.com/design/RfUt2E2bkp0b6T3lcjQcrd/?node-id=32680-216653)

*Built. The picture is still to come.*

