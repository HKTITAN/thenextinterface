---
name: meta-wearables-device-matrix
summary: Capability matrix across Ray-Ban Meta Gen 1/2, Oakley HSTN, Oakley Vanguard, and Meta Ray-Ban Display — what your app can and can't do on each.
metadata:
  internal: true
---

# Device matrix

## Concept

Meta groups several wearables under one developer platform, but the capabilities differ sharply. Picking the wrong device for your feature set is the single most common early-stage failure. This node is the table you check first.

## How Meta provides it

| Device | In-lens display | Camera | Mic / open-ear audio | Neural Band support | Cap Touch | DAT path | Web Apps path |
|---|---|---|---|---|---|---|---|
| Ray-Ban Meta Gen 1 | No | Yes (reduced spec) | Yes | No | No | Yes (reduced) | No |
| Ray-Ban Meta Gen 2 | No | Yes | Yes | No | No | Yes | No |
| Oakley Meta HSTN | No | Yes | Yes | No | No | Yes | No |
| Oakley Meta Vanguard | No | Yes | Yes | No | No | Yes | No |
| Meta Ray-Ban Display | Yes (monocular, 42 ppd) | Yes (camera-receive only via DAT, as of 2026-05) | Yes | Yes (ships with Neural Band) | Yes | Limited | Yes |

Key facts cited from the docs and launch announcement (as of 2026-05):

- MRBD ships at $799 USD bundled with the Meta Neural Band — see <https://www.meta.com/blog/meta-ray-ban-display-ai-glasses-connect-2025/>.
- MRBD's display is "42 pixels into each degree of field of view" with auto-brightness and "2% light leakage" for privacy.
- The DAT path for MRBD currently allows receiving camera imagery but not driving the display — that's a Web Apps-only capability today.
- Ray-Ban Meta and Oakley families are supported by DAT only — no on-glasses display means no Web Apps target.

## The transferable pattern

Treat smart-glasses platforms as **device families with separate capability sets**, not as one platform. Always check:

1. Does the device have a display? (Y/N — biggest fork.)
2. Does the device have a camera you can stream from? (Almost always yes, but resolution caps differ.)
3. Does the device have an input wristband or surface? (Determines your gesture model.)
4. Is the SDK path the same across the family, or device-specific? (Meta's is family-specific.)

This same matrix discipline applies to Snap (Spectacles vs the upcoming Specs), Xreal (Air vs One vs Beam Pro), and any future vendor.

## Apply to your app

- Which device(s) does your app target? List them by name.
- For each, which row in the table is the load-bearing capability your app needs?
- If your feature requires the display, you can only target MRBD today. If it requires camera streaming to a paired mobile app, you target the DAT family.

## See also

[[build-paths]] · [[display-vs-no-display]] · [[gen-1-constraints]] · [[neural-band]] · [[cap-touch]]
