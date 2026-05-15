---
name: meta-wearables-display-vs-no-display
summary: The single biggest decision in Meta wearables development — does your target device have an in-lens display?
metadata:
  internal: true
---

# Display vs. no display

## Concept

Every other consideration in Meta wearables development bends around one question: does the target device have an in-lens display? It dictates the build path, the input model, the design language, the distribution channel, and the kind of app you can build. We call it out as its own node because developers consistently underestimate how thoroughly this one variable rewrites the rest of the plan.

## How Meta provides it

The Meta wearables family is currently split:

- **Display-capable:** Meta Ray-Ban Display. Monocular, full-colour, in-lens. 42 pixels per degree of field of view. 2% light leakage. Auto-brightness. (Per <https://www.meta.com/blog/meta-ray-ban-display-ai-glasses-connect-2025/>.)
- **No display:** Ray-Ban Meta Gen 1 and Gen 2; Oakley Meta HSTN and Vanguard. These are audio + camera + AI assistant devices. The "experience" lives on a paired phone, in your headphones, or in the system Meta AI assistant — not on the glasses themselves.

What flows from "has display":

- Build path → Web Apps available (HTML/CSS/JS rendered on the glasses).
- Input → Neural Band + Cap Touch as primary; voice secondary.
- Distribution → Share-link flow inside Meta AI; the user perceives "an app on my glasses."
- Design → glanceable, dark-background, additive-display constraints. See [[../meta-display-design/SKILL]].

What flows from "no display":

- Build path → DAT only. Your code runs in your iOS/Android app; glasses contribute camera + mic + sensors.
- Input → voice through Meta AI is system-level; your app receives the mic stream, not voice intents.
- Distribution → your existing mobile-app distribution (closed beta today, App/Play Store when Meta opens publishing).
- Design → mobile-first; the glasses are a peripheral, not a surface. UX lives in the phone app or in the user's environment (audio cues, captured imagery).

The two device classes share an SDK family but are *different products* from a user-experience standpoint.

## The transferable pattern

Across vendors, every smart-glasses category collapses to this same fork:

| Question | "Yes" implies | "No" implies |
|---|---|---|
| Does the device have a display? | Apps render content on the glasses; design is glanceable; comfort + battery + FOV constraints lead. | Apps are mobile-first with the glasses as sensors; design lives in the phone or environment. |

Snap Spectacles → "yes" (binocular AR). Xreal Air / One → "yes" (DP-tethered). Brilliant Frame → "yes" (minimal monocular). Ray-Ban Meta → "no". AirGo Vision → mostly "no" (limited). When you're picking a target vendor, this is the first column to fill in.

## Apply to your app

- Does your app's core value require something the user *sees on the glasses*, or something the system does *for the user* via audio / capture / AI?
- If the value is on-glass, target a display-capable device (MRBD on the Meta side).
- If the value is "smarter camera + audio" with the glasses as a peripheral, target the no-display family — and stop trying to design HUD UX you don't need.

## See also

[[device-matrix]] · [[build-paths]] · [[../meta-display-design/SKILL]] · [[../meta-display-webapps/SKILL]] · [[../meta-wearables-dat/SKILL]]
