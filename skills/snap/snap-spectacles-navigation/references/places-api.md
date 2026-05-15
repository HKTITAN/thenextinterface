---
name: snap-spectacles-navigation-places-api
summary: Places API — POI data (restaurants, shops, landmarks) for GPS-anchored AR labels and route planning.
metadata:
  internal: true
---

# Places API

## Concept

Places API is the standard "what's around me" data source — restaurants, shops, transit stops, landmarks — used to populate AR labels, build a "what's nearby" interface, or compute walking routes. On Spectacles, it's typically used with [[gps-fusion]] to anchor labels in the world.

## How Snap provides it

The `Outdoor Navigation` and `Navigation Kit` samples in <https://github.com/specs-devs/samples> use the Places API path.

### What it provides

- POI lookup by GPS region (lat/lng + radius).
- POI metadata: name, category, address, opening hours (when available), rating.
- Routing endpoints (point-to-point walking / transit / driving routes).
- Reverse-geocoding (lat/lng → address).

The specific endpoint vendor (Snap's own service, Google Places, Mapbox, etc.) depends on the Snap Spectacles configuration; verify current backing in the Navigation Kit docs.

### Patterns

**"Restaurants nearby" overlay:**

1. Get user's GPS.
2. Query Places API for restaurants within X metres.
3. For each result, anchor a 3D label at the GPS coordinates.
4. Use [[gps-fusion]] to align labels with the world.

**Walking directions:**

1. Get user's GPS and destination.
2. Call routing endpoint, get a polyline of GPS coordinates.
3. Display next-step instructions per step.
4. As user walks, advance through the polyline.

### Latency

API calls happen over the network — typical 300-800 ms. Cache aggressively:

- "Restaurants nearby" results persist for the duration of a glance — don't re-fetch every frame.
- Route polylines persist for the whole navigation; only re-fetch when the user reroutes.

### Accuracy of GPS-anchored labels

Labels placed at POI GPS coordinates inherit GPS accuracy — typically 5-20 m outdoors. For "restaurant on this block" labels, that's fine. For "exact entrance door" labels, GPS isn't enough — combine with visual cues or use a Custom Location for the specific site.

### Privacy

Sending the user's GPS to a third-party API has privacy implications. Document the data flow; respect the user's grant for location access.

## The transferable pattern

POI APIs are a commodity service:

- Google Places.
- Mapbox.
- Apple Maps APIs.
- OpenStreetMap.

Three rules across all of them:

1. **Cache results** — don't burn the API on every glance.
2. **Mind the cost** — high-traffic lenses can rack up API bills.
3. **Match label accuracy to GPS accuracy** — don't promise precision GPS can't provide.

## Apply to your app

- What POI category does your lens query? Is it always-the-same or user-configurable?
- How often does your lens re-query? Per-second is too much; per-glance is too little.
- What does your lens show when the API fails?

## See also

[[location-ar]] · [[gps-fusion]] · [[route-planning]] · [[map-component]]
