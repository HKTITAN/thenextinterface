---
name: meta-display-webapps-developer-mode-test
summary: Enabling Developer Mode in the Meta AI app, adding a Web App URL, and sharing with up to 100 testers.
metadata:
  internal: true
---

# Developer Mode and on-device testing

## Concept

Web Apps don't get installed — they get loaded by URL through a special path in the Meta AI app that only appears when Developer Mode is on. This is also the path for sharing your dev URL with testers. Knowing the click-path saves real time when onboarding a new contributor.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/webapps/setup/> and <https://wearables.developer.meta.com/docs/develop/webapps/test/>:

### Enable Developer Mode

1. Open the Meta AI app on the paired iOS / Android device.
2. Settings → App Info.
3. Tap the version number five times.
4. A pop-up appears; tap **Enable**.

The setting persists across sessions. There is no separate "disable" flow — only re-tapping the version five times toggles it.

### Add a Web App

5. Meta AI app → App Settings → App Connections → **Web Apps** → **Add a Web App**.
6. Enter an app name and the HTTPS URL.
7. Connect — the glasses will load the URL.

### Share with testers

8. In App Settings for your Web App, use **Share link**.
9. Testers open the link on their phone (with their Meta AI app installed and connected to their own MRBD), follow the flow, and add your Web App to their glasses.

### Distribution cap

- Up to 100 testers per share link (matches the DAT release-channel cap as of 2026-05).
- The link is HTTPS-protected; protection beyond that is at your hosting layer.

### Cross-device dev loop

Per the test docs:

- "If you use Chrome debugging tools, set the viewport to 600×600 px."
- Test in any desktop or mobile browser before the on-glasses pass.
- On-glasses interactions: up/down/left/right swipes, index pinch / tap, middle-pinch system menu.

### Video recording

Display recording is available either from the Meta AI app's Devices section or from the glasses themselves — useful for filing bug reports.

## The transferable pattern

For pre-GA glasses platforms, the developer-mode flow is the on-ramp for everything: testing, sharing, and beta distribution. Three rules:

1. **Document the exact click-path.** Vendors change UI labels; pin the version date.
2. **Treat the tester cap as a planning constraint.** 100 testers is enough for a closed beta, not for a launch.
3. **Use the Share-link channel for product feedback even after broader rollout.** The closeness to your audience is part of the early-platform value.

The same pattern appears on Snap (My Lenses portal), Brilliant (Frame Studio web), and any wearable platform still in preview.

## Apply to your app

- Have you documented the Developer Mode click-path for your team in your own README?
- Where in your build / deploy flow does a new URL get added to MRBD? Manual today; could it be a CI artifact later?
- Have you used Share-link distribution yet? It's the fastest way to get real-user feedback on the additive-display constraints you might be missing.

## See also

[[https-deployment]] · [[../meta-wearables/references/dev-preview-status]] · [[../meta-wearables/references/distribution-2026]]
