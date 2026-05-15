# Mentra / AugmentOS

> Status: stub — no skills yet. Contribute the first one.

## What this is

**AugmentOS** is an open-source operating system layer for smart glasses that targets *multiple* hardware vendors. Instead of writing a vendor-specific app, a developer writes one AugmentOS app and ships it across every compatible pair of glasses — Even Realities G1, Mentra Mach1, certain Vuzix models, and a growing list.

Mentra is the company behind AugmentOS and ships its own Mach1 hardware. The interesting half from a skills perspective is the **OS abstraction**: a developer's app sees a consistent API regardless of which glasses the user is wearing, and AugmentOS handles the device-specific quirks underneath.

This is structurally important to this library because:

1. It's the **first cross-vendor abstraction** in smart glasses worth taking seriously.
2. An AugmentOS skill is partially a meta-skill — it teaches the abstraction, then points readers to the underlying vendor skills for hardware specifics.

## Key SDKs and surfaces

- **AugmentOS SDK (TypeScript / Bun)** — primary developer surface. Apps run as Node-style processes on a phone or cloud, communicating with the glasses via the AugmentOS Manager app.
- **AugmentOS Manager** — Android/iOS app that brokers between AugmentOS apps and the connected glasses. Required runtime component.
- **Mentra Mach1 firmware** — Mentra's own glasses hardware (open hardware, monocular display).
- **Supported third-party glasses** — list shifts; verify against the AugmentOS hardware compatibility page at authoring time.

## Skills that should eventually live here

| Skill | Domain |
|---|---|
| `augmentos-build` | The TypeScript/Bun SDK, app structure, deploying to Manager. |
| `augmentos-display` | The abstracted display API — text, lists, simple UI across vendors. |
| `augmentos-events` | The AugmentOS event model — head events, voice, button. |
| `augmentos-cross-vendor` | What's portable across glasses and what isn't; capability detection. |
| `mentra-mach1` | Mentra's own hardware, its specific capabilities, and when to target it directly. |

## Where to start (for contributors)

1. Read [`AGENTS.md`](../../AGENTS.md) for authoring rules.
2. Read the AugmentOS quickstart at <https://docs.augmentos.org>.
3. The lowest-risk first contribution is `augmentos-build` — the SDK quickstart is well-documented and the surface is small.
4. **Special note**: AugmentOS sits *above* hardware. A node here may reference a node in `brilliant/` or `even-realities/` — cross-provider wikilinks are encouraged here.

## Sources

- AugmentOS hub — <https://augmentos.org>
- AugmentOS docs — <https://docs.augmentos.org>
- AugmentOS Manager app — Play Store / App Store
- AugmentOS GitHub — <https://github.com/AugmentOS-Community>
- Mentra hardware — <https://mentra.glass>
