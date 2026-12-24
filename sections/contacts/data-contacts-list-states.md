# Data Contacts: error, no access, wait and offline

[All sections](../../README.md) › [ICE Contacts and Data Contacts](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · Needed for launch

Data Contacts are private records a person keeps about people who may not use ICE. These states take the place of the list when it cannot be shown.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Data%20Contacts%3A%20error%2C%20no%20access%2C%20wait%20and%20offline&part=ICE-01.52.09.03%20Data%20Contacts%3A%20error%2C%20no%20access%2C%20wait%20and%20offline)

> The product owner chose this on purpose: Sponsored members have no Data Contacts. Please do not draw the first-use empty list again: it is in Figma. The button here says "Retry", while ICE Contacts says "Try again"; one word for both would be better.

Small: loading, empty and could not load. It is also on the [quick check page](../../quick-check/contacts.md) of this section.

## Texts and states to check

- Loading
- Could not load: "Unable to load Data Contacts. Try again", with the button "Retry"
- No access, inside the page: "You don’t have access to Data Contacts" in a calm blue box
- No access, as a full page: "Access Denied" and "You don't have permission to access this page"
- Too many requests: "Too many requests. Try again in <number> seconds"
- Offline: "Unable to connect. Check your connection and try again"
- All of these in dark colours and on a phone

## Rules the design must follow

- The wait message counts down the seconds.
- No access is a calm notice, not an error.
- Sponsored members (outside people an organisation brings in) have no Data Contacts at launch. The menu entry is gone for them too.

## Questions for you

- On the no access page, should the filters, Export and Upload buttons stay or go? Today they stay. Removing them makes it clear that nothing works here.

## Nearest frames in Figma (not this part itself)

- [First-use empty list, already drawn](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=12422-293231)
- [First-use empty list, second frame, already drawn](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=39790-455785)
- [All first-use empty pages, already drawn](https://www.figma.com/design/cVd8Bwq6Fj5sTod6pEAU6A/?node-id=39778-451719)

## What it looks like today

**No access** (computer)

<img src="../../pictures/contacts/data-contacts-list-states-01-computer.png" alt="No access">

**No access, dark colours (needs its own colours for the text)** (computer)

<img src="../../pictures/contacts/data-contacts-list-states-02-computer.png" alt="No access, dark colours (needs its own colours for the text)">

**No access, on a narrow phone in Arabic** (phone)

<img src="../../pictures/contacts/data-contacts-list-states-03-phone.png" alt="No access, on a narrow phone in Arabic" width="300">

**No access as a full page: a Sponsored member who opens the page by its address** (computer)

<img src="../../pictures/contacts/data-contacts-list-states-04-computer.png" alt="No access as a full page: a Sponsored member who opens the page by its address">

---
<sub>Our list number: ICE-01.52.09.03</sub>
