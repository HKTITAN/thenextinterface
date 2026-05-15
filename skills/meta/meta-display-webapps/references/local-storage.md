---
name: meta-display-webapps-local-storage
summary: Web Storage on MRBD — localStorage and sessionStorage, 5 MB each, the only on-glasses persistence.
metadata:
  internal: true
---

# Local storage

## Concept

Web Apps can persist state on the glasses through standard Web Storage APIs. There is no IndexedDB, no service worker (no offline support yet — see [[unsupported-apis]]), no `localFileSystem`. `localStorage` and `sessionStorage` are it; both are capped at 5 MB.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/webapps/build/>:

- **`localStorage`** — survives across sessions. 5 MB cap.
- **`sessionStorage`** — cleared when the app closes. 5 MB cap.
- Standard methods: `setItem(key, value)`, `getItem(key)`, `removeItem(key)`, `clear()`.
- "Use JSON for structured data" — both stores hold strings, so anything non-string round-trips through `JSON.stringify` / `JSON.parse`.

What's not available:

- **IndexedDB** — not currently exposed.
- **`navigator.storage` quota APIs** — not currently exposed.
- **Service workers / Cache API** — Web Apps have no offline support.
- **Cookies** — same-origin only at best; the app loads from one HTTPS URL, so cookies behave as on any single-origin web page.

### Sizing tips

- 5 MB is plenty for preferences, recent state, and small caches.
- Encoding overhead: JSON.stringify on a 1 MB object often yields ~1.2-1.5 MB of string after JSON serialisation. Budget conservatively.
- If your app needs 50 MB of state, persist server-side and keep the glasses-side store as a thin cache.

## The transferable pattern

When a wearable runtime offers minimal persistence, the architecture pattern is **stateless on-device, source-of-truth off-device**:

1. The on-glasses app holds short-lived state, preferences, and a cache.
2. The canonical store lives at your backend (or on the paired phone, if the platform exposes one).
3. The app reconciles on every cold start.

This applies on Brilliant Frame (a few KB of flash storage), Snap Spectacles (limited persistence beyond a lens session), and most browser-backed glasses runtimes.

## Apply to your app

- What is the smallest set of data your app *must* have on-glasses for first paint? That's your localStorage cache.
- What's your authoritative source of truth? Server, phone, or device? Have you decided?
- Are you accidentally storing PII or auth tokens in `localStorage`? Audit; this is shared with any future Web App that loads at the same origin.

## See also

[[unsupported-apis]] · [[https-deployment]] · [[geolocation]]
