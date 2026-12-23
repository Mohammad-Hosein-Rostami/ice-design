# File versions in ICE Cloud

[All sections](../../README.md) › [ICE Cloud, Nomad, School and Time Table](README.md)

**Please redesign** · Built with our own simple design · Needed for launch

ICE Cloud is where people keep and share files. When someone opens the details of a file, a Versions tab lists every older copy of it. They can upload a new version or bring an old one back.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=File%20versions%20in%20ICE%20Cloud&part=ICE-01.19.01.01%20File%20versions%20in%20ICE%20Cloud)

> Figma draws two tabs in the file details. Versions is a third tab that we added in our own design, so it has no frame. The redraw can come after launch.

## Screens and states to draw

- Versions tab with a list: "Version [number]", "Current", "Restored from version [number]", "Restore version [number]" and "Download"
- "Upload new version", with the optional note
- Short messages (toasts): "New version uploaded" and "Version [number] restored"
- Restore an old version, with the question before it happens. Not built: today it restores at once
- The file has reached its version limit
- A new version was refused, with the reason
- Loading, and could not load with "Try again"
- The tab on a phone

## Rules the design must follow

- A file keeps up to 100 versions.
- Each version can carry a note of up to 256 characters.
- Restoring an old version never removes the newer ones.
- A restore also shows in the file's Activity tab.
- When a new version is refused, the screen says why: storage is full, the version limit is reached, or the security scan found a problem.
- The organisation can keep fewer versions than 100.
- Uses the shared look of the section Shared pieces.

## Questions for you

- Should ICE ask before it restores an old version? The newer versions stay, so nothing is lost. Without a question it is quicker. With one, nobody restores by mistake.

## In Figma

- [Nearest frame: file details, File info tab](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2545-77355)
- [Nearest frame: file details, Activity tab](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2545-77543)

*Built. The picture is still to come.*

---
<sub>Our list number: ICE-01.19.01.01</sub>
