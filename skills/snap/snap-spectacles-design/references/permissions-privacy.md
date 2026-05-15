---
name: snap-spectacles-design-permissions-privacy
summary: Designing permission flows that don't repel users — and the privacy disclosures Snap requires.
metadata:
  internal: true
---

# Permissions and privacy (design)

## Concept

Every permission your lens requests is a moment when the user can quit. A lens that asks for camera + mic + location + BLE on first run, with no explanation, loses most users. A lens that asks for one permission at a time with clear "why" wins them back. Privacy disclosure is also a publishing requirement, not optional.

## How Snap provides it

Per <https://developers.snap.com/spectacles/permissions-privacy>:

The platform requires:

- Permissions declared explicitly in project settings.
- User-facing prompts on first run for each granted permission.
- Privacy practices honoured (no hidden data egress).
- Some categories require Experimental flag (see [[../snap-spectacles-build/references/release-channels]]).

### Design rules for permission UX

**Explain before prompt.**

Show the user a screen with "Here's why we need camera access" *before* triggering the system prompt. Users grant when they understand; deny when surprised.

**One permission per moment.**

Don't stack permissions. Camera now; mic when they reach a voice feature; location when they reach a location feature.

**Show what happens if denied.**

If the user denies, your lens should still load and function in a reduced state. Tell them what's available without the grant.

**Provide a re-grant path.**

Snap OS doesn't let your lens re-prompt for denied permissions. Tell users they can grant via device settings if they change their mind.

### Privacy disclosures

For each data flow that leaves the device:

- Tell the user what's collected (camera frames, voice, location, etc.).
- Tell the user where it goes (your backend, RSG, third-party).
- Tell the user how long it persists.
- Provide a delete path (if applicable).

This goes in your lens description in My Lenses (see [[publishing-checklist]]) and may need to appear in-lens too for sensitive data.

### Common patterns

**Camera-using lens:**

> "This lens uses the camera to recognize objects. Frames stay on your glasses unless you tap 'send to AI' — then they go to our server for analysis."

**Voice-using lens:**

> "This lens listens when you say 'Hey [name]'. Your voice is processed on the glasses; no audio leaves the device."

**Location-using lens:**

> "This lens shows AR labels based on your location. We use your GPS but never store it."

### What's not OK

- Hidden permission requests at unexpected moments.
- Permissions that don't match the lens's stated purpose.
- Data collection not disclosed.
- Workarounds that bypass the platform's permission system.

These will fail [[lens-approval]].

## The transferable pattern

Permission-flow UX is universal:

- iOS / Android apps follow the same "explain → prompt → fallback" pattern.
- Vision Pro apps require detailed privacy declarations.
- Spectacles is similar.

Three rules:

1. **Explain before prompting.**
2. **One at a time.**
3. **Disclose what leaves the device.**

## Apply to your app

- For each permission, do you have an explanation screen?
- Does your lens work (in reduced form) when permissions are denied?
- Is your data-flow disclosure clear in the lens description?

## See also

[[publishing-checklist]] · [[lens-approval]] · [[../snap-spectacles-build/references/permissions-flow]]
