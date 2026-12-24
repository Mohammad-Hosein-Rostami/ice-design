# Sign-in: problems with choosing or asking for a code

[All sections](../../README.md) › [Sign-in and sign-up](README.md)

**🟡 Partly from Figma: the states listed here are ours**

**Please redesign** · Built with our own simple design · Needed for launch

After the password, a person chooses where the sign-in code goes and types it. These are the messages when that does not work.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Sign-in%3A%20problems%20with%20choosing%20or%20asking%20for%20a%20code&part=ICE-01.63.33%20Sign-in%3A%20problems%20with%20choosing%20or%20asking%20for%20a%20code)

> The product owner chose this on purpose: the Phone choice is hidden until text messages work. Figma draws 5 boxes for the code; ours are 6. Built today: the code step says "We've sent a Code on your Email [email]" and "Resend Code in 53 Second".

Small: short messages and texts. It is also on the [quick check page](../../quick-check/sign-in-and-sign-up.md) of this section.

## Texts and states to check

- The code step: "We’ve sent a Code to your Email [email]", "Resend Code in [n] seconds", then "Resend Code"
- Nothing chosen: "Choose where to send your code."
- Choice not possible: "That option is not available yet. Choose another one."
- No codes now: "We can't send sign-in codes right now. Please try again later."
- Asked too soon: "Please wait [n] seconds before asking for another code."
- Code too short: "Enter the 6-digit code."
- Empty email form: "Enter your email address and password."
- Empty phone form, for later: "Enter your phone number and password."
- Choose where the code goes, with only Email
- Each case on a phone too

## Rules the design must follow

- A code has 6 digits, so there are 6 boxes.
- The Phone choice is hidden until text messages work.
- A message about a field stands under that field; a message about the whole step stands above the form.
- Uses the shared look of the section Shared pieces.

## In Figma

- [The sign-in page](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8169-218982)
- [Choose where the code goes](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8169-219146)
- [Enter the code](https://www.figma.com/design/i6IW08mfaxOUOBQTw4MRJH/?node-id=8169-219180)

## What it looks like today

**After the password, the person chooses where the sign-in code goes: Email can be chosen, Phone is marked "Unavailable".** (computer)

<img src="../../pictures/sign-in-and-sign-up/sign-in-code-problems-01-computer.png" alt="After the password, the person chooses where the sign-in code goes: Email can be chosen, Phone is marked 'Unavailable'.">

**The code step of sign-in: six empty boxes for the code and a line that counts down to "Resend Code".** (computer)

<img src="../../pictures/sign-in-and-sign-up/sign-in-code-problems-02-computer.png" alt="The code step of sign-in: six empty boxes for the code and a line that counts down to 'Resend Code'.">

**The code step with the countdown to send the code again.** (computer)

<img src="../../pictures/sign-in-and-sign-up/sign-in-code-problems-03-computer.png" alt="The code step with the countdown to send the code again.">

**The code step with the countdown to send the code again.** (phone)

<img src="../../pictures/sign-in-and-sign-up/sign-in-code-problems-04-phone.png" alt="The code step with the countdown to send the code again." width="300">

**The code is too short: "Enter the 6-digit code."** (computer)

<img src="../../pictures/sign-in-and-sign-up/sign-in-code-problems-05-computer.png" alt="The code is too short: 'Enter the 6-digit code.'">

**No way to get the code was chosen.** (computer)

<img src="../../pictures/sign-in-and-sign-up/sign-in-code-problems-06-computer.png" alt="No way to get the code was chosen.">

**The chosen way is not possible yet.** (computer)

<img src="../../pictures/sign-in-and-sign-up/sign-in-code-problems-07-computer.png" alt="The chosen way is not possible yet.">

**Codes cannot be sent right now.** (computer)

<img src="../../pictures/sign-in-and-sign-up/sign-in-code-problems-08-computer.png" alt="Codes cannot be sent right now.">

---
<sub>Our list number: ICE-01.63.33, ICE-01.07.74</sub>
