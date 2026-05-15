---
name: snap-spectacles-sync-conflict-resolution
summary: Last-write-wins, deterministic merges, and the design choices you're making whether you know it or not.
metadata:
  internal: true
---

# Conflict resolution

## Concept

When two peers write to the same Storage Property at almost the same time, somebody's write is going to lose. The default behaviour — **last-write-wins** — is silent and not always what you want. Knowing what Sync Kit does by default, and when to override, prevents the "my edit disappeared" reports that erode trust in shared experiences.

## How Snap provides it

Sync Kit's default for Storage Properties is last-write-wins by network timestamp. Two writes from two peers race; the one that arrives at the server later overwrites the earlier.

### When last-write-wins is fine

- The property is monotonic (always increasing, e.g., a score).
- Two peers writing simultaneously is rare and the loss is acceptable.
- The user can re-do their edit easily.

### When last-write-wins is wrong

- Both peers are editing different parts of the same conceptual object (a shared drawing — both adding strokes; one loses).
- Order matters for correctness (a queue, a transaction).
- The user can't tell their write was lost.

### Strategies for "wrong"

1. **Per-user properties.** Each peer has their own Storage Property; conflicts disappear by avoiding shared writes.
2. **Append-only logs.** Networked Events log changes; the actual state is derived from the log. Conflicts become reorder problems, which are usually tolerable.
3. **CRDT-style merging.** Custom code that merges concurrent edits deterministically. Hard to get right; necessary for some apps (collaborative text, drawing).
4. **Ownership-first.** Only the owner can write; ownership transfer becomes the conflict point (and is well-defined; see [[ownership-model]]).
5. **Optimistic UI with rollback.** Each peer's edit applies locally immediately; if the network rejects it (someone else won), the UI rolls back.

### What Sync Kit doesn't handle for you

- Semantic merges (the merger logic that knows "these two edits compose").
- Eventual consistency contracts (the guarantee that all peers reach the same state).
- Order across multiple Storage Properties (each property has its own timeline; cross-property ordering is your problem).

### Common shapes that fall over

- **Two users editing the same field at once.** Last-write-wins loses one.
- **Quick repeated edits.** Network reordering can leave the slower peer's earlier-but-later-arriving write as the final value.
- **Race between Storage Property write and Networked Event.** Order not guaranteed.

## The transferable pattern

Conflict resolution in distributed systems:

- Operational Transform (Google Docs, collaborative editors).
- CRDT (eventual consistency without coordination).
- Last-write-wins (most multiplayer game frameworks by default).

Three rules:

1. **Know what your middleware does by default.** Don't be surprised by "the edit just disappeared."
2. **Prefer ownership-first over conflict resolution.** It's simpler and more predictable.
3. **Show users when their write loses.** Silent loss erodes trust.

## Apply to your app

- For each shared property, what does conflict look like? Is last-write-wins acceptable?
- Are there places you should switch to per-user properties or ownership-gated writes?
- What does the UX show when a user's write loses?

## See also

[[storage-properties]] · [[networked-events]] · [[ownership-model]] · [[latency-patterns]]
