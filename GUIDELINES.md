# Design guidelines for display wearables

> The bible. Cross-vendor design principles for building interfaces on smart glasses — Meta Ray-Ban Display, Snap Spectacles, Xreal, Brilliant Frame, and whatever ships next. Used by humans designing and by AI agents implementing.

This document is a living artifact. The principles compound; the examples drift as vendors ship. When the docs of any specific vendor conflict with this file, follow the vendor for spec values (viewport, exact pixel sizes) and follow this file for design judgement.

The provider-specific design skills — [`meta-display-design`](skills/meta/meta-display-design/SKILL.md), [`snap-spectacles-design`](skills/snap/snap-spectacles-design/SKILL.md) — are the *application* of these principles. This document is the *foundation*. Read this first; then read the vendor skill for vendor-specific overrides.

---

## Contents

1. [First principles](#first-principles)
2. [The display](#the-display)
3. [Color](#color)
4. [Typography](#typography)
5. [Iconography](#iconography)
6. [Layout and spacing](#layout-and-spacing)
7. [Anchoring](#anchoring)
8. [Motion](#motion)
9. [Sound](#sound)
10. [Input](#input)
11. [Interaction patterns](#interaction-patterns)
12. [Performance as design](#performance-as-design)
13. [Comfort](#comfort)
14. [Accessibility](#accessibility)
15. [Safety](#safety)
16. [Voice and copy](#voice-and-copy)
17. [Anti-patterns](#anti-patterns)
18. [Decision checklist](#decision-checklist)

---

## First principles

### Glasses are not phones

A phone is a held device with the user's full attention. Glasses are a worn device with the user's *partial* attention. The world is the main event; the display is the supporting cast. Every principle here flows from that.

Design rules that work on phones — long-form reading, dense menus, ten-tap configuration, ambient notification streams — do not work on glasses. Don't port phone designs; redesign for the form factor.

### Glanceable, not gazeable

The unit of attention on glasses is the **glance**: roughly two seconds, sometimes less. If a screen needs sustained attention to be understood, it doesn't belong on glasses — it belongs on a phone the user picks up.

Test: can a non-team-member describe what a screen does after looking at it for two seconds? If not, the screen is too complex for the form factor.

### One screen, one action

Multi-action screens cost the user time deciding. On a glance budget, that decision time *is* the entire interaction. Every screen has exactly one primary action. Everything else is the next screen, a smaller secondary, or the phone.

### Audio is a channel, not a soundtrack

The user wears the speakers continuously; they look at the display intermittently. Audio is your most reliable signal channel. Use it for state changes, confirmations, prompts, errors — not for ambience.

### The world is the background

You can't control what's behind your UI. Outdoors, indoors, bright, dim, busy, blank — the world varies. Design for the worst case (bright sky behind your text) and the bare case (blank wall behind your icon).

### Comfort is engineering

Eye fatigue, motion sickness, thermal throttling, battery drain — these are design constraints, not afterthoughts. A lens that's perfect at minute 5 and unwearable at minute 15 is a broken lens. Design for the session length the lens actually needs.

---

## The display

### Additive vs opaque

Two display technologies dominate today:

- **Additive (waveguide, prism, additive LCoS)** — adds light to what the user sees through the lens. Black pixels are transparent. The user's view is "world plus your bright UI." Meta Ray-Ban Display, Snap Spectacles, Brilliant Frame, most consumer smart glasses.
- **Opaque (pass-through MR, VR-style)** — replaces the user's view with a rendered scene that may include camera passthrough. Apple Vision Pro, Quest in passthrough mode. *Not in scope of this document* — different rules apply.

Everything in this document assumes additive unless noted.

### The additive rule

Black is transparent. Bright is visible. Anything mid-tone is unpredictable against varying real-world backgrounds.

- **Background:** `#000000` or near-black. This isn't aesthetic; it's the only way to not draw a visible halo over reality.
- **UI elements:** high luminance, saturated.
- **Avoid:** greys, pastels, muted tones for anything meant to be visible.

### Field of view

Each vendor's display covers a *slice* of the user's FOV — usually 20-50° diagonal. Within that slice:

- **Centre 60-70%:** primary safe zone. Content lives here.
- **Outer 30-40%:** peripheral. OK for at-a-glance status, not for primary content.
- **Edge:** content here clips, distorts, or vanishes from peripheral vision.

Leave a margin of 10-20% from the edge.

### Depth

For stereoscopic displays (binocular), virtual content sits at a perceived depth. Comfort depends on the depth:

- **Far (3+ m virtual):** comfortable for sustained reading.
- **Mid (1-3 m):** comfortable for ~10-minute sessions.
- **Near (0.3-1 m):** fatiguing within minutes due to vergence-accommodation conflict.
- **Very near (< 0.3 m):** may fail to converge; double-vision risk.

Default persistent UI to **1-2 m virtual depth**.

---

## Color

### Palette structure

A working glasses palette is short. Five colours for v1, max:

- **Background:** `#000000`.
- **Primary text / UI:** `#FFFFFF`.
- **Primary accent:** one saturated, high-luminance hue. Cyan, bright green, amber — pick one and use it consistently.
- **Success:** `#00FF88` or similar bright green.
- **Warning / error:** saturated orange / amber (`#FF8800`) or warm red (`#FF4444`). Avoid pure red on additive — it desaturates.

Expand only when a state demands it.

### Saturation, not hue

The primary axis of perceived "loud vs quiet" on additive displays is **saturation × luminance**, not hue. A pale cyan reads as "near white" against most backgrounds; a saturated cyan reads as cyan. Default to saturated.

### State encoding

Use **luminance + hue + shape** for state. Hue alone fails:

- For colour-vision-impaired users.
- Against bright outdoor backgrounds where saturation washes out.

For a toggle: filled circle vs outlined circle plus colour shift. For a slider: filled track plus accent thumb plus number.

### Brand palettes

Phone-app brand palettes rarely translate to glasses. Pastel, mid-tone, gradient — all wash out. Re-master your brand for glasses: pick the one or two brand colours that survive at high luminance and use those.

---

## Typography

### Size floors

The "comfortable to read" floor is bigger than instinct suggests:

| Element | Pixel size on rendered surface |
|---|---|
| Body text | 20-24 px |
| Primary content | 28-36 px |
| Headlines / status | 40+ px |
| Tertiary / labels | 16 px (floor; only when context makes it readable) |

These are floors; bigger is usually better. Specific vendor docs may publish their own minimums (Meta MRBD docs 16 px body / 20-24 px primary as floors); use the higher of vendor and these.

### Weight

Light and regular weights wash out on additive displays. Use **medium** as the floor for sustained reading; **bold** for headings. Italic only for emphasis, never for body.

### Line length

Phone optimum: ~70 characters / line. Glasses optimum: **30-40 characters / line**. Wider lines force eye sweep across the display, which is tiring.

Break content into short paragraphs. Prefer many short lines over few long ones.

### Line height

Generous. 1.3-1.5× the font size for body. Tight type fails first on glasses.

### Font choice

- **Sans-serif** beats serif at glasses-typical sizes.
- **Open / wide faces** (Inter, SF Pro, Roboto, Helvetica Neue) beat tight / condensed.
- **System fonts** are usually the right choice — they're tuned for legibility on the platform.

### Animation

Don't animate text in. Fade-in, typewriter, marquee — all steal attention. Static or static-replace.

---

## Iconography

### Silhouette-first

Glasses icons live at 24-48 px on whatever background the user happens to be looking at. They need to read as a single recognisable silhouette in a tenth of a second.

- One identifiable shape per icon.
- No more than 2-3 distinct sub-elements.
- No fine internal detail.

### Stroke and fill

- **Stroke weight at 24 px:** minimum 2.5-3 px.
- **Hairline strokes (≤1 px) disappear.** Don't use.
- **Solid fill beats outline.** Outline icons read ghostly against bright backgrounds; filled icons have luminance mass.

### Colour

- Single colour per icon. White or accent.
- No multi-colour icons; they read as decorative noise.
- For state, change the whole icon's luminance, not parts of it.

### Unicode where possible

Standard Unicode glyphs (✓ ✕ ▶ ⏸ ▲ ▼ ◀ ▶ ◆ ✦) work as icons in many places. Free, scalable, consistent. SF Symbols and Material Symbols are essentially high-quality Unicode for design purposes.

---

## Layout and spacing

### Composition, not flow

Glasses canvases are fixed-size. Don't rely on browser-level layout engines to figure it out. Place elements at known coordinates. Pagination beats scrolling.

### Tap-target sizing

Even on a D-pad device, elements need to be **visually massive enough** for their focus indicator to be unambiguous:

- **Minimum height for any focusable element:** 88 px (Meta's published number, also a reasonable default for Snap and other vendors).
- **Comfortable height:** 120 px for two-line items.
- **Spacing between focusables:** 8-16 px minimum.

### Information density

For a 600×600-class viewport:

- **4-6 focusable items per page** is the comfortable maximum.
- **One headline + one supporting element** is the comfortable minimum for a "rich" screen.

### Grids

Linear focus order is easier than 2D grids on D-pad devices. Prefer single-column layouts on glasses. 2D grids cost the user cognitive overhead — "which way does arrow-down go?"

### Margins

Internal padding inside containers: 16-24 px. Edge margin from the display boundary: 20-40 px.

---

## Anchoring

The single most important spatial decision: where does each UI element live in 3D space?

| Anchor | What it means | When to use |
|---|---|---|
| **Head-locked** | Content fixed at offset from camera; follows head | Brief notification (1-2 s); reticle / cursor; safety overlays |
| **Body-locked** | Content fixed relative to user's body; doesn't follow head rotation | Persistent UI panels; soft floating dashboards |
| **World-locked** | Content fixed at a world position | AR objects in the environment; placed content; persistent installations |

### The default is wrong

Most lenses default to head-lock because it's the easiest implementation. Most lenses are worse for it. **Default to body-lock for persistent UI, world-lock for spatial content. Use head-lock only when always-visible truly serves the user.**

### Body-lock smoothing

Naive body-lock that follows the body rigidly jitters with every breath and step. Use a low-pass filter:

- **Smoothing tau:** 0.5-1.0 second for the heading low-pass.
- **Forward offset:** 1-2 m in front of the user.
- **Vertical offset:** 20-30 cm below eye level.

### Head-lock is a trap

Head-locked content longer than ~2 seconds disorients. The eye expects the world-relative position to be stable; head-locked content violates that expectation. If you find yourself reaching for head-lock for a panel, ask: would body-lock work?

---

## Motion

### Frame rate is the floor

Below 60 fps, motion comfort degrades sharply. Below 45 fps, it fails. Profile early; design for the budget.

If you can't hold 60 fps with your current scene, **simplify the scene, not the comfort**.

### What can move

- **World-locked AR objects** can move (they're objects in the world).
- **User-controlled elements** can move (the user is causing the motion).
- **Subtle transitions** between states (under 300 ms) are fine.

### What can't move

- **Head-locked content** while the head turns (vestibular conflict).
- **Persistent peripheral animations** (the eye latches; nausea follows).
- **Camera motion in code** (the user's head IS the camera; don't simulate motion).

### Animation duration budget

- **Confirmation flash:** 100-150 ms.
- **State transition:** 200-400 ms.
- **Slow / contemplative:** 600-1000 ms. Rare.
- **Persistent / looping:** avoid.

### Easing

Ease-out is generally calmer than ease-in. Spring physics work but should be damped (no overshoot loops).

---

## Sound

Audio is the most reliable signal channel on glasses. The user's eyes are on the world; the user's ears are on the speakers. Use this.

### Audio cues

Every meaningful state change should have an audio cue:

- **Confirmation:** soft tick or click. 50-150 ms.
- **Notification:** distinct chord or tone. 200-400 ms.
- **Error:** lower-register, slightly longer. 400-600 ms.
- **Completion:** rising chord or melodic figure. 500-1000 ms.

### Distinct timbres

Cues should be distinguishable on a single hearing. Two confirmation ticks that sound similar create confusion. Pick a small set of timbres and use them consistently.

### Volume

Open-ear speakers carry. The user is in public; bystanders hear some of it.

- **Use moderate volume by default.** Don't blast.
- **Avoid loud jarring cues.** They embarrass.
- **Match cue duration to context.** Long cues feel intrusive.

### What audio cues don't replace

- Critical state still needs visual confirmation. Audio is *redundancy*, not the only signal for important state.
- Long messages should not be TTS-synthesised without user opt-in. Even then, design for skip / cancel.

### Music

Don't play background music. The user has their own; you'll compete and annoy. Music is for music apps, briefly.

---

## Input

### The available channels

| Input | Latency | Precision | When to use |
|---|---|---|---|
| Hand-tracked pinch / poke (near) | 50-150 ms | Medium | Direct manipulation of near content |
| Hand-tracked cursor (far) | 100-200 ms | Medium | Far interaction with gaze + indirect-pinch |
| D-pad (touch surface, wristband, mapped gestures) | 50-100 ms | Discrete | Focus-driven navigation |
| Voice (system-mediated) | 500 ms - 2 s | High | Open-ended input, hands-busy contexts (vendor-permitting) |
| Voice (app-mediated, raw mic) | 200 ms - 1 s | High | Custom voice features (vendor-permitting) |
| Phone-as-controller (BLE) | 50-200 ms | High | Precise input where hand-tracking fails |
| Game controller (BLE) | 10-30 ms | High | Twitch / games |

### Input rules

- **Make every interactive element focusable.** D-pad-only users have to reach it.
- **Focus order matches visual scan order.** Top-down, left-to-right.
- **Focus indicators are visible.** No subtle borders; obvious halo or fill change.
- **Trigger-end, not trigger-start.** Users want to abort a gesture mid-action by moving away.
- **Reserve no behaviour for system gestures.** The platform reserves some for OS; don't try to bind them.

### Voice

- **Voice is system-level by default.** Vendor assistants own "Hey [vendor]." Your app may not see voice input directly.
- **Voice in your app requires explicit access** (raw mic via DAT, ASR module on Spectacles, gateway STT). Each vendor differs.
- **Voice without good UX cues fails.** Show "listening" / "heard" / "didn't understand" states.

### Multi-input gracefully

If your lens supports multiple input methods (hand + voice + controller), they should converge in your event model — your action handler shouldn't care which method triggered it.

---

## Interaction patterns

The archetypes that work on glasses today:

### Status

Persistent, read-only display. Music playing, captions, translations, time, navigation step. User doesn't act; they see.

### Next step

One actionable instruction at a time. Transit, cooking, instrument practice, repair guide. Auto-advances when the user advances; audio cues at transitions.

### List with focus

Paginated, focus-driven. Grocery list, messages, songs. 4-6 items per page, D-pad to traverse.

### Capture

One action, fast. Take a photo, start a recording, log an event.

### Toggle

One decision, one state. Music play/pause, mic on/off, capture-mode select.

### Confirmation

Two-option modal. Confirm / cancel. Avoid for non-essential actions.

### Reticle / cursor

Always-visible targeting affordance for far-pointing interaction. Reserved use case for head-lock.

### Anti-archetypes (don't ship these on glasses)

- Forms with multiple fields.
- Browse / discovery flows with many cards.
- Long-form reading.
- Multi-window comparison.
- Time-critical multiplayer that needs LAN-class latency.

---

## Performance as design

Performance is not just engineering. It dictates what's designable.

### Frame rate budget

- **60 fps sustained** is the target. Comfort depends on it.
- **45 fps floor** before motion comfort fails.
- **30 fps** is "demo only, do not ship."

If your design can't hold the budget, the design has to change — not the budget.

### Draw-call budget

- **Under 100 per frame** is comfortable.
- **100-200** is the working zone.
- **200+** is the danger zone.

Each unique material is a draw call. Designs with many bespoke visual elements blow the budget. Designs that reuse styles (one button shape, one container chrome) come in well under.

### Polycount

- **Per-asset:** few thousand polygons.
- **Per-scene:** 100K-class for complex scenes, much less for simple.

### Thermal

Sustained heavy load throttles after 5-20 minutes. Design uses **pulses, not holds**. A heavy operation every 30 seconds is friendlier than constant medium load.

### Battery

Camera + ML continuous are battery killers. Event-drive them. Make idle states genuinely idle.

---

## Comfort

### Vergence-accommodation conflict

On binocular stereoscopic displays, the eyes converge for the virtual depth while focusing on the device plane. The mismatch fatigues. Mitigate:

- **Persistent content at 1-3 m virtual depth.**
- **Near content only briefly.**
- **Don't strain the user with sustained near work.**

### IPD

User IPDs vary 55-72 mm. If the device has fixed IPD, your design should have stereo margin so edge-of-range users don't see broken-looking content. Test with multiple users.

### Session length

| Session | Comfort focus |
|---|---|
| < 5 min | Most rules can flex; novelty carries |
| 5-15 min | Comfort rules apply fully |
| 15-30 min | Real-life wear; comfort dominates |
| > 30 min | Few users sustain; design for it explicitly |

Plan your lens for the session it actually needs.

### Eye fatigue signs

In testing, these reports flag design issues:

- Headache after 10 min → likely vergence-accommodation conflict.
- Eye strain → text too small or contrast too low.
- "Heavy" → physical device weight; not your fault, but plan around it.

### Motion comfort

See [motion](#motion) and [anti-patterns](#anti-patterns) — the rules are absolute. Below 60 fps, sustained head-locked content during motion, simulated camera moves — all triggers.

---

## Accessibility

### Multi-channel by design

Every critical state should be expressed in at least two channels:

- Visual + audio (most common).
- Visual + haptic (where available).
- Visual + textual context.

Hue alone is not a channel.

### Text scaling

Glasses platforms today don't widely support dynamic text scaling. Build a "larger text" option into your lens if your audience includes vision-impaired users.

### Voice

When voice becomes available as input (it's increasingly the case), it's the major accessibility lever. Plan to add it once your vendor opens the surface.

### Audio cues for non-visual users

Generous audio cues serve both as enhancement for sighted users and as primary signal for low-vision users.

### Motor

D-pad is *more* accessible than touch for many motor-impaired users (no fine pointing required). Voice will be more accessible still when available. Avoid sustained-hold gestures that demand stable hand position.

### Cognitive

- Single-decision-per-screen helps cognitive-accessibility users too.
- Avoid timed UI. Let the user advance, not the clock.
- Avoid jargon.

---

## Safety

### The user is moving

Most glasses users wear them while walking, on transit, biking, or carrying things. Design for moving users by default; let stationary use enjoy the lift.

### Safety rules

- **No content that demands sustained attention** while the user is walking.
- **Audio fallback for every visual cue.** Eyes can be elsewhere.
- **No flashing patterns.** Epilepsy + general distraction.
- **No content that requires the user to look down to read** while in motion.
- **Single-gesture abort.** The user can dismiss / pause the lens fast.
- **Don't display while driving.** Even if the platform allows it. Specifically don't.

### Audio in public

The user is audible to bystanders. Don't say things in TTS that the user wouldn't want said aloud (sensitive content, personal data).

### Content safety

- Don't present content that would be embarrassing or harmful in public.
- Don't trigger sustained emotional reactions (the user can't easily withdraw).
- Don't present urgent / alarming content unless the situation truly warrants.

---

## Voice and copy

### Tone

Concise, conversational, second-person. The user is in the world; you're a voice at their ear.

- "Turn left in 50 m." Not "You will be turning left in fifty metres."
- "Got it." Not "Action successfully completed."
- "Try again." Not "Error: input validation failure."

### Length

Every message has a length budget:

- **Inline display copy:** 1-2 short sentences.
- **Audio cue (TTS):** 5-10 words max for confirmations; 15-25 words max for explanations.
- **Onboarding screen:** 3 lines max.

### Don't

- Don't read aloud what's already on the display.
- Don't use marketing copy ("Welcome to our amazing experience").
- Don't be cute when the user needs information.

### Do

- Use the user's known context. "Your bus arrives in 3 minutes" not "Your selected transit option arrives in 3 minutes."
- Acknowledge actions. "Got it" / "Saved" / "Done."
- Surface errors specifically. "Couldn't find Wi-Fi" not "Network error."

---

## Anti-patterns

The list of things designers regularly try that break on glasses. Recognise these in review.

| Anti-pattern | Why it fails |
|---|---|
| Phone app ported screen-for-screen | Phone density and input model don't translate |
| Long lists with scrolling | Scrolling on a fixed canvas is broken |
| Forms with multiple fields | No text input; gesture entry is glacial |
| Multi-option menus on D-pad | Decision cost exceeds glance budget |
| Subtle focus indicators | Users can't follow them |
| Head-locked persistent panels | Disorienting; vestibular conflict |
| Pastel / mid-tone UI on additive | Reads as halo against world |
| Hairline strokes on icons | Disappear |
| Continuous background music | Competes with user's own audio |
| Animated text intros | Steal attention; user wants to read |
| Hue-only state encoding | Fails colour-blind users + outdoor washout |
| Camera motion in code | Simulated motion = nausea |
| Many particles / VFX | Blow performance budget |
| Tightly-packed interactive elements | D-pad / hand-tracking can't disambiguate |
| Time-bombed UI (auto-dismiss in 3 s) | User can't read before it's gone |
| Required voice input where unavailable | Some platforms don't expose voice |
| Sustained near content (< 1 m virtual) | Vergence-accommodation fatigue |
| Hidden permission requests | Breaks trust; fails review |
| Off-target side effects from skill loads | Worst routing failure mode |

---

## Decision checklist

Before claiming a screen / scene is ready for users, walk this list. Designed to take five minutes.

### Glance

- [ ] Can a non-team-member describe what this screen does in 2 seconds?
- [ ] Is there exactly one primary action?
- [ ] Are secondary actions deferred to the next screen or the phone?

### Visual

- [ ] Background is dark (`#000` or near).
- [ ] UI is light, high-contrast, high-saturation.
- [ ] No mid-tone greys as primary UI surfaces.
- [ ] Body text ≥ 20 px; primary content ≥ 28 px.
- [ ] Line length ≤ 40 characters.
- [ ] Icons are filled silhouettes with stroke ≥ 10% of icon size.
- [ ] Tap targets ≥ 88 px height.
- [ ] Margin from display edge ≥ 20 px.

### Spatial

- [ ] Primary content lives in centre 70% of FOV.
- [ ] Persistent content is body-locked or world-locked, not head-locked.
- [ ] Body-locked content has smoothing applied (tau 0.5-1.0 s).
- [ ] Virtual depth for persistent UI is 1-3 m.

### Input

- [ ] Every interactive element is reachable via the device's primary input (D-pad / hand-pinch).
- [ ] Focus indicators are visible against bright backgrounds.
- [ ] Focus order matches visual scan order.
- [ ] No system gestures are accidentally consumed.

### Audio

- [ ] Every state change has an audio cue.
- [ ] Cues are distinguishable on a single hearing.
- [ ] No background music.

### Motion

- [ ] Sustained 60 fps on device.
- [ ] No head-locked content longer than ~2 seconds.
- [ ] No simulated camera motion.
- [ ] Transitions ≤ 400 ms.

### Comfort

- [ ] Tested wearing the device for the target session length.
- [ ] No reports of eye strain or motion sickness.
- [ ] Vergence-accommodation respected (no sustained near content).

### Safety

- [ ] Designed for users in motion.
- [ ] Audio fallback for every visual cue.
- [ ] No flashing patterns.
- [ ] Single-gesture abort available.

### Accessibility

- [ ] State encoded by more than hue.
- [ ] Audio cues paired with visual changes.
- [ ] Text at or above floor sizes.

### Performance

- [ ] Profiled on device.
- [ ] Frame rate sustained at 60 fps.
- [ ] Draw calls within budget.
- [ ] Idle states reduce render load.

### Content

- [ ] No anti-patterns from the list above.
- [ ] Copy is concise, second-person, action-oriented.
- [ ] Permissions justified and explained.

### Voice (where applicable)

- [ ] Listening / heard / didn't-understand states surfaced.
- [ ] Gesture fallback for every voice path.
- [ ] No assumption of voice input where the platform doesn't expose it.

---

## How to use this document

### Humans

Read top-to-bottom once to internalise the principles. Then keep it open during design and walk the [decision checklist](#decision-checklist) before each design review.

When a vendor doc disagrees on a *specific* value (a viewport size, an exact font floor), follow the vendor — they tested on their hardware. When a vendor doc is silent on a *principle* (when to use body-lock, how to handle motion comfort), follow this document.

### AI agents

Treat this as the canonical reference for design decisions across vendors. The provider-specific design skills cite this document as the foundation; when implementing a design decision, cite the relevant section of this document plus the vendor-specific override (if any).

When designing for a vendor not yet covered by a dedicated skill in this repo, apply this document's principles directly. Almost every rule generalises.

### Contributors

If you find a rule here that's wrong on a specific vendor, update the vendor-specific skill's overriding note rather than changing this document. This file is platform-neutral; vendor-specific is the appropriate place for deviations.

If you find a principle that's missing here, propose an addition with rationale. The bar for adding a principle is high — it should apply across at least two vendors and have empirical support.

---

## Sources and influences

This document synthesises:

- **Meta Wearables developer docs** — Web Apps build / setup / test, DAT integration, the additive-display guidance. <https://wearables.developer.meta.com>
- **Snap Spectacles developer docs** — Spectacles best practices, Interaction Kit, performance optimization. <https://developers.snap.com/spectacles>
- **Apple Vision Pro HIG** — spatial design principles broadly transferable to glasses (where opaque vs additive doesn't matter).
- **Decades of VR comfort research** — Oculus VR comfort guidelines, gaming-industry motion-sickness work.
- **Aviation HUD design** — for next-step / glanceable / motion-context patterns.

Specific patterns in this document are cited inline in the vendor-specific skills:

- [`skills/meta/meta-display-design/`](skills/meta/meta-display-design/) — Meta-specific application.
- [`skills/snap/snap-spectacles-design/`](skills/snap/snap-spectacles-design/) — Snap-specific application.

---

## Versioning

- **v1.0** — initial release. Cross-vendor principles distilled from Meta + Snap + general AR design literature.
- Future versions: add new vendor specifics, refine principles based on shipped-lens evidence, expand patterns section as the medium matures.

Date of this version: 2026-05.

License: MIT (same as the repository).
