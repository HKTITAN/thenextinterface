---
name: snap-spectacles-build-my-lenses-portal
summary: My Lenses portal — Snap's developer surface for managing lenses, sharing with users, and seeing performance data.
metadata:
  internal: true
---

# My Lenses portal

## Concept

After your lens is on a device, the next surface you'll spend time in is **My Lenses** at <https://my-lenses.snapchat.com>. It's Snap's developer-facing dashboard for managing lens listings, sharing with users (Snapcode), and seeing post-publish stats. For Spectacles-only lenses, the surface is narrower than for general Snapchat lenses, but the publishing flow is the same.

## How Snap provides it

### Where it lives

- Web app: <https://my-lenses.snapchat.com>
- Sign in with Snap Kit credentials (the same account paired with Lens Studio).

### What you do here

- **Upload a published lens.** Lens Studio's Publish flow pushes to My Lenses.
- **Edit lens metadata.** Title, description, preview imagery.
- **Share via Snapcode.** Snap's QR-style identifier; users scan it in Snapchat to add the lens.
- **Set device targets.** Spectacles-only vs Snapchat mobile vs both.
- **See performance.** Crash rates, performance issues — Snap surfaces some metrics post-publish.

### Spectacles-specific vs general Snapchat lenses

- **General Snapchat lenses** also live here — Spectacles lenses are a subset.
- The Spectacles-only path doesn't include the standard mobile-lens distribution; it's the developer-distribution surface today.
- For consumer Specs launch in 2026, this surface is likely to evolve.

### Sharing during development

Two paths for getting a lens onto a teammate's Spectacles before it's "published":

1. **Direct push** — the teammate's dev machine pulls the project from version control and pushes via [[deploy-to-device]].
2. **Snapcode share** — publish a private / unlisted lens via My Lenses; share the Snapcode with the teammate; they add it on their Spectacles.

For closed-tester loops, Snapcode share is faster.

### Distribution caps

- Personal lenses you publish are visible only to you by default.
- Unlisted lenses are accessible via Snapcode but not discoverable.
- Public lenses go through Snap's review pipeline.

The review pipeline takes time and can reject lenses for content / performance / privacy reasons. Read the [Spectacles Submission Requirements](https://developers.snap.com/spectacles/permissions-privacy) before submitting; details change.

## The transferable pattern

Vendor-hosted distribution portals for wearable apps are a near-universal pattern:

- Meta: Wearables Developer Center + release channels (see [[../../meta/meta-wearables-dat/references/release-channels]]).
- Snap: My Lenses + Spectacles flow.
- Apple visionOS: App Store Connect.
- Brilliant: Frame Studio.

The same hygiene applies:

1. **Metadata matters early.** Title / description / preview imagery shape discoverability.
2. **Test with the share flow** before public publish. Friction in onboarding kills downloads.
3. **Watch the review pipeline timeline** — it's not zero.

## Apply to your app

- Have you logged in to <https://my-lenses.snapchat.com> and seen what your unlisted lens looks like?
- Does your lens have a snappy preview image and one-sentence description? That's what users see.
- Are you ready for the review process when you publish, or are you submitting blind?

## See also

[[deploy-to-device]] · [[release-channels]] · [[permissions-flow]] · [[../snap-spectacles-design/SKILL]]
