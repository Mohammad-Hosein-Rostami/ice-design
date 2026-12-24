# ICE Calls page on a phone: lists, small signs and failed actions

[All sections](../../README.md) › [Phone apps](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · After launch

The page has the lists of scheduled, past and recorded calls. This part has the lists while they load, are empty or fail, the small signs on the cards, and the messages when an action from this page does not work.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=ICE%20Calls%20page%20on%20a%20phone%3A%20lists%2C%20small%20signs%20and%20failed%20actions&part=ICE%20Calls%20page%20on%20a%20phone%3A%20lists%2C%20small%20signs%20and%20failed%20actions)

> We read this in the apps; we have not looked at it on a phone.

## Screens and states to draw

- Loading, Android: "Loading calls"
- Nothing in a list. Android: "There isn't any data to show", "Your Calls is Empty!" iPhone: "Nothing here yet", "No calls yet."
- Could not load. Android: "Could not load calls" with "Try again". iPhone: "Retry"
- No internet. Android: "You are offline". iPhone: "You are offline. Check your connection and try again."
- No internet, when an action is pressed: "You're offline. Check your connection and try again."
- More calls. Android: "Load more", "Show more". iPhone, when it fails: "Couldn't load more. Tap to retry"
- Signs on the cards: "Available", "About to join a call", "In a call", "Busy", "Unavailable", and the button "Go to call"
- New group call: "Couldn't load your groups", "Couldn't load your contacts", "Couldn't send the invitation. Try again." iPhone also: "Couldn't create the group"
- Sharing a recording failed: "Couldn't share the recording. Try again."
- Report a Problem: "The problem could not be reported. Please try again.", "File must be 5 MB or smaller", and the choice "Include diagnostic logs (no personal data) to help us investigate"
- Help Center: "Couldn't load the Help Center. Try again."

## Rules the design must follow

- The phone apps come after the web launch.
- When one list fails, only that list shows the error. The others stay.
- A sign on a picture means the same as on the website.
- The choice to send extra data with a problem always says that it holds no personal data.
- On the website, section "ICE Calls and calendar": see "Calls lists: loading, nothing found, no calls yet", "Calls page could not load", "Calls lists: load more, and the New Call menu", "Badge on a picture: online, in a call, offline" and "Calls cards: number of people and buttons".
- On the website, section "Inside a call": see "Messages: an action in a call did not work".
- On the website, section "Groups, Management Info and Collaboration shell": see "Groups: something went wrong".

## Nearest frames in Figma (not this part itself)

- [The page with calls](https://www.figma.com/design/RfUt2E2bkp0b6T3lcjQcrd/?node-id=19591-34633)
- [Nearest frame for the small signs on the cards](https://www.figma.com/design/RfUt2E2bkp0b6T3lcjQcrd/?node-id=40742-324112)
- [Question before closing a half-made group](https://www.figma.com/design/RfUt2E2bkp0b6T3lcjQcrd/?node-id=20449-66365)
- [Share a recorded file](https://www.figma.com/design/RfUt2E2bkp0b6T3lcjQcrd/?node-id=36383-286818)
- [Report a problem](https://www.figma.com/design/RfUt2E2bkp0b6T3lcjQcrd/?node-id=22863-175733)
- [Help Center](https://www.figma.com/design/RfUt2E2bkp0b6T3lcjQcrd/?node-id=21027-126909)

*Built. The picture is still to come.*

