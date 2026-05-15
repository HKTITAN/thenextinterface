# AGENTS.md

Guidance for AI coding agents working in this repository. Format: [agents.md](https://agents.md).

## What this repo is

A library of [Agent Skills](https://agentskills.io/specification) that teach any coding agent how to build apps for display-class smart glasses — Meta Ray-Ban Display, Snap Spectacles, and the platforms coming after them. Skills are organized by **provider** so the library can grow without re-architecture.

This is not "skills about wearables in general." Each skill assumes a target vendor and is dense with that vendor's specific gotchas, version-dependency tables, and concrete API surfaces. Every reference node ends with an "Apply to your app" section — the user is building their app, not Meta's or Snap's.

This repo contains **only Markdown** — no source code to compile, no runtime to ship. The Python validator at `scripts/validate.py` is the only thing executed; it has no runtime dependencies beyond the Python 3.12 standard library.

## Project layout

```
.
├── AGENTS.md                      # this file
├── README.md                      # human-facing intro + install + paste-into-agent block
├── GUIDELINES.md                  # the design bible for display wearables
├── LICENSE                        # MIT
├── .gitignore
├── .markdownlint.jsonc
├── .github/workflows/validate.yml # runs `python scripts/validate.py` on push and PR
├── scripts/validate.py            # the only executable in the repo
├── .agents/                       # contributor-facing per-agent rules (loaded by some tools)
│   ├── README.md
│   ├── shared/                    # rules every agent follows when authoring
│   └── <agent>.md                 # per-agent overrides (claude-code, codex, cursor)
└── skills/
    ├── <provider>/                # provider namespace — meta, snap, xreal, brilliant, ...
    │   └── <skill-name>/
    │       ├── SKILL.md           # spec-compliant frontmatter + Map of Content + required sections
    │       └── references/        # spec-standard subdirectory for atomic concept nodes
    │           └── *.md
    └── <stub-provider>/
        └── README.md              # contribution-only — no SKILL.md yet
```

The closest `AGENTS.md` to the file you're editing wins; only this top-level one exists today.

## The 11 v1 skills

| Skill | Provider | Domain |
|---|---|---|
| `meta-wearables` | meta | router + capability matrix across Meta devices |
| `meta-display-webapps` | meta | HTML/CSS/JS apps for Meta Ray-Ban Display |
| `meta-wearables-dat` | meta | iOS Swift + Android Kotlin via Device Access Toolkit |
| `meta-display-design` | meta | glanceable HUD UX for additive displays |
| `snap-spectacles-build` | snap | Lens Studio, TypeScript, first lens, deployment |
| `snap-spectacles-sik` | snap | Spectacles Interaction Kit — pinch, poke, gaze, manipulation |
| `snap-spectacles-sync` | snap | Connected Lenses — Sync Kit, multiplayer |
| `snap-spectacles-ai` | snap | SnapML, Remote Service Gateway, ASR, Snap Cloud |
| `snap-spectacles-navigation` | snap | Custom Locations, Places API, Navigation Kit |
| `snap-spectacles-mobile-kit` | snap | BLE + phone companion + Arduino integration |
| `snap-spectacles-design` | snap | FOV, comfort, performance, publishing |

## The design bible

[`GUIDELINES.md`](./GUIDELINES.md) at the repo root is the cross-vendor design reference for display wearables. When a skill makes a design recommendation, it should be traceable to a section of GUIDELINES.md. The provider-specific design skills (`meta-display-design`, `snap-spectacles-design`) **apply** the guidelines to a specific vendor; GUIDELINES.md is the foundation.

Rules:

- When a vendor doc disagrees on a *specific value* (viewport size, exact font floor), follow the vendor.
- When a vendor doc is silent on a *principle* (when to body-lock, how to encode state), follow GUIDELINES.md.
- When you find a principle that needs updating, update GUIDELINES.md (with rationale). Don't fork the principles into the vendor skill.

## The 4 stub providers

Each is a folder with only a `README.md` describing the platform and how to contribute the first skill. The validator treats them as legal but skips them.

| Provider | What goes here |
|---|---|
| `xreal` | Nebula SDK — Xreal Air, Air 2, One, Beam Pro. DP-tethered display glasses with Unity / Web. |
| `brilliant` | Brilliant Labs Frame and Frame Glass — MicroPython, open-source, monocular display. |
| `mentra` | AugmentOS — open-source operating system spanning multiple smart-glasses vendors. |
| `even-realities` | G1 + neighbors (Solos AirGo, Halliday) — minimal-display class glasses. |

## Authoring rules

When adding or editing a skill, follow these rules — CI enforces the structural ones.

### `SKILL.md` frontmatter (Agent Skills spec)

```yaml
---
name: <matches-dir-name>       # lowercase a-z, 0-9, hyphens; ≤64 chars; no leading/trailing/consecutive hyphens
description: <≤1024 chars>     # routing trigger — see "Description rules" below
license: MIT
metadata:
  author: HKTITAN              # use your handle if contributing
  version: "1.0.0"
  graph: true
  depends:                     # optional — list other skill names this one depends on
    - <other-skill-name>
---
```

### Description rules (the routing trigger)

The description **is the routing trigger** — the only thing in the index for every session. Per [Perplexity's skill-engineering write-up](https://research.perplexity.ai/articles/designing-refining-and-maintaining-agent-skills-at-perplexity):

- Start with `Load when…`.
- Describe **user intent** in phrases the user would actually type — not a workflow summary.
- Keep it under **350 chars / ~50 words / ~100 tokens** (the validator warns above 600).
- Include 2-3 trigger phrases users say when frustrated.
- End with `Don't load for: …` pointing at the sibling skill that handles the adjacent case.

Example:

```yaml
description: Load when the user is wiring pinch, poke, or gaze interactions on Snap Spectacles — AR buttons that don't fire, draggable objects, two-handed manipulation, custom interactors, or "why isn't my Interactable triggering." Don't load for general Lens Studio scene setup — use snap-spectacles-build.
```

### Required `SKILL.md` body sections

The validator requires all five — they make the skill scannable, decidable, verifiable.

1. **`## When to load`** — explicit positive triggers (the phrases users say) **and** "Don't load for" lines pointing at the sibling skill that owns the adjacent surface. This is your defense against [Perplexity's #1 failure mode](https://research.perplexity.ai/articles/designing-refining-and-maintaining-agent-skills-at-perplexity): off-target side effects.
2. **`## Decide first`** — the architecture questions the dev must answer before writing code. Gstack's confusion protocol: refuse to guess on architectural decisions.
3. **Map of content** — the graph itself. Use section headings (Foundations, Interaction, etc.) and one-line descriptions per `[[wikilink]]`. Don't dump prose here.
4. **`## Verify`** — a checklist of boxes the dev must tick before shipping. Atomic verification.
5. **`## Smoke test`** — 2-3 questions a correctly-loaded agent should be able to answer, citing the expected reference node paths. Eval-first.

Entry-point skills (`meta-wearables`, `snap-spectacles-build`, and any future cross-roads skill) also include:

- **`## First, ask the user`** — the onboarding-pattern block. See [`.agents/shared/onboarding-pattern.md`](.agents/shared/onboarding-pattern.md).

### Reference node frontmatter

```yaml
---
name: <skill-name>-<node-slug>   # globally unique, kebab-case
summary: <one-line description>  # shown to the agent before reading the body
metadata:
  internal: true                 # hides this from skills.sh CLI discovery
---
```

### Reference node body contract

Every reference node delivers four sections, in this order. The validator enforces them.

1. **`## Concept`** — one paragraph in plain English. Only the framing — don't restate what the model already knows.
2. **`## How <Vendor> provides it`** — the version-specific, citation-anchored reality. Exact class name, the SDK module path, the actual viewport pixel count, the EMG → arrow-key mapping, the surprising constraint. **Cite the doc URL inline**. This is the high-signal part — per Perplexity, "if the implementation is easy to explain, the model already knows it. Delete it."
3. **`## The transferable pattern`** — the rule that applies across vendors. What's true on Meta and Snap and Xreal? Separating the pattern from the vendor specifics is what makes the skill durable.
4. **`## Apply to your app`** — 2-3 concrete prompts the reader answers about their own thing. The reader is building their app, not Meta's.

If a node has only #1 and #2, it's a content dump, not a skill. Reject in review.

Optional 5th section: **`## See also`** — a single line of `·`-separated wikilinks to siblings.

### Wikilink conventions

- `[[references/foo]]` — same-skill link.
- `[[../<sibling-skill>/references/foo]]` — same-provider, sibling skill.
- `[[../<sibling-skill>/SKILL]]` — same-provider, sibling MoC.
- `[[../../<provider>/<skill>/references/foo]]` — **cross-provider** node.
- `[[<provider>/<skill>/references/foo]]` — absolute from `skills/`; also resolved.
- `[[foo|display text]]` — alias form when the slug isn't ideal prose.

Don't introduce a new wikilink target without creating the corresponding file.

### Document length

- **`SKILL.md`**: aim under 200 lines. Hard ceiling is the spec's ~5,000 tokens / ~500 lines.
- **Reference nodes**: aim under 80 lines. Atomic ≠ comprehensive. If a node is sprawling, split it.

## Adding a new skill

1. Create `skills/<provider>/<name>/SKILL.md` with valid frontmatter (`name` matching the directory).
2. Add `skills/<provider>/<name>/references/` with at least three nodes.
3. Cross-link the new skill from at least one existing skill's MoC.
4. Update the skill table in `README.md` and the table in `AGENTS.md` above.

## Adding a new node to an existing skill

1. Create `skills/<provider>/<skill>/references/<topic>.md` with frontmatter (`name`, `summary`, `metadata.internal: true`).
2. Add a `[[references/<topic>]]` line to the skill's `SKILL.md` MoC under the right section.
3. Add inbound links from at least one related node so it's discoverable through traversal.

## Adding a new provider

See [`.agents/shared/adding-a-provider.md`](.agents/shared/adding-a-provider.md). Short version:

1. Create `skills/<provider>/` and add a `README.md` describing the platform, the SDKs, and the skills that should eventually exist there.
2. List the provider in `README.md` under "Stubs" and in `AGENTS.md` under "The 4 stub providers."
3. When the first real skill lands, promote the provider out of the stub table.

## Validation

Run the local validator before opening a PR. CI runs the same script on every PR and push to `main`.

```bash
python scripts/validate.py
```

The validator checks:

- Every `SKILL.md` has spec-compliant frontmatter (`name` matches dir, `description` ≤ 1024 chars).
- Every `SKILL.md` body has the five required sections (`## When to load`, `## Decide first`, `## Verify`, `## Smoke test`, plus a Map of Content section).
- Every `references/*.md` has `name`, `summary`, and `metadata.internal: true`.
- Every reference node body has the four required sections (Concept, How `<Vendor>` provides it, The transferable pattern, Apply to your app).
- Every wikilink `[[...]]` resolves to an existing file (wikilinks inside inline code spans are ignored).
- `metadata.depends` entries resolve to real skill directories.
- No orphan nodes — every reference is reachable from at least one `SKILL.md` via wikilink traversal.

## Style

- Use em-dash `—` (U+2014), not `--`.
- Don't add emojis to skill content unless the user asked.
- Code fences must specify a language.
- Keep node titles imperative or noun-phrase, not full sentences.
- One blank line between sections; no trailing whitespace.
- Cite sources concretely. "The Meta docs" is not a citation; `wearables.developer.meta.com/docs/develop/dat/lifecycle-events/` is.
- Don't reproduce vendor brand assets, design tokens, or copy verbatim — describe the *pattern*.

## Things NOT to do

- **Don't** add `nodes/` — the spec-standard directory is `references/`.
- **Don't** create hidden auto-generated files; everything is hand-authored.
- **Don't** rewrite the skill-graph structure into single monolithic SKILL.md files — the graph layout is intentional.
- **Don't** introduce a build step or `package.json` — this repo is pure Markdown by design.
- **Don't** document things the model already knows (the obvious API call, the well-known framework method). Per Perplexity: "if the implementation is easy to explain, the model already knows it — delete it."
- **Don't** railroad with command-by-command instructions. Prescribe outcomes; the model picks the commands.
- **Don't** ship a node without an "Apply to your app" section. The whole point is utility, not trivia.
- **Don't** change a SKILL.md's description after merge without re-running the smoke test. Per Perplexity: "If you're changing the description after your Skill has been merged, you are off track."
- **Don't** treat the vendor's docs as eternal. Note "as of YYYY-MM" beside any spec value that's likely to drift (version numbers, dev-preview status).

## Append-mostly maintenance (the Gotchas Flywheel)

When a real failure surfaces in someone's build:

1. Add a gotcha to the relevant reference node — don't lengthen the instructions.
2. If routing fails, **tighten the description** and add a negative trigger to `## When to load`.
3. Update the smoke test if the failure exposes a missed expectation.

Resist the urge to refactor old nodes when adding new ones. Skills should append; the graph keeps its shape over time.

## Commit / PR conventions

- Conventional Commits: `feat:`, `fix:`, `docs:`, `refactor:`, `chore:`.
- One skill / one concern per PR. Cross-skill renames are fine in a single PR.
- PR description should mention which skills were touched and link to any external sources cited.

## License

MIT. By contributing, you agree your contributions are MIT-licensed.
