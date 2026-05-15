---
name: snap-spectacles-mobile-kit-companion-app-pattern
summary: When to build a companion phone app — and when you can avoid it.
metadata:
  internal: true
---

# Companion app pattern

## Concept

A companion phone app pairs with your Spectacles lens, offloading work the lens can't do well — heavy compute, network requests, text input, long-form display. The pattern is powerful but expensive: now you're shipping two apps (lens + phone), not one. Decide before you start.

## How Snap provides it

The reference patterns are in the BLE samples plus the Spectacles Mobile Kit getting-started. There's no single "official" companion-app template; you build it yourself with Mobile Kit's protocol.

### When a companion is the right answer

- **Text input.** Spectacles can't easily type; the phone can.
- **Long-form configuration.** Settings screens that don't fit on glasses.
- **Heavy compute.** ASR, LLM-on-device, model inference too big for Spectacles.
- **Persistent state UX.** A history / list view the user reviews later.
- **Push notifications.** Spectacles doesn't notify in the way phones do.
- **Map UI.** A full pinch-zoom map is a phone affair.

### When it's overkill

- **One-time configuration.** Use a web URL or QR code.
- **Personal-only use.** Your single user can configure once.
- **Lens is fully self-contained.** No external compute / data needed.

### The hidden costs

- Two apps to develop, two app-store flows.
- Two test cycles, two release cadences.
- Cross-platform: iOS *and* Android companion, plus the lens.
- Onboarding: user has to install both.

### Onboarding flow

The first time a user runs your lens, they typically don't have your companion app:

1. Lens detects no companion present.
2. Show in-lens message: "Install [your app] on your phone to continue."
3. Provide a Snapcode / link to phone-app install.
4. User installs companion, opens it.
5. Pairing happens (some combination of in-lens code entry, scanning a QR shown on phone, etc.).
6. Now connected; lens proceeds.

Each step has friction. Test the full path on a fresh device before claiming "it works."

### Alternatives to a companion

- **Web companion** — your lens hands the user a URL to open on their phone. Web pages work everywhere; no app-store distribution.
- **Snap Cloud / RSG** — for compute / data needs, your backend may replace the companion.
- **No companion** — sometimes the answer is "just don't need it."

### The "always-on" companion

Some lenses assume the companion app runs in the background continuously. This is fragile — phone OS kills background processes. Design for the companion needing to be in the foreground (or use OS-blessed background modes that have their own constraints).

## The transferable pattern

Companion apps for wearables are the norm:

- Apple Watch + iPhone.
- Quest + Meta companion app.
- Brilliant Frame + paired phone.
- Spectacles + (your) companion.

Three rules:

1. **Avoid it if you can.** Doubles your surface area.
2. **Onboarding is the hardest part.** Design the install flow first.
3. **Don't rely on background processes.** Phones kill them.

## Apply to your app

- Do you need a companion, or can web / cloud / lens-only do the job?
- If yes, who builds and maintains the phone-side?
- What's your onboarding flow for a brand-new user?

## See also

[[mobile-kit-setup]] · [[mobile-to-lens-bridge]] · [[sensor-passthrough]]
