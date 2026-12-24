# Modules list, and a module's own page

[All sections](../../README.md) › [Organisation setup and Admin Control](README.md)

**🟠 Not from Figma: planned by us**

**Please draw** · Not built yet · After launch

The menu entry "Modules" opens a list of the modules a person runs or may see. From there, Admin, Zone and Module Controllers open one module and see if it is on, who runs it, who can use it and what happened in it.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Modules%20list%2C%20and%20a%20module%27s%20own%20page&part=ICE-01.60.10%20Modules%20list%2C%20and%20a%20module%27s%20own%20page)

> After launch: no module needs a controller of its own yet, so please leave this one for later. The words are not written yet. The frames are the nearest ones; a page for one module was not found. Open for the product owner: names only also for Admin Controllers, and is it right that the person gets no notice?

## Screens and states to draw

- Modules list: a card for each module with its name, on or off, and who runs it
- Modules list for an Admin Controller: Payments, Events and Room booking as "Coming soon", without a link
- Modules list: the card of a module that is off, and of one whose controller has not accepted yet
- The page: name, on or off, its controllers, and only the buttons this person may use
- The module is off: people and controllers can be read, activity cannot
- A controller who has not accepted yet: marked as waiting
- People: list with pages and search by name; a person with no name; nobody; nothing found
- Take a person out of the module: confirm with "Reason (optional)", then the message
- People taken out: list with date and reason, and "give back"
- Refused: yourself, an Admin Controller, or a person who runs a zone or a module
- Refused: the module cannot be given back while the whole zone is taken away
- Activity: newest first, filter by time and by action; empty; nothing found
- Download the activity as a CSV file (a simple table file): running, ready, too many rows so choose a shorter time
- A person who runs no module: "You run no module"
- Loading and failed for each block
- Phone layout
- Name a controller: the window with a search, somebody chosen already (pale), nobody found
- Remove a controller: confirm; after the last one, "nobody runs this module"
- Download: failed, and nothing to download (the button is off)
- A module that is not there or not theirs: a not-found page with a way back to Modules

## Rules the design must follow

- Admin Controllers see every module, Zone Controllers those of their zones, Module Controllers their own.
- Names only, never email addresses. The one exception is the search an Admin Controller uses to name a controller: it shows emails, to pick the right person.
- Taking a person out of a module leaves the zone, the other modules and the roles.
- Their own files stay, and come back when the module is given back.
- The reason has up to 500 characters, on one line.
- The activity never shows a person's own files, not even their number.
- A download has up to 50,000 rows and follows the filters in use. With nothing found, the button is off.
- It must work in a phone browser down to 360 px wide.
- English only at launch.
- Only an Admin Controller names or removes a Module Controller. Others can read who it is.
- When the module is off, nobody can be named or removed.
- Everyone can open a module until it is taken away from them, so there is no "Add". A line under the list says this (our plan, not confirmed yet).
- A line above the activity says that private files are never shown, and that the list is not complete, because events of files deleted for good are gone.

## Nearest frames in Figma (not this part itself)

- [Modules](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9458-198764)
- [Modules, first window](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9491-279056)
- [Assign a Module Controller](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9491-279530)
- [Zone Controller: modules](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10201-76547)
- [Zone Controller: modules, second frame](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10201-76788)
- [Zone Controller: modules, third frame](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10201-76905)
- [Zone Controller: modules, fourth frame](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10201-77110)
- [Map of Module Control](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=10271-561993)
- [Zone Controllers of one zone; follow this for naming a controller](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9484-273397)
- [Activity Log; follow this for a module's activity and its download](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=9458-207271)

*Not built yet, so there is no picture.*

---
<sub>Our list number: ICE-01.60.10, ICE-01.60.10.01, ICE-01.60.10.02, ICE-01.60.10.03, ICE-01.60.10.04, ICE-01.60.10.05, ICE-01.60.10.06, ICE-01.60.10.07, ICE-01.60.10.09, ICE-01.60.10.10, ICE-01.60.10.11, ICE-01.60.10.12, ICE-01.60.10.13</sub>
