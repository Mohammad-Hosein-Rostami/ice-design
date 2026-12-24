# Signing in on a phone: messages when it is refused, and "sign in again"

[All sections](../../README.md) › [Phone apps](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · After launch

What a person reads when signing in, a code, a new password or a new account is refused, and when their sign-in ends while they use the app. iPhone shows a red ICE toast at the top, and red text under a field that is filled in wrongly. Android shows the phone's own grey message.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Signing%20in%20on%20a%20phone%3A%20messages%20when%20it%20is%20refused%2C%20and%20%22sign%20in%20again%22&part=Signing%20in%20on%20a%20phone%3A%20messages%20when%20it%20is%20refused%2C%20and%20%22sign%20in%20again%22)

> We read this in the apps; we have not looked at it on a phone. We looked for a frame by name only. If you already drew it, tell us where.

Small: short messages and texts. It is also on the [quick check page](../../quick-check/phone-apps.md) of this section.

## Texts and states to check

- Sign-in form, fields, iPhone: "Email is required", "Please enter a valid email address"
- Sign-in refused, iPhone: "Invalid email/phone or password", "Email not verified", "MFA is currently unavailable", "An unexpected error occurred", "Internal server error. Please try again later"
- Sign-in refused, Android: "Enter a valid email address.", "Email is not verified yet. Please open the link in your email, then tap Verify.", "Network error", "Unexpected error", or only "HTTP" with a number
- Asked for a new password, Android: "If an account exists for that email, a reset link has been sent. Open the link from your email to create a new password." A second text says that the link must open in the app; it uses a technical word and needs plain ones
- New password, iPhone: "Password doesn't meet all requirements", "Passwords don't match"
- Sign-up form refused, iPhone: "Cannot connect to server. Please check your internet connection", one "is required" line for each empty field, a line for an account that exists already and one for a weak password. Android: "Network error" or "Unexpected error"
- Signed out while using the app, iPhone: "Your session expired. Please sign in again." in ICE Calls, "Unauthorized - Please login again" on other pages
- Signed out, something needs a sign-in, iPhone: "Please sign in to pick attendees.", "Please sign in to schedule a meeting.", "Please sign in to see your calendar.", "Sign in to ICE Calls first"
- Signed out, Android: no words yet

## Rules the design must follow

- The phone apps come after the web launch.
- We suggest: both apps and the website use the same words, because the website already has decided words for the same problems.
- A message about one field stands under that field.
- No code or number such as "HTTP" is shown to people.
- "Sign in again" is one message with one button.
- On the website, section "Shared pieces: one look for every small thing": see "Session ended: sign in again".
- On the website, section "Sign-in and sign-up": see "Error messages: sign-in, sign-up, new password, invitations", "Sign-in: problems with choosing or asking for a code", "New password: after asking, and when it is refused", "Sign-up: messages on the forms" and "Choosing a password: messages when it is refused".

## Questions for you

- What should a person see when their sign-in ends while they have unsaved work on the screen?

## Nearest frames in Figma (not this part itself)

- [Nearest frame: the section with sign-in on a phone](https://www.figma.com/design/RfUt2E2bkp0b6T3lcjQcrd/?node-id=45200-295320)

*Built. The picture is still to come.*

