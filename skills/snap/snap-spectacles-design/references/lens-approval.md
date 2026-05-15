---
name: snap-spectacles-design-lens-approval
summary: Snap's lens review process — what reviewers look for, common rejection reasons, the appeal path.
metadata:
  internal: true
---

# Lens approval

## Concept

For public distribution, Spectacles lenses go through Snap's review process. The review is not perfunctory — reviewers actually wear the lens and evaluate it against published criteria. Rejected lenses get feedback; accepting feedback and resubmitting works. Treating rejection as "the system is broken" usually doesn't.

## How Snap provides it

The submission requirements live at <https://developers.snap.com/spectacles/permissions-privacy> and the My Lenses portal documentation; verify current criteria before submitting.

### What reviewers check

- **Performance.** Frame rate, responsiveness, stability.
- **Comfort.** Motion comfort, anchor choices, session usability.
- **Permissions.** Are requested permissions appropriate and disclosed?
- **Privacy.** Are data flows accurate to the description?
- **Content.** Inappropriate, misleading, or policy-violating content?
- **Functionality.** Does the lens do what its description claims?
- **Brand.** Are Snap's marks used appropriately?

### Review timeline

- Varies; can be days to weeks. Plan for the longer end.
- Don't submit a Friday and expect Monday.

### Common rejection reasons

1. **Performance below floor.** Frame drops, lag, crashes.
2. **Permissions / privacy mismatch.** Lens requests camera but doesn't disclose; claims something it doesn't do.
3. **Comfort issues.** Motion sickness in test, eye fatigue.
4. **Quality / polish.** Visual glitches, unfinished features, broken UI.
5. **Content policy.** Various categories.
6. **Misleading metadata.** Title or description doesn't match the lens.

### Responding to rejection

- **Read the rejection feedback.** It tells you what to fix.
- **Don't argue.** Even if you disagree, fix the surface issue.
- **Test the fix.** Don't resubmit blind.
- **Resubmit with notes.** Tell the reviewer what changed.

### Experimental lenses

Lenses using Experimental APIs may have a different review path or be restricted from broader distribution. Verify.

### After approval

- Lens appears publicly (per your visibility settings).
- Users discover via Snapcode, search, or your own promotion.
- Snap surfaces some performance metrics post-publish.

### Quality bar

The review bar rises over time as the platform matures. A lens that passed two months ago might not today. Stay current with the requirements docs.

### Pre-review self-test

Walk [[publishing-checklist]] before submitting. The single biggest cause of avoidable rejections is "didn't test on device for 20+ minutes."

## The transferable pattern

App-store review on every platform shares this shape:

- Apple App Store / Vision Pro: similar criteria.
- Quest Store: similar.
- Meta Wearables (when broader distribution opens): expected similar.

Three rules:

1. **Test like a reviewer would.** Wear it for 20+ minutes.
2. **Treat feedback as fact.** Fix the surface issue first.
3. **Stay current with policy docs.** They change.

## Apply to your app

- Have you read the submission requirements *today*?
- What's your pre-submission test routine?
- If rejected, what's your responding-with-fix turnaround?

## See also

[[publishing-checklist]] · [[permissions-privacy]] · [[../snap-spectacles-build/references/my-lenses-portal]]
