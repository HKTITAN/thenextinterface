# Onboarding pattern

How to write a skill that asks the **installing user** clarifying questions before recommending an implementation path.

## The problem

A developer installs this library and types "build me a HUD app for Meta glasses." The agent doesn't know:

- Which Meta device — Ray-Ban Display (HUD) vs Ray-Ban Meta (no display) vs Oakley?
- Does the developer own one of these, or are they building blind?
- Are they extending an existing iOS/Android app, or starting from scratch?

If the agent guesses, it ships the wrong path. Per [gstack's confusion protocol](https://github.com/garrytan/gstack): refuse to guess on architectural decisions; force the answer into the open.

## The pattern

Entry-point skills — `meta-wearables`, `snap-spectacles-build`, and any future cross-roads skill — include a `## First, ask the user` block immediately after the H1. The block is written **for the agent reading the skill**, instructing it to ask the user the listed questions before proceeding.

## Template

```markdown
## First, ask the user

Before recommending anything, get these answers:

1. **<Architecture question>** — short framing, then the option set with
   wikilinks routing to the specific skill or reference.
   - <Option A> → load [[../<skill>/SKILL]] and proceed
   - <Option B> → load [[../<other-skill>/SKILL]] and proceed
   - <Don't know yet> → walk the user through [[references/<matrix-node>]]
2. **<Constraint question>** — short framing, then the option set.
   - <Constraint A active> → emphasise the hardware-verified path
   - <Constraint A absent> → emphasise the simulator / preview path
3. <Etc.>
```

## Worked example — `meta-wearables`

```markdown
## First, ask the user

Before recommending anything, get these answers:

1. **Which Meta device are you targeting?**
   - Meta Ray-Ban Display → Web Apps path → [[../meta-display-webapps/SKILL]]
   - Ray-Ban Meta Gen 2 / Oakley HSTN / Vanguard → DAT → [[../meta-wearables-dat/SKILL]]
   - Ray-Ban Meta Gen 1 → DAT + constraints → [[references/gen-1-constraints]]
   - Multi-target / unsure → [[references/device-matrix]]

2. **Do you have the device physically, or building blind?**
   - Physical: include hardware-verification in every recipe.
   - Blind: lead with [[../meta-wearables-dat/references/mock-device-kit]]
     and preview-URL flows.
```

## When NOT to use the pattern

- A skill that's already specific (`meta-display-webapps`) doesn't ask "which Meta device?" again — that question was answered upstream. Only the entry-point skill asks.
- A reference node never has its own onboarding block. Refs are atomic and assume the parent skill ran the onboarding.

## Why this works for skill installers, not just authors

Skills.sh installs into the agent's working directory; the agent loads the SKILL.md at runtime. The "First, ask the user" block is the agent's instruction to itself — it reads the block as part of the skill body and follows it. The block survives every install and every agent because it's plain Markdown.

This was the user's reframe: the questions belong inside the skill, asked of the developer who installs it. Not asked of the repo author at authoring time.
