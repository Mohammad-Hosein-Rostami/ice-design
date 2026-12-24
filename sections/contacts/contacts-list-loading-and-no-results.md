# ICE Contacts lists: loading, error and nothing found

[All sections](../../README.md) › [ICE Contacts and Data Contacts](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

ICE Contacts is where people find other ICE users and keep the cards they shared. These states take the place of the people list, the card holder and the card requests while they load, when they fail, and when a search finds nobody.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=ICE%20Contacts%20lists%3A%20loading%2C%20error%20and%20nothing%20found&part=ICE-01.52.09.02%20ICE%20Contacts%20lists%3A%20loading%2C%20error%20and%20nothing%20found)

> Please do not draw the first-use empty pages again: they are in Figma, and we will build them from the linked frames. Today those pages, and a search that finds nobody, all show one general box: "There isn't any data to show". Loading and error are built.

Small: loading, empty and could not load. It is also on the [quick check page](../../quick-check/contacts.md) of this section.

## Texts and states to check

- Loading: grey card shapes
- More rows loading: a small spinner under the list
- Could not load: "Unable to load contacts — try again", with the button "Try again"
- No access: "You do not have access to ICE Contacts"
- Offline: "You are offline — reconnect and try again"
- Too many requests: "Too many requests — wait before trying again"
- Search finds nobody in the people list
- Search finds nobody in the card holder
- Search or filter with no result, in every list: "No results for "<search>"" with "Clear search and filters"
- All of these on a phone

## Rules the design must follow

- "Nothing found" after a search looks different from an empty list nobody has filled yet.
- The dropdowns above the people list stay usable, also when the list is empty.
- When the card holder is empty, its two dropdowns are switched off. With a filter set they stay on, so the person can undo it.
- The people list shows people from the person's own organisations only.

## Nearest frames in Figma (not this part itself)

- [First-use people list, already drawn](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=14844-418549)
- [Rule about the dropdowns](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=40628-474423)
- [First-use card holder, already drawn](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=14846-419419)
- [All first-use empty pages, already drawn](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=39778-451719)
- [First-use card holder, second frame, already drawn](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=40628-474804)
- [First-use card requests, already drawn](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=14846-421073)
- [Card requests all handled, already drawn](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=40628-475520)
- [Card holder tabs switched off, already drawn](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=40628-475443)

## What it looks like today

**ICE Contacts while the people are still loading.** (computer)

<img src="../../pictures/contacts/contacts-list-loading-and-no-results-01-computer.png" alt="ICE Contacts while the people are still loading.">

**ICE Contacts when the list could not load, with "Try again".** (computer)

<img src="../../pictures/contacts/contacts-list-loading-and-no-results-02-computer.png" alt="ICE Contacts when the list could not load, with 'Try again'.">

**A search in ICE Contacts that finds nobody.** (computer)

<img src="../../pictures/contacts/contacts-list-loading-and-no-results-03-computer.png" alt="A search in ICE Contacts that finds nobody.">

**ICE Contacts on a phone for somebody without access.** (phone)

<img src="../../pictures/contacts/contacts-list-loading-and-no-results-04-phone.png" alt="ICE Contacts on a phone for somebody without access." width="300">

---
<sub>Our list number: ICE-01.52.09.02, ICE-01.52.09, ICE-01.52.09.04</sub>
