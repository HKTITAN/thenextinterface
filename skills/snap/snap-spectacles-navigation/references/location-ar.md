---
name: snap-spectacles-navigation-location-ar
summary: Location AR — what "AR at a place" actually requires beyond just knowing the user's GPS.
metadata:
  internal: true
---

# Location AR

## Concept

Location AR is the practice of anchoring AR content to specific real-world locations. The trap: developers assume "I have GPS, I can do location AR." GPS gets you within metres; AR overlays need centimetre-class accuracy. Real location AR fuses GPS, visual SLAM, and (often) pre-mapped content to bridge the gap.

## How Snap provides it

Spectacles supports three location-AR patterns:

- **GPS-anchored** — place content at a lat/lng. Works outdoors at city-scale accuracy (metres). Easy; loose.
- **Custom Locations** — pre-map a specific real-world space; anchor content with centimetre-class accuracy. Site-specific.
- **Visual / scene-anchored** — anchor content to features the camera sees right now (a table, a wall). Works only while you can see the feature.

The Outdoor Navigation and Custom Locations samples in <https://github.com/specs-devs/samples> are the canonical references.

### Comparison

| Pattern | Accuracy | Scope | Setup cost |
|---|---|---|---|
| GPS-anchored | ~5-50 m | Global / outdoor | None |
| Custom Locations | < 1 m | Per pre-mapped site | High (must map the space) |
| Visual / scene | < 10 cm | What the camera sees | None, but ephemeral |

### Picking the right one

- "AR labels on city POIs" → GPS-anchored + Places API.
- "AR exhibit content at the museum" → Custom Locations.
- "AR table covering at the user's current dining table" → Visual / scene-anchored.

### The accuracy gap

GPS at 5 m means a virtual sign at a coffee shop could appear 5 m away from the shop. Acceptable for "show me coffee shops" labels; unacceptable for "place AR over the menu." Bridging the gap requires visual fusion (see [[gps-fusion]]) or pre-mapped content ([[custom-locations]]).

### Time as a dimension

Some location AR cases have a time component — "show this AR content during business hours," "AR scavenger hunt that resets daily." These are layered on top of any anchoring scheme — your lens reads the clock and decides what to show.

## The transferable pattern

Location AR on any platform splits into the same three patterns. Apple's ARKit has GeoAnchor (GPS-anchored), AR World Map (pre-mapped), and ARAnchor (visual). Same shape on Quest, Spectacles, Xreal.

Three rules:

1. **Pick the pattern that matches accuracy needs**, not the one that's easiest.
2. **Most production location AR is hybrid** — GPS for coarse positioning, visual for fine.
3. **Don't promise accuracy you don't have.** If GPS gives you 10 m, don't draw a 1 cm box.

## Apply to your app

- What's the accuracy your AR content needs?
- Which anchoring pattern matches?
- How do you communicate to the user when accuracy is poor (e.g., GPS-only outdoors)?

## See also

[[custom-locations]] · [[places-api]] · [[gps-fusion]] · [[indoor-vs-outdoor]]
