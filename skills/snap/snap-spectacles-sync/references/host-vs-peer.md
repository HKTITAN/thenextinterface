---
name: snap-spectacles-sync-host-vs-peer
summary: Authority models — who owns state, when ownership transfers, what host migration costs your UX.
metadata:
  internal: true
---

# Host vs. peer authority

## Concept

In any multiplayer session, **somebody has to be the source of truth** for shared state. Sync Kit lets you pick the model: host-authoritative (one user is the authority; others read), peer-authoritative (each user owns their own state), or hybrid. Choosing right matters because the wrong model makes conflict resolution and migration painful.

## How Snap provides it

Sync Kit exposes session info through SessionController including host identity. The actual authority model is shaped by how you design your SyncEntities and their Storage Properties.

### Host-authoritative

- One user is the host (typically the user who started the session).
- The host writes shared state; other peers read and observe.
- Other peers' actions are sent as Networked Events the host processes.
- Host migration: when the host disconnects, another peer is promoted.

**When to use:** game-like lenses where one authoritative simulation runs (the host) and others view; turn-based games; anything where state divergence is bad.

**Risks:** host disconnect is a real outage even with migration; host's network has more responsibility.

### Peer-authoritative

- Each peer owns its own SyncEntities.
- Peers write to their own; read others'.
- No single point of failure.

**When to use:** parallel-experience lenses where each user has their own "thing" visible to others (avatars, drawings, placed objects).

**Risks:** conflicts when two peers try to act on the *same* object.

### Hybrid

- Some entities are host-owned; some are peer-owned.
- Most real multiplayer lenses are hybrid.

**When to use:** almost everywhere. World state (rules, scores) on host; per-user state (cursor, drawing) per-peer.

### Host migration

When the host disconnects:

- Sync Kit promotes another peer to host (configurable; usually the next-eldest peer).
- State that was on the host must already be in shared SyncEntities to survive — host migration only transfers ownership, not unsynced local state.
- There's a transition gap (~hundreds of ms) where reads may be stale.

Design for migration:

- Don't store critical state only in host-local memory.
- Show transient UI ("changing host…") during migration.
- Test migration explicitly.

### Ownership transfer for individual SyncEntities

Beyond session-level host migration, individual SyncEntities can transfer ownership. Useful for "the user picks up an object, now they own it." Implementation depends on Sync Kit version; check current docs.

## The transferable pattern

Authority models are universal in multiplayer middleware:

- Photon's MasterClient = host.
- Unity Netcode's "host mode" = host-authoritative.
- Spectacles Sync Kit = same family.

Three rules across vendors:

1. **Pick the model up front.** Don't decide ownership case-by-case as you go.
2. **Plan for the authority changing.** Host migration, ownership transfer.
3. **Critical state lives in shared entities,** never only on one peer.

## Apply to your app

- Which authority model fits your lens — host, peer, hybrid?
- Is any critical state currently only on the host? Move it to a SyncEntity.
- Have you tested host migration? (Disconnect the host; does the lens continue?)

## See also

[[session-controller]] · [[session-lifecycle]] · [[ownership-model]] · [[conflict-resolution]]
