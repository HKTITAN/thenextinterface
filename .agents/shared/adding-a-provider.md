# Adding a new provider

How to bring a new vendor (Xreal, Brilliant Labs, Mentra/AugmentOS, Even Realities, Solos, Halliday, Apple, Google, or anyone after) into the library.

## Step 0 — Decide it's a real provider

A provider belongs in this library if **all four** are true:

1. It ships glasses or a glasses-class wearable that runs developer code.
2. It has a publicly accessible SDK or documentation.
3. The development path is non-trivial enough that an agent benefits from skill-graph guidance.
4. Either the platform is publicly available **or** the dev preview is open to general developers.

If a platform is closed-beta with no public docs, it's not ready for this library.

## Step 1 — Create the stub

Create `skills/<provider>/` (lowercase, hyphens, no underscores). Add a single `README.md` with this template:

```markdown
# <Provider name>

> Status: stub — no skills yet. Contribute the first one.

## What this is

<One paragraph: what the platform is, what hardware it runs on, what
makes it distinct from the providers already covered.>

## Key SDKs and surfaces

- <SDK 1> — <one-line>
- <SDK 2> — <one-line>
- ...

## Skills that should eventually live here

| Skill | Domain |
|---|---|
| `<provider>-<surface-1>` | <what it covers> |
| `<provider>-<surface-2>` | <what it covers> |

## Where to start (for contributors)

1. Read [AGENTS.md](../../AGENTS.md) for authoring rules.
2. Read the canonical vendor docs at <URL>.
3. Pick a skill from the table above and run [.agents/shared/adding-a-provider.md](../../.agents/shared/adding-a-provider.md).

## Sources

- <URL 1>
- <URL 2>
```

## Step 2 — Register the stub

- Add the provider to the **Stubs** table in `README.md`.
- Add the provider to **The 4 stub providers** table in `AGENTS.md` (rename the heading if the count is off).

## Step 3 — Build the first skill

Once you're ready to author:

1. Create `skills/<provider>/<provider>-<first-surface>/SKILL.md` with valid frontmatter (`name` matches dir).
2. Add `skills/<provider>/<provider>-<first-surface>/references/` with at least three nodes.
3. Cross-link the new skill from at least one existing skill's MoC — usually the closest design or interaction skill in another provider.
4. Run `python scripts/validate.py` until it passes.

## Step 4 — Promote out of stub

When the provider has at least one shipped skill:

- Remove the provider from the Stubs table in `README.md`.
- Add a full Providers section (or merge into the existing one) listing every skill in the provider.
- Update `AGENTS.md`: move the provider from the stub table into the main "v1 skills" table (rename the section as needed).

## Naming conventions

- Provider folder: short, lowercase, hyphen-separated. `xreal`, `brilliant`, `mentra`, `even-realities`. Not `xreal-inc` or `xreal_glasses`.
- Skill names: prefixed with the provider slug. `xreal-air-nebula`, not `air-nebula`.
- This avoids collisions when the agent installs multiple skill libraries.

## What if my provider doesn't fit the SKILL.md body contract?

The contract — **Concept → How &lt;Vendor&gt; provides it → The transferable pattern → Apply to your app** — is platform-agnostic by design. If a node genuinely can't fit, you probably have a node that's covering two things. Split it.

If the platform is so different that the contract really can't apply (e.g., a hardware-only platform with no SDK), this library is probably not the right home — open an issue first.
