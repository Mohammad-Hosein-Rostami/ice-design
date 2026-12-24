# Upload and download: progress and refused file

[All sections](../../README.md) › [Shared pieces: one look for every small thing](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

What a person sees while a file goes up or comes down, and when ICE does not accept a file. It also covers the window that crops a picture. One approved look here covers every screen named below. A text in [square brackets] changes, for example [name].

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Upload%20and%20download%3A%20progress%20and%20refused%20file&part=ICE-01.61.10%20Upload%20and%20download%3A%20progress%20and%20refused%20file)

> The product owner chose this on purpose: 1000 x 1000 pixels is advice, not a limit. For the product owner: the crop window says that a picture may be 2 MB, but ICE accepts more. Which size should people read? No picture of these pieces was found.

## Screens and states to draw

- The box where files are dropped or chosen, empty and with a file over it
- Uploading one file: name, size, a progress line and a way to stop
- Uploading several files
- Done, and failed with a way to try again
- The file is being checked before others can open it
- Refused: too large, wrong type, did not pass the safety check, empty or not readable
- The download card at the bottom right: file name, size, a progress line and a close cross. Up to five on top of each other
- The crop window: move the picture, zoom, "Save" and "Cancel"
- A red box with every refused file, its size and the reason
- All of them on a phone
- Texts, crop window, corrected: "Upload new photo"; "For best results, upload images of at least 1000×1000 pixels"; "Zoom"; "Zoom in"; "Zoom out"
- Texts, profile, card and group pictures: "This file type is not supported. Upload a PNG or JPEG image."; "This file is too large. Choose a smaller file."; "The file could not be found. Upload it again."
- Texts, organisation logo: "Use a PNG or JPEG image"; "This image is larger than 2 MB. Choose a smaller one."; "This image is too large. Use one up to 4096 pixels wide and high."
- Texts, Messages and Email: "This attachment is still being scanned. Try sending it again shortly."; "This attachment did not pass the security scan. Choose another file."; "This file type is not supported"; "This file is too large"; "Attachments must total no more than 25 MB"; "Scanning"; "Ready to download"; "File rejected"
- Texts, file box: "Max size [number] MB"; "[file] is larger than [number] MB"
- Texts, member and contact files (CSV, a plain table file): "Choose a .csv file"; "This file is empty. Choose a CSV with Members in it"; "This file is too large. The limit is [size]"; "This file has too many rows. The limit is [number] rows per file"; "The CSV file is too large"; "Upload a valid CSV file using the template"
- Texts, business card: "Could not read that image. Try another photo of the business card."
- Download card: it has no sentence, only the file name and the size. Used for the sample file of Data Contacts and of the setup members step

## Rules the design must follow

- The refusal names the file and says what is allowed.
- 1000 x 1000 pixels is a recommendation, never a limit.
- Planned: a picture that is too big is made smaller by ICE, instead of being refused.
- The download card closes by itself a few seconds after it is done.
- The account picture has no crop window today.
- Special screens (many member files, card scan) are in their own sections and use these pieces.
- It must work in a phone browser down to 360 px wide.

## Questions for you

- Where should the progress of several uploads show: in the list itself, or in one card at the bottom right like the download card? One card stays visible when the person opens another page.

## Nearest frames in Figma (not this part itself)

- [Upload a new photo, the drawn flow; not compared with our crop window one by one](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=26388-478854)
- [Nearest frame for the download card: the button that starts it](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=42779-504109)

## What it looks like today

**A file comes down: the card at the bottom right.** (computer)

<img src="../../pictures/shared-pieces/upload-download-and-refused-file-01-computer.png" alt="A file comes down: the card at the bottom right.">

**The window that crops a picture, with its zoom.** (computer)

<img src="../../pictures/shared-pieces/upload-download-and-refused-file-02-computer.png" alt="The window that crops a picture, with its zoom.">

---
<sub>Our list number: ICE-01.61.10</sub>
