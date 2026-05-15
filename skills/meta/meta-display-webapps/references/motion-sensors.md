---
name: meta-display-webapps-motion-sensors
summary: DeviceMotionEvent and DeviceOrientationEvent on MRBD — what's exposed, what units, and the user-gesture permission rule.
metadata:
  internal: true
---

# Motion sensors

## Concept

MRBD exposes its IMU through the standard W3C device-motion APIs. You get accelerometer + gyroscope + compass data through normal browser events. The catch — and it bites everyone the first time — is that requesting permission for these events **must happen inside a user-gesture handler** like a click/Enter callback. Calling it on page load silently fails.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/webapps/build/>:

### `DeviceMotionEvent`

- `accelerationIncludingGravity` — `{ x, y, z }` in m/s².
- `rotationRate` — `{ alpha, beta, gamma }` in degrees per second. Alpha = yaw, beta = pitch, gamma = roll.

### `DeviceOrientationEvent`

- `alpha` — compass heading, 0-360°.
- `beta` — forward/back tilt, -180° to 180°.
- `gamma` — left/right tilt, -90° to 90°.

### The permission gesture rule

> "The permission request must be triggered by a user gesture (for example, a button press via Enter key). It cannot be called automatically."

So:

```javascript
document.getElementById('start-button').addEventListener('keydown', async (e) => {
  if (e.key !== 'Enter') return;
  if (typeof DeviceMotionEvent.requestPermission === 'function') {
    const status = await DeviceMotionEvent.requestPermission();
    if (status === 'granted') {
      window.addEventListener('devicemotion', handleMotion);
    }
  }
});
```

Calling `DeviceMotionEvent.requestPermission()` on `DOMContentLoaded` or inside a `setTimeout` is the most common failure pattern.

## The transferable pattern

User-gesture-gated permissions are common across all browser-backed glasses platforms (anywhere a Chromium / WebKit derivative runs your code). The rule is straightforward:

1. Permissions for sensitive APIs (sensors, geolocation, microphone, camera, notifications) require a user gesture.
2. The "gesture" is a `keydown`/`click`/`touchstart` event from a real user action — not a synthetic one.
3. If you can't reach the permission API outside a gesture, you can't reach it at all. Architect for the gesture from the start.

This rule applies on MRBD Web Apps, Beam Pro WebXR, Brilliant Frame's web-based dev tools — anywhere a Chromium is running on a wearable.

## Apply to your app

- Where in your flow does the user first request access to motion sensors? That's a key press they need to make — design the screen.
- Do you have a fallback experience if the user denies motion permissions? You should.
- Are you treating compass heading as accurate to the degree? It isn't; smooth aggressively if you display it.

## See also

[[geolocation]] · [[focusable-d-pad]]
