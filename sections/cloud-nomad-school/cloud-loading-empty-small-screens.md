# Loading, empty, error and small-screen states of ICE Cloud

[All sections](../../README.md) › [ICE Cloud, Nomad, School and Time Table](README.md)

**Please redesign** · Built with our own simple design · Needed for launch

What a person sees in ICE Cloud while a page loads, when it has nothing in it, when something goes wrong, and on a tablet or phone.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Loading%2C%20empty%2C%20error%20and%20small-screen%20states%20of%20ICE%20Cloud&part=ICE-01.19.01.08%20Loading%2C%20empty%2C%20error%20and%20small-screen%20states%20of%20ICE%20Cloud)

> The product owner chose this on purpose: 360 pixels is the smallest width. An older text here said 320. These states are built in our own design. The text for the security scan is approved but does not show yet. We have not yet checked the small-screen layouts by eye. The redraw can come after launch.

Small: loading, empty and could not load. It is also on the [quick check page](../../quick-check/cloud-nomad-school.md) of this section.

## Texts and states to check

- Loading state of each page
- Empty folder: "This folder is empty"
- A search found nothing: "Nothing matches your search"
- Recent with nothing in it: "No files yet"
- Activity with nothing in it: "No activity recorded yet"
- Starred with nothing in it. You drew this one with "No Starred Item found!"; ours says "Star files and folders to find them here"
- Could not load, with "Try again", for each page
- Upload refused by the security scan
- Each page on a tablet and on a phone, from 1024 down to 360 pixels wide

## Rules the design must follow

- Every page that can fail offers Try again.
- When the security scan refuses a file, the text is: "This file can't be uploaded because our security scan found a problem with it. Please choose another file."
- An empty folder and a search with no result have different words.
- Pages work in a browser down to 360 pixels wide.
- Uses the shared look of the section Shared pieces.

## Questions for you

- Which words should the empty Starred page have, yours or ours? Yours says that nothing is there. Ours says how to put something there.

## In Figma

- [Nearest frame: empty Starred page](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2645-66064)
- [Nearest frame: ICE Cloud home on a computer](https://www.figma.com/design/RVSkIguzTjWuV3RpS7d2L4/?node-id=2545-78637)

*Built. The picture is still to come.*

---
<sub>Our list number: ICE-01.19.01.08, ICE-01.19.01, ICE-01.59.04.01</sub>
