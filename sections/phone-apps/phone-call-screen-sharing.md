# Inside a call on a phone: taking over a screen share, and when sharing stops

[All sections](../../README.md) › [Phone apps](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · After launch

Only one person shares a screen at a time. This part is what people see when they want to share while someone else does, and when a shared screen stands still or cannot start.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Inside%20a%20call%20on%20a%20phone%3A%20taking%20over%20a%20screen%20share%2C%20and%20when%20sharing%20stops&part=Inside%20a%20call%20on%20a%20phone%3A%20taking%20over%20a%20screen%20share%2C%20and%20when%20sharing%20stops)

> We read this in the apps; we have not looked at it on a phone.

## Screens and states to draw

- For a host. Android: "Someone is sharing. Take over their screen?" with "Take over". iPhone: "Someone else is sharing. Taking over stops their share so you can present."
- For everyone else. Android: "Someone is sharing. Ask them to hand over?" with "Request". iPhone: "Someone else is sharing. Ask them to hand over the screen."
- The person who shares is asked: "[name] wants to share their screen"
- Sent, iPhone: "Request sent. You can share as soon as they accept."
- Accepted. Android: "Your takeover request was accepted" with "Share screen". iPhone: "Your request was accepted. Start sharing now."
- Failed, iPhone: "Could not send the request. Try again.", "Could not take over the share. Try again."
- The shared screen stands still: "Screen sharing has stalled", "Share frozen · [number] s"
- iPhone's own sharing window: "Could not reach the ICE app. Open ICE and try again.", "The connection to the ICE app was lost."

## Rules the design must follow

- The phone apps come after the web launch.
- A host may take over. Others ask first.
- On the website, section "Inside a call": see "Take over a screen share" and "Screen share could not start".

## Nearest frames in Figma (not this part itself)

- [The question before sharing](https://www.figma.com/design/RfUt2E2bkp0b6T3lcjQcrd/?node-id=22978-143674)
- [The bar while sharing](https://www.figma.com/design/RfUt2E2bkp0b6T3lcjQcrd/?node-id=22722-165627)

*Built. The picture is still to come.*

