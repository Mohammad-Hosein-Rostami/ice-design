# ICE Cloud settings for the organisation

[All sections](../../README.md) › [ICE Cloud, Nomad, School and Time Table](README.md)

**Please redesign** · Built with our own simple design · Needed for launch

ICE Cloud is where people keep and share files. Here the organisation decides how files may be shared by link, how large a file may be, which kinds of file are blocked, and how long old things are kept.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=ICE%20Cloud%20settings%20for%20the%20organisation&part=ICE-01.19.01.06%20ICE%20Cloud%20settings%20for%20the%20organisation)

> All of this is our own design. Open for the product owner: today nothing asks "are you sure?" when a shorter time is saved, although it deletes things for good. We suggest a question first, so please draw it. The redraw can come after launch.

## Screens and states to draw

- Settings page as a whole, with "Last changed [date]" or "Your organisation uses the default settings."
- "Sharing": the switch "Allow links to files for people outside the organisation", with "Anyone with such a link can download the file without signing in. Turning this off stops the links that already exist."
- "Uploads": "Largest file (MB)" with "Empty: the server's limit, [size]."
- A wrong size: "Enter a size above 0 and no larger than the server's limit"
- "Blocked file types": "File types nobody may upload, separated by commas, for example exe, bat. Empty: none."
- A wrong file type: "Use file types of letters, digits, - or _ only (at most 16 characters each, 100 in all)"
- "Retention" (how long things are kept): "Leave a field empty to keep everything. What is due is deleted within the hour and cannot be brought back."
- Its four fields: "Empty the trash after (days)", "Versions kept per file", "Delete replaced versions after (days)" and "Delete item activity after (days)"
- The help under these fields: "Empty: keep. Up to [number] days." and "Empty: keep all. Up to [number]."
- A wrong number: "Enter a whole number in the range shown, or leave it empty"
- Question before a shorter time is saved, which says what will be deleted. Not built, no words yet
- Question before links are turned off. Not built, no words yet
- Short message (toast): "Settings saved"
- Could not save
- Loading, and could not load with "Try again"
- The page on a phone

## Rules the design must follow

- Only the Admin Controller (the person who runs the organisation in ICE) and the roles they pick can change these settings.
- Other people do not see Settings in the menu.
- Shared links can be turned off for the whole organisation.
- The largest file is 25 MB at first, and the organisation can raise it up to 2 GB.
- Some file types are always blocked.
- A shorter time deletes old files, versions or activity within the hour. Nobody can bring them back.
- Uses the shared look of the section Shared pieces.

## Questions for you

- "Retention" is a hard word. Is "How long we keep things" a better title? It is longer, but everyone understands it.

## In Figma

- [Nearest frame: Storage page. Settings has no frame](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2645-91479)

*Built. The picture is still to come.*

---
<sub>Our list number: ICE-01.19.01.06</sub>
