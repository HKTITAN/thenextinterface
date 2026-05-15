---
name: meta-display-webapps-unsupported-apis
summary: What Web Apps on MRBD do NOT yet support — the explicit feature gaps that bite plans.
metadata:
  internal: true
---

# Unsupported APIs (as of 2026-05)

## Concept

Meta explicitly lists capabilities that Web Apps do not yet support. Building around them is the most common avoidable failure — developers infer "it's a browser, so it has X" and discover late that X is not exposed. Read this list before you architect.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/webapps/build/> (verbatim list):

> Web Apps do **not** yet support:
> - Camera
> - Microphone
> - Text Input
> - Offline Support
> - Notifications
> - Back Navigation

Also explicitly called out elsewhere on the same page:

- "no continuous cursor support for Web Apps"
- "SVGs are not supported" (for app icons; see [[app-icons]])
- Voice input is not exposed to the page (Meta AI handles voice at the system layer; see [[../meta-wearables/references/voice-input]]).

### Implications

- **Camera / microphone** — if your app's value is "look at this and we'll analyse it" or "say this and we'll act," you cannot ship it as a Web App. Use [[../meta-wearables-dat/SKILL]] for camera; voice has no current path.
- **Text input** — no soft keyboard, no `<input type="text">` semantic input. If you need a string from the user, source it from voice in DAT or from the paired phone via your backend.
- **Offline support** — service workers and Cache API are not available. Every app reload requires HTTPS reachability.
- **Notifications** — no Web Notifications API. System-level Meta AI notifications are not surfacable to your app.
- **Back navigation** — there's no browser-level back button. The Escape key (back gesture on glasses) is delivered to your page; you implement "back" yourself.

## The transferable pattern

A "browser on a wearable" is almost never a full desktop-class browser. Vendors trim aggressively for power, attention, and platform constraints. The pattern across vendors:

1. **Assume nothing.** Read the explicit "not supported" list.
2. **Verify by trying** — features that look supported sometimes fail silently. A `try { ... } catch (e) { fallback }` around the surface API is cheap insurance.
3. **Treat missing features as load-bearing assumptions, not nice-to-haves.** A missing camera changes the entire app.

## Apply to your app

- Walk through your feature list and mark each as "needs an unsupported API," "needs a workaround," or "fine."
- For the "needs unsupported API" features — is there a phone-side or backend workaround, or do you switch paths (DAT, deferral to 2026, port to another vendor)?
- Are you assuming offline tolerance anywhere? Remove that assumption from your architecture.

## See also

[[https-deployment]] · [[app-icons]] · [[../meta-wearables/references/voice-input]] · [[../meta-wearables-dat/SKILL]]
