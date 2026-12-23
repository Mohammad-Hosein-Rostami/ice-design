# Sharing with an end date, upload progress and folder path

[All sections](../../README.md) › [ICE Cloud, Nomad, School and Time Table](README.md)

**Please redesign** · Built with our own simple design · Needed for launch

ICE Cloud is where people keep and share files. A person shares a file or folder and can set a day when the access ends. They upload files or a whole folder and see how far it is. Inside a folder, a path at the top shows where they are.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Sharing%20with%20an%20end%20date%2C%20upload%20progress%20and%20folder%20path&part=ICE-01.19.01.09%20Sharing%20with%20an%20end%20date%2C%20upload%20progress%20and%20folder%20path)

> The product owner chose this on purpose: the roles are "Can view", "Can edit" and "Can manage". Figma has Owner, Can View, Can Edit and No Access. ICE still shows Viewer, Editor and Manager today; that changes. End dates and the folder path are built. The upload card with progress and Cancel is planned; today files go up one at a time with a single line of text. The redraw can come after launch.

## Screens and states to draw

- Share window: "Add people", "Find people by name", the role, "Ends (optional)" and "Add"
- Before anyone is found: "Type at least [number] letters of a name"
- Nobody found: "No one in the organisation has that name."
- Role list with "Can view", "Can edit" and "Can manage"
- List "Who has access", with "Until [date]" for each person
- Nobody has access yet: "Not shared with anyone yet."
- Access that has ended: "Ended [date]"
- Change the end date: "Change end date", "New end date", "Save", "No end" and "Cancel"
- Question before a person loses access. Not built: "Remove [name]" works at once today
- Short messages (toasts): "Shared with [name]", "[name]'s role changed", "[name] no longer has access", "End date changed" and "End date removed"
- End date for a link
- Upload button with the choice File or Folder
- Upload card with several files: waiting, uploading, done, failed and cancelled
- Upload card folded
- Question when the person leaves during an upload
- Folder path at the top, also when it is very long
- Inside a folder that someone else shared: "Shared with you as [role]."
- All of these on a phone

## Rules the design must follow

- A person's access and a link can both have an end date.
- One file or folder can be shared with up to 200 people and can have up to 20 links.
- Folders can be up to 32 levels deep.
- Up to 20 files upload at the same time.
- Planned: each file in the upload card has its own progress, Cancel and Try again.
- Planned: a small file shows "uploading" with no percentage.
- Planned: a cancel that comes too late shows the file as uploaded.
- Planned: leaving ICE Cloud during an upload asks first.
- Uploading a folder with a name that already exists adds to the existing folder.
- Uses the shared look of the section Shared pieces.

## Questions for you

- Should ICE ask before it takes a person's access away? A question stops mistakes. Without it, it is quicker, and the person can be added again.

## In Figma

- [Manage access window](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2545-77817)
- [Manage access, second frame](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2547-39650)
- [Manage access, third frame](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2547-40513)
- [Upload card](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2545-78330)
- [Inside a folder](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2611-76529)
- [Nearest frame: Shared page. Inside a shared folder has no frame](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2642-306935)
- [Manage access, fourth frame](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2547-41412)
- [Short message after sharing](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2547-42248)
- [Short message after sharing, second frame](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2565-264035)

*Built. The picture is still to come.*

---
<sub>Our list number: ICE-01.19.01.09, ICE-01.59.04.02</sub>
