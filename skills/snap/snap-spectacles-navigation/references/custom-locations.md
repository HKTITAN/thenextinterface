---
name: snap-spectacles-navigation-custom-locations
summary: Custom Locations — pre-map a real-world site, then anchor AR content at centimetre accuracy.
metadata:
  internal: true
---

# Custom Locations

## Concept

Custom Locations is Snap's tool for site-specific AR with centimetre-class accuracy. You scan a real space (a room, a building, a plaza) using Snap's mapping tools, creating a Custom Location reference. Then in your lens, you anchor AR content to the Custom Location — the content shows up in the right place every time, for every user who walks into that space.

## How Snap provides it

The `Custom Locations` sample in <https://github.com/specs-devs/samples> is the canonical reference; the Spectacles features documentation covers the pipeline.

### Workflow

1. **Map the space.** Use Snap's mapping tool (typically the Lens Studio Mobile App or a paired Spectacles session). Walk through the space; the app builds a visual model.
2. **Save the Custom Location.** Snap stores the reference (cloud-side).
3. **Anchor content in Lens Studio.** Import the Custom Location; place AR objects in the editor's preview of the mapped space.
4. **Deploy.** When a user enters the mapped space wearing Spectacles, the lens recognises it and the AR content snaps to its anchored positions.

### What gets stored

- A visual fingerprint of the space (features, geometry).
- Anchor positions for your AR content (in the space's local coordinate system).
- Metadata (name, description, owner).

Custom Locations are usually private (your app), with optional sharing.

### Accuracy

Centimetre-class within the mapped envelope. Outside it (e.g., the user walks around the corner), accuracy degrades — Custom Locations are for specific bounded spaces, not "the whole city."

### Scaling

- Small space (room, exhibit): minutes to map.
- Medium space (gallery, store): tens of minutes.
- Large space (campus, block): hours, possibly split into multiple Custom Locations.

For very large areas, see [[large-area-mapping]].

### Permissions and privacy

Mapping a space captures visual data. Privacy implications:

- Don't map private spaces without consent.
- Don't map spaces with sensitive content (security footage, personal documents).
- Stored visual fingerprints are abstract features, not raw imagery, but treat them as sensitive.

### Updates

Re-mapping a changed space — Snap's tools support updates. The lens auto-fetches the latest version.

### Failure modes

- **User outside the mapped envelope** — lens can't localise. Show a "walk into the space" affordance.
- **Lighting drastically different** from mapping conditions — relocalisation may fail. Map in similar lighting.
- **Space has been physically rearranged** — old anchors are wrong. Re-map.

## The transferable pattern

Site-specific AR with pre-mapped spaces is common across vendors:

- Apple ARKit's AR World Map.
- Niantic's Lightship VPS.
- Snap's Custom Locations.

Three rules:

1. **Map in conditions like deployment.** Lighting and occupancy matter.
2. **Update when the space changes.** Old maps mislead users.
3. **Tell the user when they're in a mapped space.** Status UI: "ready" vs "looking for known features."

## Apply to your app

- Which spaces will your lens anchor content in? Are they yours to map (consent / privacy)?
- What's the user's UX when they're not in a mapped space? Friendly fallback or error?
- How will you keep maps current as the spaces change?

## See also

[[location-ar]] · [[anchor-persistence]] · [[large-area-mapping]] · [[indoor-vs-outdoor]]
