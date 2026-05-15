# Xreal

> Status: stub — no skills yet. Contribute the first one.

## What this is

Xreal (formerly Nreal) ships DP-tethered display glasses — Xreal Air, Air 2, Air 2 Ultra, Xreal One, and Beam Pro — that present a virtual screen or 3D content while tethered to a host (phone, PC, Beam Pro compute puck). Unlike the standalone glasses in this library's other providers, Xreal is dominantly a **DisplayPort + companion compute** model: rendering happens on the host, the glasses are an optical surface plus sensors.

This makes Xreal distinct in two ways relevant to skills here:

1. The dev surface is large because anything that can output to DisplayPort/USB-C can drive the glasses, but **spatial / SLAM features depend on the model** (Air 2 Ultra and One have 6DoF; Air 2 has 3DoF).
2. The SDK landscape is fragmented — there's the Nebula app on the host side, the Xreal NRSDK for Unity, the Xreal Light SDK for older devices, and a WebXR path via Beam Pro.

## Key SDKs and surfaces

- **Nebula** — host-side application that hosts virtual displays, AR space, and 6DoF when supported.
- **NRSDK (Xreal SDK for Unity)** — Unity package for building AR apps that run on the glasses. Hand tracking, plane detection, image targets.
- **WebXR via Beam Pro** — Beam Pro is the Android-based compute puck; it ships Chromium with WebXR support, making Xreal an accessible WebXR target.
- **MR-DSP / Spatial Display** — the spatial / 6DoF runtime built into newer glasses.

## Skills that should eventually live here

| Skill | Domain |
|---|---|
| `xreal-nrsdk-unity` | Building AR apps with NRSDK in Unity — plane detection, image targets, controller. |
| `xreal-webxr-beam-pro` | WebXR experiences delivered through Beam Pro's Chromium. |
| `xreal-spatial-display` | Working with the spatial/6DoF runtime — Air 2 Ultra and One. |
| `xreal-display-modes` | Virtual screen vs Air Casting vs MR — when to use which and the trade-offs. |
| `xreal-design` | UX patterns for DP-tethered display glasses — comfort, FOV (~45-50°), eye box. |

## Where to start (for contributors)

1. Read [`AGENTS.md`](../../AGENTS.md) for authoring rules.
2. Skim [`.agents/shared/adding-a-provider.md`](../../.agents/shared/adding-a-provider.md) for the promotion workflow.
3. Pick a skill from the table above. The lowest-risk first contribution is `xreal-design` — it's spec-light and high-value for cross-platform readers.

## Sources

- Xreal developer hub — <https://developer.xreal.com>
- NRSDK documentation — <https://docs.xreal.com>
- Beam Pro overview — <https://www.xreal.com/beampro/>
- Xreal hardware comparison — <https://www.xreal.com/compare>
