---
name: meta-display-webapps-geolocation
summary: navigator.geolocation on MRBD — proxied through the paired phone, with familiar error codes and accuracy tradeoffs.
metadata:
  internal: true
---

# Geolocation

## Concept

MRBD itself doesn't have GPS — the location comes from the paired phone over the Meta AI app connection. From the Web App's point of view, this is invisible: you call `navigator.geolocation` like any web page. The accuracy and latency profile is the phone's GPS, not the glasses'.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/webapps/build/>:

### API

Standard `navigator.geolocation` W3C API:

- `getCurrentPosition(success, error, options)` — one fix.
- `watchPosition(success, error, options)` — continuous tracking.
- `clearWatch(watchId)` — stop watching.

### Accuracy

Typical 5-50 metres, dependent on the phone's GPS conditions. Indoor accuracy degrades sharply; outdoors with sky view, the low end is achievable.

### Error codes

- `1` — `PERMISSION_DENIED`. The user said no.
- `2` — `POSITION_UNAVAILABLE`. Usually means the phone is offline or has no GPS lock (e.g., subway).
- `3` — `TIMEOUT`. The fix didn't arrive in time.

### Options

- `enableHighAccuracy: boolean` — request GPS over network-based location.
- `timeout: ms` — recommend 10000-15000.
- `maximumAge: ms` — accept a cached position up to N ms old. Useful for low-latency reads where freshness isn't critical.

### Permission

Geolocation requires user permission, gated by a user gesture (same rule as motion sensors — see [[motion-sensors]]).

## The transferable pattern

When a wearable proxies a host's geolocation:

1. **Accuracy is the host's, not the wearable's.** Don't promise pinpoint precision unless the host has it.
2. **Latency is roundtrip.** First fix may take seconds. UI must account for the wait.
3. **Failure modes inherit.** If the host loses GPS, the wearable does too. Plan for `POSITION_UNAVAILABLE`.

The same is true on Brilliant Frame (location via paired phone), AirGo Vision (audio-AR over phone), and AugmentOS-managed glasses (location through the Manager app on the phone).

## Apply to your app

- Where in your flow do you first call `getCurrentPosition`? Is it inside a user-gesture handler?
- If the first fix takes 8 seconds, what's the UX? Spinner, partial state, or fallback?
- Do you cache positions (`maximumAge`) when freshness isn't critical, or pay the latency cost every time?

## See also

[[motion-sensors]] · [[local-storage]] · [[../meta-display-design/SKILL]]
