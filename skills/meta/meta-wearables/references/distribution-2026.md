---
name: meta-wearables-distribution-2026
summary: The path from "dev preview running locally" to "shipped to users" — channels, tester caps, and the 2026 broader-rollout signal.
metadata:
  internal: true
---

# Distribution in 2026

## Concept

A working app is not a shipping app. Meta's distribution story has hard caps today and a 2026 broader-rollout milestone that affects how you should architect for scale.

## How Meta provides it

What exists today (as of 2026-05):

- **DAT release channels** — Up to 100 testers per channel. Testers receive your build via Meta's developer flow, not App Store / Play Store. This is sufficient for closed beta and internal testing.
- **Web Apps share links** — From the Meta AI app's App Settings, the developer can generate a Share link to a Web App. The link is HTTPS-protected; testers add the app to their MRBD through the same Web Apps flow the developer uses.
- **Password-protected URLs for Web Apps** — Meta documents support for adding password protection to Web App URLs so testing isn't fully public. (Pattern: protect at your hosting layer; the glasses runtime loads the URL with browser-equivalent semantics.)
- **No App Store / Play Store path** — DAT-based iOS apps cannot currently publish to the App Store due to MFi program and privacy-manifest requirements. Meta has stated public publishing is coming in 2026.

What's announced for 2026:

- Broader public distribution opens during 2026. Specifics for each path (Web Apps, DAT iOS, DAT Android) vary; Meta has not published the exact gate-open dates.
- Oakley Meta Vanguard and broader MRBD distribution channels are expected.
- The Web Apps catalogue may evolve from share-link-only to a discovery surface inside the Meta AI app.

Source coverage:

- UploadVR / RoadtoVR on the DAT public preview and 2026 distribution intent.
- Wearables FAQ — <https://developers.meta.com/wearables/faq/>.

## The transferable pattern

For pre-GA platforms, design your distribution **for the eventual model**, not the current one:

- If the GA path is "an app store with discovery," your app's name, icon, and description matter — invest in them now even though no store exists today.
- If the GA path is "a directory inside the vendor's app," your screenshots and onboarding inside the share-link flow are dress rehearsals.
- If the GA path is "private channels only," your scaling story has to live outside the vendor's distribution — through your own website, your own auth.

Treat the 100-tester cap as a planning constraint, not a feature. If 100 testers is genuinely enough for your product (internal tooling, very narrow domain), you may not need to wait for broader rollout. If 100 testers is a death sentence (consumer app), the 2026 GA date *is* your launch date.

## Apply to your app

- What's your distribution model on day one of broader rollout — App Store, share link, vendor catalogue?
- Is 100 testers a workable cap for your current goal, or a blocker?
- What's the latest verified Meta statement on the broader-rollout date? Cite the URL + date in your build notes.

## See also

[[dev-preview-status]] · [[build-paths]] · [[version-dependencies]]
