# Even Realities, Solos, Halliday (minimal-display class)

> Status: stub — no skills yet. Contribute the first one.

## What this is

This stub covers the **minimal-display** class of smart glasses — devices that present a small monochrome or limited-color HUD in one eye, usually for messages, navigation arrows, and short notifications. They're glasses-first, computer-second; the dev surface is small, the comfort budget is enormous.

Three notable devices in this category:

- **Even Realities G1** — monochrome green HUD; pairs with phone; SDK access via the Even Realities developer programme.
- **Solos AirGo Vision** — audio-first with limited optical HUD; targeted at audio-AR experiences.
- **Halliday** — prismatic micro-display; minimalist display surface.

They're grouped here because they share constraints:

- Tiny display area; text-only or close to it.
- Phone-as-compute model — apps run on the phone, glasses are an output surface.
- Limited or invite-only SDKs.
- Battery and weight take priority over feature surface.

These constraints make them an interesting **floor case** for HUD UX: if your design works on a Halliday, it works everywhere.

## Key SDKs and surfaces

- **Even Realities SDK (developer programme)** — invite-based; covers BLE pairing, display API, voice events.
- **AugmentOS support** — Even Realities G1 is one of the better-supported AugmentOS targets (see [`mentra/`](../mentra/)); if you can use AugmentOS for cross-vendor, do.
- **Solos developer kit** — limited public docs; mostly audio APIs.
- **Halliday** — early access; verify SDK status at authoring time.

## Skills that should eventually live here

| Skill | Domain |
|---|---|
| `even-realities-g1-build` | G1-specific SDK, BLE pairing, the monochrome display API. |
| `even-realities-g1-design` | Designing for a single line of green text. |
| `solos-airgo` | Audio-first AR patterns; when an audio cue beats a visual one. |
| `halliday-display` | Prismatic micro-display targeting and the smallest viable HUD. |
| `minimal-display-design` | Cross-vendor UX patterns for this device class. |

## Where to start (for contributors)

1. Read [`AGENTS.md`](../../AGENTS.md) for authoring rules.
2. **Strongly consider** writing the AugmentOS skill in [`mentra/`](../mentra/) first if your goal is broad reach — these devices benefit most from a cross-vendor abstraction.
3. If you have a direct SDK (Even Realities developer programme), `even-realities-g1-build` is the most concrete starting point.

## A note on Apple

Apple Vision Pro is **intentionally not in this library** — it's a mixed-reality headset, not a display-class wearable. The line between "MR headset" and "display glasses" is blurring; if Apple ships Apple Glasses-class hardware, it gets its own provider folder.

## Sources

- Even Realities — <https://www.evenrealities.com/g1>
- Solos — <https://solosglasses.com>
- Halliday — <https://www.halliday.us>
- AugmentOS hardware compatibility — <https://docs.augmentos.org/compatibility>
