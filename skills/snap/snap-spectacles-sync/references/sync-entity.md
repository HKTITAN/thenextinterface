---
name: snap-spectacles-sync-sync-entity
summary: SyncEntity — the component that makes a script networked; the fundamental unit of shared state.
metadata:
  internal: true
---

# SyncEntity

## Concept

A SyncEntity is a script-component that "turns on" networking for a SceneObject. Attach it, declare which properties should sync via Storage Properties, and Sync Kit handles the wire format, the network calls, and the change notifications. From the application script's perspective, the sync is mostly invisible — you set properties locally; remote peers see the change.

## How Snap provides it

Per the Sync Kit overview:

> "SyncEntity: Converts any script into a networked entity capable of synchronizing data across connected devices."

### Anatomy

A SyncEntity wraps a SceneObject + script. Add it to a prefab or to a scene-instanced object. From script:

```typescript
@component
export class NetworkedBall extends BaseScriptComponent {
  private syncEntity: SyncEntity;
  private positionProp: StorageProperty<vec3>;

  onAwake(): void {
    this.syncEntity = new SyncEntity(this);
    this.positionProp = StorageProperty.forVec3("position", vec3.zero());
    this.syncEntity.addStorageProperty(this.positionProp);

    this.positionProp.onValueChanged.add((newPos, oldPos, isFromRemote) => {
      this.sceneObject.getTransform().setWorldPosition(newPos);
    });
  }

  movedLocally(newPos: vec3): void {
    this.positionProp.setValue(newPos);
    // sync propagates to peers
  }
}
```

(Actual API surface varies by Sync Kit version; verify against the version's reference.)

### What gets synced

- Storage Properties (declared by the SyncEntity).
- Networked Events fired through the entity.
- Optionally, the entity's existence itself (via Instantiator).

What's **not** synced:

- Local-only state in the same script that isn't a Storage Property.
- Component references — you sync data, not object graphs.

### Per-instance vs prefab

- A SyncEntity on a scene-instanced prefab is unique to that instance.
- If you instantiate a prefab via the Instantiator, the new instance is networked across all peers.
- Multiple instances of the same prefab have independent SyncEntities.

### Common failure modes

- **Forgetting to add Storage Properties** — the SyncEntity exists but doesn't sync anything.
- **Setting Storage Property in `onAwake` of a different script** — the sync entity may not be initialised yet. Use `onStart`.
- **Treating remote changes as local** — listen for `isFromRemote` in onValueChanged to avoid loops (you set a value → it fires onValueChanged → you set it again → loop).

## The transferable pattern

Networked-object abstractions across multiplayer middleware look like this:

- Photon: `PhotonView` + `OnPhotonSerializeView`.
- Unity Netcode: `NetworkBehaviour` + `NetworkVariable<T>`.
- Mirror: `NetworkBehaviour` + `[SyncVar]`.
- Spectacles Sync Kit: SyncEntity + StorageProperty.

The pattern transfers: declarative properties, change notifications, and a clean line between "syncs" and "doesn't sync."

## Apply to your app

- For each piece of state in your lens, is it local-only or shared? Declare explicitly.
- Are you using `isFromRemote` to avoid update loops?
- Have you tested with two peers actively writing the same property at once?

## See also

[[storage-properties]] · [[networked-events]] · [[instantiator]] · [[ownership-model]]
