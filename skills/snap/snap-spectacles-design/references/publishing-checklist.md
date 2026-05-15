---
name: snap-spectacles-design-publishing-checklist
summary: Pre-submission audit — what to check before pressing Publish in My Lenses.
metadata:
  internal: true
---

# Publishing checklist

## Concept

The moment before you press Publish is the last cheap chance to catch issues. Lens review is not free in time — rejected submissions burn days. Walk this checklist before every submission.

## How Snap provides it

The full submission requirements live at <https://developers.snap.com/spectacles/permissions-privacy> and the My Lenses portal documentation; this is the operational checklist.

### Pre-submission audit

**Performance:**

- [ ] Sustained 60 fps on device for the typical scene.
- [ ] No frame drops below 45 fps even at peak load.
- [ ] Profiled on device, not just in editor (see [[profiling]]).
- [ ] Draw-call count within budget (see [[draw-call-budget]]).
- [ ] No GPU / CPU spikes on transitions.

**Comfort:**

- [ ] Tested for 10+ minutes; no eye strain or motion-sickness reports.
- [ ] No head-locked content longer than ~2 seconds at a time.
- [ ] Body-locked content smoothed.
- [ ] FOV safe zone respected.
- [ ] Text at or above legibility floors.

**Permissions:**

- [ ] Every permission declared and justified.
- [ ] Each permission explained to the user before prompt.
- [ ] Lens functions in degraded mode if permissions denied.

**Privacy:**

- [ ] Data flows documented in lens description.
- [ ] No hidden data egress.
- [ ] Sensitive features (camera streaming, mic) explicitly disclosed.

**Robustness:**

- [ ] Tested with hand-tracking lost (sunlight, gloves).
- [ ] Tested with BLE disconnected (if relevant).
- [ ] Tested with network unavailable.
- [ ] Tested with permissions denied.
- [ ] Tested wearing glasses while walking (motion safety; see [[motion-comfort]]).

**Metadata:**

- [ ] Lens title clear and descriptive.
- [ ] Lens description explains what it does + permissions + data flows.
- [ ] Preview imagery accurate (no misleading screenshots).
- [ ] Category / tags set correctly in My Lenses.

**Content:**

- [ ] No content prohibited by Snap's policies (verify current list).
- [ ] Brand assets used appropriately (don't reuse Snap's marks without permission).
- [ ] Accessibility considered (high contrast, audio cues, text size).

**Experimental:**

- [ ] If using Experimental APIs, the lens is marked experimental.
- [ ] You've checked whether any Experimental APIs you depend on have graduated.

### Common review-fail reasons

- Performance below floor.
- Permissions requested but not used (over-claiming).
- Permissions used but not disclosed.
- Misleading metadata.
- Crashes / errors in basic flows.
- Inappropriate content.

### The day before publish

- Run the full smoke-test path from a clean install.
- Profile on device one more time.
- Re-read the lens description aloud — does it accurately describe the lens?
- Show a non-team-member; do they understand what the lens does?

## The transferable pattern

Pre-submission checklists exist on every app platform:

- iOS / App Store Review Guidelines.
- Vision Pro / VisionOS app review.
- Quest Store review.

Three rules:

1. **Test on a clean device.** Your dev device has accumulated state.
2. **Profile late, not early.** Final binary matters.
3. **Read your own description as a user.** It should match the lens.

## Apply to your app

- Have you walked this checklist for your current build?
- What's your dev-vs-clean-device test cadence?
- Is your description accurate from a stranger's perspective?

## See also

[[lens-approval]] · [[permissions-privacy]] · [[../snap-spectacles-build/references/my-lenses-portal]]
