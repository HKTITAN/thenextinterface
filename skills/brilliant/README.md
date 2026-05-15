# Brilliant Labs

> Status: stub — no skills yet. Contribute the first one.

## What this is

Brilliant Labs is the open-source standout in the smart-glasses space. **Frame** and **Frame Glass** are MicroPython-programmable monocular display glasses where the firmware, hardware schematics, and SDK are public. There's no app-store gatekeeping — the developer flashes their app over Bluetooth, the glasses run it.

This is the most contributor-friendly platform in the library and aligns naturally with the open-source spirit of this repo. A Brilliant Labs skill is also the most useful "minimal display glasses" reference for readers comparing platforms.

## Key SDKs and surfaces

- **Frame SDK (Python)** — host-side Python library that pairs with Frame over BLE and uploads MicroPython programs. Primary surface for building.
- **MicroPython firmware (on-device)** — the actual runtime on Frame. Apps are small (Frame has limited RAM/flash); the SDK pushes them over BLE.
- **Noa** — Brilliant's reference AI assistant app for Frame. Useful as a code example rather than a platform.
- **Frame Studio (web)** — browser tool for connecting to Frame, sending code, and inspecting state.
- **Lua API (legacy)** — predecessor to the MicroPython SDK; some examples still in the wild.

## Hardware specifics that shape the skills

- Monocular display (right eye), ~640×400 px resolution, ~20° FOV (verify against latest spec).
- 80 mAh battery; the runtime cost of every frame matters a lot.
- Built-in camera (low-res) and microphone.
- BLE-only host link (no Wi-Fi); large payloads stream slowly.

These constraints make Brilliant Labs a *very* different target from Spectacles or MRBD — it's closer to an embedded-systems mindset.

## Skills that should eventually live here

| Skill | Domain |
|---|---|
| `brilliant-frame-build` | Pairing, uploading code, the MicroPython programming model. |
| `brilliant-frame-display` | The 640×400 display API, drawing primitives, text rendering, battery cost per frame. |
| `brilliant-frame-camera` | Capturing and sending camera frames over BLE, the bandwidth budget. |
| `brilliant-frame-design` | UX patterns for monocular minimal displays — single-line text, glanceable status. |
| `brilliant-noa` | What the Noa reference app teaches about LLM-on-glasses patterns. |

## Where to start (for contributors)

1. Read [`AGENTS.md`](../../AGENTS.md) for authoring rules.
2. Skim [`.agents/shared/adding-a-provider.md`](../../.agents/shared/adding-a-provider.md).
3. The lowest-risk first contribution is `brilliant-frame-build` — pairing and code upload are well-documented and stable.

## Sources

- Brilliant Labs developer hub — <https://docs.brilliant.xyz>
- Frame SDK — <https://docs.brilliant.xyz/frame/building-apps-sdk>
- Frame hardware overview — <https://brilliant.xyz/products/frame>
- Open-source firmware — <https://github.com/brilliantlabsAR/frame-codebase>
- Noa reference app — <https://github.com/brilliantlabsAR/noa-flutter>
