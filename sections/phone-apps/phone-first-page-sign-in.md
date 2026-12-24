# Signing in: the first page, and the way to the browser and back

[All sections](../../README.md) › [Phone apps](README.md)

**🟠 Not from Figma: our own design**

**Please redesign** · Built with our own simple design · After launch

The first page of the Android app when nobody is signed in. The person goes on with a saved account, signs in or makes an account in the phone's browser, or uses the forms inside the app. The iPhone app has no such page: it opens the drawn sign-in form.

### [➡️ Answer about this part](https://github.com/Mohammad-Hosein-Rostami/ice-design/issues/new?template=answer.yml&title=Signing%20in%3A%20the%20first%20page%2C%20and%20the%20way%20to%20the%20browser%20and%20back&part=ICE-01.14.01%20Signing%20in%3A%20the%20first%20page%2C%20and%20the%20way%20to%20the%20browser%20and%20back)

> It is not confirmed yet that both apps use the browser. We read this in the apps; we have not looked at it on a phone. We looked for a frame by name only. If you already drew it, tell us where.

## Screens and states to draw

- First page, no saved account: "Welcome to ICE" / "Choose how to sign in. Your OAuth password stays in the browser.", with "Sign in with OAuth", "Create Account" and "Use in-app login / register"
- First page, with a saved account: "A saved OAuth session is on this device. Continue with it, sign in as someone else, or use in-app login.", with "Continue with current OAuth account" and "Sign in as a different OAuth user"
- Other texts of this page: "Sign In", "Use in-app login", "Create account in-app", and the last line "Pick an option on every launch — no automatic sign-in"
- The link "Use browser sign-in" on the form inside the app
- While the browser opens: "Opening ICE sign-in…"
- Back in the app without signing in: "Sign-in was not completed"
- Back in the app, but signing in failed: needs a plain text; today it is a technical one
- The same steps on iPhone (not built)

## Rules the design must follow

- The phone apps come after the web launch.
- Planned: both apps open ICE's own sign-in page in the phone's browser, and then come back to the app.
- With the browser there is one sign-in for the website and the apps, and nobody types a password inside the app.
- The word "OAuth" means nothing to people. The page needs plain words.
- In the browser, a page asks whether the app may use the person's ICE account. That page has its own part.
- On the website, section "Sign-in and sign-up": see "Permission page for the phone apps".

## Questions for you

- How should the page look with as few choices as possible, for example one "Sign in" button and one "Create account" button?

## Nearest frames in Figma (not this part itself)

- [Nearest frame: the drawn sign-in form. It has no page to choose how to sign in](https://www.figma.com/design/RfUt2E2bkp0b6T3lcjQcrd/?node-id=45200-295320)

*Built. The picture is still to come.*

---
<sub>Our list number: ICE-01.14.01</sub>
