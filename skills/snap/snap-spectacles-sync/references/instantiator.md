---
name: snap-spectacles-sync-instantiator
summary: Instantiator — networked prefab instantiation; spawning the same object on every peer at once.
metadata:
  internal: true
---

# Instantiator

## Concept

The Instantiator is the Sync Kit primitive for spawning a prefab simultaneously on every connected peer. Instead of each peer running its own spawn logic (and risking divergence), one peer calls Instantiator and all peers receive a copy. The new instances are linked — their SyncEntities communicate.

## How Snap provides it

Per the Sync Kit overview:

> "Instantiator: Enables prefab instantiation across the entire network simultaneously."

### Usage

```typescript
@component
export class Spawner extends BaseScriptComponent {
  @input prefab: ObjectPrefab;
  private instantiator: Instantiator;

  onAwake(): void {
    this.instantiator = this.sceneObject.getComponent("Instantiator");
  }

  spawnNetworked(position: vec3): void {
    this.instantiator.instantiate(this.prefab, {
      position: position,
      // each peer ends up with an identical SceneObject at this position
    });
  }
}
```

(Exact API surface varies; verify against the Sync Kit version.)

### The compile-first warning

From the Sync Kit getting-started:

> "complete TypeScript compilation before instantiating prefabs to avoid corrupt components with broken script references."

If a script in the prefab fails to compile on any peer, that peer ends up with broken script references on the spawned instance. The local user often doesn't see the failure; the remote peer's lens silently misbehaves.

Mitigation:

- Wait for clean compile before triggering Instantiator.
- Use staged release channels so peers all run the same script versions.

### Ownership

The peer that called Instantiate is usually the initial owner of the spawned entity. Ownership can transfer (see [[ownership-model]]).

### Cleanup

When the owning peer disconnects, what happens to the spawned entity?

- It may persist if other peers retain references and own it.
- It may be destroyed if no peer claims ownership.
- Depends on Sync Kit configuration; check current behaviour.

### Common gotchas

- **Instantiator before connected** — Sync Kit may queue or drop. Wait for connected.
- **Instantiator with script that doesn't compile on remotes** — silent failures on remote peers.
- **Spawning many objects fast** — each is a network call. Throttle or batch.

## The transferable pattern

Networked spawning across multiplayer middleware:

- Photon: `PhotonNetwork.Instantiate`.
- Unity Netcode: `Spawn()`.
- Mirror: `NetworkServer.Spawn()`.
- Spectacles: `Instantiator.instantiate`.

The pattern is universal: one call, every peer sees the spawn, ownership defaults to the caller.

## Apply to your app

- Where in your lens do you spawn networked content? Is it gated on session state being "connected"?
- Do you have a clean-compile check before Instantiator is reachable?
- What's your cleanup story when the owning peer leaves?

## See also

[[sync-entity]] · [[ownership-model]] · [[../snap-spectacles-build/references/prefabs]]
