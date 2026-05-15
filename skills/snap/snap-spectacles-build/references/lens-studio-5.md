---
name: snap-spectacles-build-lens-studio-5
summary: Lens Studio 5 — the editor, version requirements, project creation, and where Spectacles features actually live.
metadata:
  internal: true
---

# Lens Studio 5

## Concept

Lens Studio is the editor; every Spectacles lens is a Lens Studio project. The version matters more than developers expect because Snap ships Spectacles-only features through Lens Studio updates, and a couple of frameworks (notably Sync Kit) require explicit minimums.

## How Snap provides it

Per the Snap dev hub (<https://developers.snap.com/spectacles/home>) and the Lens Studio download page (<https://ar.snap.com/spectacles>):

- **Current track:** Lens Studio 5.x.
- **Spectacles-specific minimums:**
  - Sync Kit getting-started requires Lens Studio v5.4 or later.
  - Other frameworks pin per-version minimums; check each framework's getting-started page.

### Download

- macOS and Windows builds.
- One install per machine; the editor auto-updates with prompts.
- No headless / CI build (you can't build a `.lens` artifact from a command line as of 2026-05).

### Creating a project

- File → New Project.
- Pick a Spectacles template (template list varies by Lens Studio version).
- Project files live on disk as a directory; the editor saves frequently.

### Where Spectacles features live in the editor

- **Asset Library** (Window → Asset Library) — frameworks live here. Search "Spectacles" to find SIK, Sync Kit, UI Kit, etc.
- **Preview Panel** — Spectacles simulation mode lives at the bottom of the preview area.
- **Settings → Device Type Override** — switch to Spectacles when you want APIs without the simulated render.
- **Logger** — bottom panel for `print()` output during preview and device runs.

### Version-pinning your team

Lens Studio doesn't have a project-level version-pin file. Conventions for keeping a team on the same version:

- Document the version in your project README.
- Use the editor's "About" dialog (Help → About) to check.
- When a project breaks on a teammate's machine, version mismatch is usually the first hypothesis.

## The transferable pattern

Editor-mediated wearable platforms (Lens Studio for Spectacles, Unity for Xreal/Quest, Reality Composer Pro for Vision Pro) have **editor version as a hidden dependency**. Three rules:

1. **Pin the editor version in your project README.** Save your teammates hours.
2. **Watch the framework getting-started minimums.** They drift.
3. **Don't update mid-project unless you have to.** Editor updates can change scene serialisation in subtle ways.

## Apply to your app

- What Lens Studio version are you on, and which version does your README require?
- Have you checked each framework's minimum against your current Lens Studio?
- Do you have a "known good" Lens Studio version that everyone on your team uses?

## See also

[[snap-os]] · [[asset-library]] · [[typescript-programming-model]]
