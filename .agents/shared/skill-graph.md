# Skill-graph authoring

How to write a skill in this repository so it works as a graph, not a document.

## Why a graph

The flat-`SKILL.md` pattern asks the agent to read the whole file before deciding whether the skill is even relevant. A graph asks the agent to scan node *descriptions* first, follow only the links it needs, and read full bodies only when the task calls for them. Most decisions happen before the agent reads a single complete file.

This pattern was popularised by [Akshay Pachaar's "Skill Graphs > SKILL.md"](https://x.com/akshay_pachaar/status/2024848778415755327) and is consistent with [Perplexity's progressive-disclosure ladder](https://research.perplexity.ai/articles/designing-refining-and-maintaining-agent-skills-at-perplexity): metadata → instructions → resources.

## The unit

Each reference node captures **one complete thought** about one specific thing. If a node tries to explain two ideas, split it. If a node is so small it can't stand alone, fold it into a sibling.

A good test: a reader who lands on the node from a deep link should be able to act on it without reading the parent `SKILL.md`. If they can't, the node is missing context.

## The Map of Content

`SKILL.md` is the Map of Content for its skill. It's not a tutorial. It's a directory of nodes with one-line descriptions and `[[wikilinks]]`.

Use section headings to cluster nodes by topic (`## Foundations`, `## Hand interaction`, `## Performance`). The agent uses section names as routing hints — "the user is asking about performance, so I want the Performance cluster."

Don't dump prose in the MoC. If a paragraph wants to live in `SKILL.md`, it usually wants to live in a node.

## Linking

The wikilink syntax this repo uses:

| Form | Meaning |
|---|---|
| `[[references/foo]]` | Same skill, references/ explicit |
| `[[foo]]` | Same skill, bare slug — equivalent to the above |
| `[[../<skill>/references/foo]]` | Sibling skill in the same provider |
| `[[../<skill>/SKILL]]` | Sibling skill's MoC |
| `[[../../<provider>/<skill>/references/foo]]` | Cross-provider node |
| `[[<provider>/<skill>/references/foo]]` | Cross-provider — absolute from `skills/` |
| `[[foo|display text]]` | Aliased link, when the slug isn't ideal prose |

The validator resolves all of these. Every wikilink target must exist; a broken link fails CI.

Cross-provider links are encouraged. The whole library is one graph — a Snap performance node about thermal throttling is genuinely useful from inside a Meta design node, and vice versa.

## Append-mostly

Resist refactoring old nodes when you add new ones. The graph stabilises through accretion, not rewrites. When a real failure surfaces in someone's build, add a gotcha to the nearest existing node; don't restructure a cluster to make room.

This is the "Gotchas Flywheel" pattern from Perplexity. Skills get better by absorbing failures, not by being rewritten.
