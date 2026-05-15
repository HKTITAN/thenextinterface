---
name: meta-wearables-dat-release-channels
summary: Up to 100 testers per release channel — Meta's developer-flow distribution path until App Store / Play Store opens.
metadata:
  internal: true
---

# Release channels

## Concept

DAT integrations distribute today through Meta's release-channel system: you publish a build, invite testers (up to 100), and they install your app through Meta's developer flow rather than Apple's TestFlight or Google's internal-testing. The 100-tester cap is the binding constraint on early-stage rollouts.

## How Meta provides it

From the Wearables FAQ (<https://developers.meta.com/wearables/faq/>) and DAT integration docs:

### What a release channel is

- A versioned build of your DAT integration.
- Linked to your `MWDAT` Application ID in the Wearables Developer Center.
- Testers are invited individually (typically by email or via a share link).

### Cap

- **Up to 100 testers per release channel** (as of 2026-05).
- Multiple channels per app (e.g., "alpha," "beta") are supported; each has its own cap.

### Tester onboarding

The tester:

1. Has your invite.
2. Has the Meta AI app installed and connected to their glasses.
3. Has Developer Mode enabled (in the Meta AI app — see [[../meta-display-webapps/references/developer-mode-test]] for the click-path; the path is the same regardless of build path).
4. Installs your build through Meta's flow (not through App Store / Play Store).

### Update cadence

You publish new builds to the channel; testers receive them through the same flow. There is no minimum-version enforcement Meta-side beyond what you set.

### Differences from TestFlight / Google Internal Test

- No App Store / Play Store metadata required.
- No App Review for each build.
- 100-tester cap is hard (TestFlight allows 10,000).
- Testers must be paired Meta AI users — there's no "any iPhone user" option.

### What this means for product launch plans

- If your audience is < 100 named users, you can fully ship today on release channels.
- If your audience is consumer-scale, the 100-cap is a hard blocker. Plan for the 2026 broader rollout.
- Either way, treat the release channel as a real distribution path, not a beta — it's your only path today and will continue to be useful for closed-group products even after broader rollout opens.

## The transferable pattern

Vendor-hosted distribution channels — running parallel to OS app stores — appear across the wearables landscape:

- Snap My Lenses portal (independent of Play / App Store).
- Brilliant Labs Noa / Frame Studio (independent).
- AugmentOS Manager app (independent of Play / App Store).

For each, the rules are similar: smaller audience caps, faster iteration than app review, no monetisation infrastructure. Treat them as the **distribution layer for the early platform**, not as a beta substitute.

## Apply to your app

- Who are your first 100 testers? Have you actually identified them, or are you launching to "the public"?
- Is your build-and-publish flow set up to push to a channel from CI? It should be by week two.
- What's your in-app build-version readout so testers can report which channel build they're on?

## See also

[[app-store-blockers]] · [[../meta-wearables/references/distribution-2026]] · [[../meta-wearables/references/dev-preview-status]] · [[../meta-display-webapps/references/developer-mode-test]]
