# Frontmatter — field-by-field spec

The full spec is [agentskills.io/specification](https://agentskills.io/specification). This file documents the fields we use, with examples and the validator's expectations.

## `SKILL.md` frontmatter

```yaml
---
name: snap-spectacles-sik
description: Load when the user is wiring pinch, poke, or gaze interactions on Snap Spectacles — AR buttons that don't fire, draggable objects, two-handed manipulation, custom interactors, or "why isn't my Interactable triggering." Don't load for general Lens Studio scene setup — use snap-spectacles-build.
license: MIT
metadata:
  author: HKTITAN
  version: "1.0.0"
  graph: true
  depends:
    - snap-spectacles-build
---
```

### Required

| Field | Rule |
|---|---|
| `name` | Lowercase a-z, 0-9, hyphens. ≤64 chars. **Must match the parent directory name.** No leading, trailing, or consecutive hyphens. |
| `description` | ≤1024 chars (hard spec ceiling), but **aim for ≤350**. Routing trigger — see below. |

### Recommended

| Field | Rule |
|---|---|
| `license` | `MIT` for this repo. Validator warns otherwise. |
| `metadata.author` | Your handle. `HKTITAN` for original contributions. |
| `metadata.version` | Semver. Start at `1.0.0`. |
| `metadata.graph` | `true` for every skill in this repo (local convention). |
| `metadata.depends` | Optional list of other skill names this skill assumes the agent has loaded. Validator resolves each entry. |

### Description rules

The description is what other skills *see in the index*. It must:

- Start with `Load when…`.
- Describe user intent in phrases the user actually types — not a workflow summary.
- Stay under ~350 chars / ~50 words / ~100 tokens.
- Include 2-3 trigger phrases ("why isn't my pinch firing," "ar button not clicking").
- End with `Don't load for: …` pointing at the sibling that handles the adjacent case.

The validator hard-fails over 1024 chars and warns over 600.

## Reference node frontmatter

```yaml
---
name: snap-spectacles-sik-hand-interactor
summary: Direct-pinch and direct-poke via HandInteractor; the canonical near-field input.
metadata:
  internal: true
---
```

### Required

| Field | Rule |
|---|---|
| `name` | Globally unique, kebab-case. Convention: `<skill-name>-<node-slug>`. |
| `summary` | One scannable line. The agent reads this before deciding to open the body. |
| `metadata.internal` | Must be exactly `true`. Hides the node from [skills.sh](https://skills.sh) discovery — only top-level `SKILL.md` files surface as skills. |

### Why `internal: true`

Without this flag, the [skills.sh](https://skills.sh) CLI would surface every reference node as a separate installable "skill." That's noisy and wrong — the node is a piece of a graph, not a standalone capability. The flag is read by the CLI and respected by the registry.

## Forbidden frontmatter fields

- `id` — collides with internal CLI fields.
- `created_at` / `updated_at` — git history is authoritative; don't duplicate it.
- `tags` — use clustering in the MoC instead.

The validator doesn't currently block these; the rule lives in code review.
