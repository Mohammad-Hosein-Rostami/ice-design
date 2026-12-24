# Verify your email: sending it again

[All sections](../../README.md) › [Sign-in and sign-up](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

After sign-up a page tells the person to check their inbox. They can ask for the email again.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Verify%20your%20email%3A%20sending%20it%20again&part=Verify%20your%20email%3A%20sending%20it%20again)

> Figma draws the countdown. The failed, waiting and unknown-mail-service states are ours. Built today: "Sending email…", "Email has been Resent Successfully" and "We could not send the email. Try again." show on phones only. On a computer the page loads again and says "If this email belongs to an account that still needs verifying, we sent a new link."

## Screens and states to draw

- The page: "Verify your Email Address", "Didn’t get the Email?", "Resend"
- Sending: "Sending email…"
- Waiting: "Resend available in [time]"
- Toast: "Email has been Resent Successfully"
- Sent, after typing the address again: "If this email belongs to an account that still needs verifying, we sent a new link."
- Asked too soon: "Please wait [time] before asking for another link."
- Failed: "We could not send the email. Try again."
- We know the mail service: button "Go to [mail service]"
- We do not know it: "Open your inbox and select the verification link."
- Each case on a phone too

## Rules the design must follow

- Resend has a waiting time.
- Uses the shared look of the section Shared pieces.

## In Figma

- [Sending again, drawn for a phone](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=7608-219076)
- [The written rule for sending again](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8169-222661)

## What it looks like today

**We know the mail service: "Go to Gmail", with the wait before sending again.** (computer)

<img src="../../pictures/sign-in-and-sign-up/verify-email-send-again-01-computer.png" alt="We know the mail service: 'Go to Gmail', with the wait before sending again.">

**We know the mail service: "Go to Gmail", with the wait before sending again.** (phone)

<img src="../../pictures/sign-in-and-sign-up/verify-email-send-again-02-phone.png" alt="We know the mail service: 'Go to Gmail', with the wait before sending again." width="300">

**We do not know the mail service: "Open your inbox".** (computer)

<img src="../../pictures/sign-in-and-sign-up/verify-email-send-again-03-computer.png" alt="We do not know the mail service: 'Open your inbox'.">

**The wait is over: "Resend".** (phone)

<img src="../../pictures/sign-in-and-sign-up/verify-email-send-again-04-phone.png" alt="The wait is over: 'Resend'." width="300">

**A new link was sent.** (computer)

<img src="../../pictures/sign-in-and-sign-up/verify-email-send-again-05-computer.png" alt="A new link was sent.">

**On a phone: "Sending email…".** (phone)

<img src="../../pictures/sign-in-and-sign-up/verify-email-send-again-06-phone.png" alt="On a phone: 'Sending email…'." width="300">

**On a phone: the message "Email has been Resent Successfully".** (phone)

<img src="../../pictures/sign-in-and-sign-up/verify-email-send-again-07-phone.png" alt="On a phone: the message 'Email has been Resent Successfully'." width="300">

**On a phone: the email could not be sent.** (phone)

<img src="../../pictures/sign-in-and-sign-up/verify-email-send-again-08-phone.png" alt="On a phone: the email could not be sent." width="300">

