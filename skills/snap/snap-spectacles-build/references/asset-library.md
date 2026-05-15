---
name: snap-spectacles-build-asset-library
summary: Asset Library — where Spectacles frameworks live, how packages install, and the per-Lens Studio version pinning.
metadata:
  internal: true
---

# Asset Library

## Concept

Lens Studio's Asset Library is the package manager for Spectacles development. SIK, Sync Kit, UI Kit, Navigation Kit, Mobile Kit — they all live here. Installing one drops a folder into your project, copies prefabs into your scene options, and pins a version. Knowing what's in the library and how versioning works saves real time.

## How Snap provides it

### Where to find it

`Window` → `Asset Library` inside Lens Studio. Browse or search.

### Spectacles-targeted packages

Browse by tab or filter for "Spectacles." The frameworks documented at <https://developers.snap.com/spectacles/home>:

- Spectacles Interaction Kit (SIK) — interactions.
- Spectacles UI Kit — buttons, sliders, containers.
- Spectacles Sync Kit — multiplayer.
- Spectacles Mobile Kit — phone companion + BLE.
- Spectacles Navigation Kit — navigation.
- Auth Kit — authentication.
- Commerce Kit (closed beta) — payments.

Plus utility packages: Asset Library has additional helpers, sample prefabs, particle libraries.

### Installing a package

1. Click the package in the Asset Library.
2. Click "Install".
3. The package downloads, extracts into your project, and adds prefabs you can drag into the scene.

The package directory is committed to your project on disk. Treat the installed package as part of your project — don't expect it to auto-update.

### Updating a package

- The Asset Library shows the available version.
- "Update" downloads the newer version and overwrites the project's copy.
- **Read the release notes first.** Major-version updates can break script-component references.

### Per-Lens-Studio version pinning

Some packages require minimum Lens Studio versions (e.g., Sync Kit needs Lens Studio 5.4+). The Asset Library greys out incompatible packages or warns at install time.

### Common failure modes

- **Updating mid-project** without reading release notes → broken script references.
- **Different teammates on different package versions** → "works on my machine."
- **Removing a package** without un-wiring its prefabs first → broken script references propagate through the scene.

### Recommended hygiene

- Document installed package versions in your README.
- Update packages between feature cycles, not mid-feature.
- After updating, do a clean compile and a smoke-test pass before merging.

## The transferable pattern

In-editor package managers (Unity Package Manager, Lens Studio Asset Library, Reality Composer Pro asset library) share these rules:

1. **Treat installed packages as project source.** They're not invisible dependencies.
2. **Update with intent.** Major-version updates can break, like any dependency.
3. **Document versions externally** to avoid drift.

## Apply to your app

- Does your README list the installed packages with versions?
- Have you updated a framework recently? Did you run a smoke test after?
- Is everyone on your team on the same package version?

## See also

[[lens-studio-5]] · [[../snap-spectacles-sik/SKILL]] · [[../snap-spectacles-sync/SKILL]] · [[../snap-spectacles-mobile-kit/SKILL]]
