---
name: snap-spectacles-navigation-navigation-kit-overview
summary: Snap's Navigation Kit — a one-line tour of the package and how its parts connect to the rest of this skill.
metadata:
  internal: true
---

# Navigation Kit overview

## Concept

Spectacles Navigation Kit is the Lens Studio package that bundles location-AR primitives: map components, GPS readers, route helpers, Places API access, anchor utilities. It's the "batteries-included" path for any location-aware lens, sparing you from wiring each part yourself.

## How Snap provides it

Per <https://developers.snap.com/spectacles/spectacles-frameworks/spectacles-navigation-kit/getting-started>:

The kit is installed from the Asset Library (see [[../snap-spectacles-build/references/asset-library]]). Once installed, it provides prefabs and scripts for the location-AR primitives.

### What's bundled

(Verify against current Navigation Kit docs — surface evolves.)

- **GPS reader** — wraps the platform's location service.
- **Compass / heading** — for direction-aware features.
- **Map component** — see [[map-component]].
- **Places API client** — see [[places-api]].
- **Route planner** — wraps routing endpoints; see [[route-planning]].
- **Visual anchoring helpers** — for [[anchor-persistence]] use cases.

### Versus building it yourself

You *could* call Places API endpoints with [[../snap-spectacles-ai/references/fetch-api]], render maps with custom textures, and handle GPS / compass directly. The kit just standardises the wiring.

Use the kit when:

- Your use case fits its primitives (GPS-anchored POIs, walking routes, simple maps).
- You want fast time-to-prototype.
- You're OK with the kit's defaults (UI styling, refresh cadence).

Build it yourself when:

- Your use case is unusual (custom routing logic, esoteric data sources).
- You need bespoke UI affordances the kit doesn't ship.
- You're optimising heavily and the kit's overhead bites.

### Integration with other kits

- **SIK** ([[../snap-spectacles-sik/SKILL]]): for interactions on map markers, route waypoints.
- **UI Kit** (covered in [[../snap-spectacles-sik/references/ui-containers]]): for navigation chrome (panels, menus).
- **Mobile Kit** ([[../snap-spectacles-mobile-kit/SKILL]]): for phone-side location entry / map.
- **Sync Kit** ([[../snap-spectacles-sync/SKILL]]): for shared navigation experiences.

### Failure modes

- **Kit version mismatched** with Lens Studio — install error.
- **API quotas** — the underlying services (Places API, routing) have caps; the kit doesn't surface them prominently.

## The transferable pattern

Vendor-bundled "navigation kits" exist across platforms:

- Apple's MapKit for visionOS.
- Quest's location APIs.
- Snap's Navigation Kit.

Three rules:

1. **Use the kit until it doesn't fit.** Don't optimise prematurely.
2. **Know the kit's versioning** — it's a separate package from Lens Studio.
3. **Underlying services have quotas.** The kit makes calls; you pay.

## Apply to your app

- Is the Navigation Kit installed in your project? If yes, are you using its primitives or rolling your own?
- What's your fallback when the kit's services fail?
- Are you bumping into kit-imposed limits?

## See also

[[location-ar]] · [[places-api]] · [[route-planning]] · [[map-component]] · [[../snap-spectacles-build/references/asset-library]]
