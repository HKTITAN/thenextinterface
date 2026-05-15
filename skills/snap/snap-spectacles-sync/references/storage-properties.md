---
name: snap-spectacles-sync-storage-properties
summary: Storage Properties — auto-synced typed state inside SyncEntities; the canonical "shared variable" abstraction.
metadata:
  internal: true
---

# Storage Properties

## Concept

A Storage Property is a typed variable that lives inside a SyncEntity and automatically syncs across all peers. Set it on one device; every other device's onValueChanged fires. It's the foundational primitive of shared state in Sync Kit.

## How Snap provides it

Per the Sync Kit overview:

> "Storage Properties: Enable data persistence within SyncEntities and automatically notify the network of state changes."

### Types

Sync Kit ships Storage Property variants for common types:

- `StorageProperty.forFloat`
- `StorageProperty.forInt`
- `StorageProperty.forVec3`
- `StorageProperty.forString`
- `StorageProperty.forBool`
- (other types — check the reference for the version installed)

For complex types, serialise to one of the above (e.g., JSON-stringify into a string).

### Usage

```typescript
this.scoreProp = StorageProperty.forInt("score", 0);
this.syncEntity.addStorageProperty(this.scoreProp);

this.scoreProp.onValueChanged.add((newVal, oldVal, isFromRemote) => {
  this.displayScore(newVal);
});

// later:
this.scoreProp.setValue(this.scoreProp.getValue() + 10);
```

### Persistence

Storage Properties persist across the session — they're not just for change-events. New peers joining the session receive the current value. Peers that disconnect and reconnect receive the current value.

What's **not** persistent:

- Across session lifetimes — if everyone leaves the session, the state is gone unless explicitly persisted to Snap Cloud or similar.
- Outside the SyncEntity — Storage Properties are scoped to their owning entity.

### Update frequency

- Setting a Storage Property triggers a sync. High-frequency updates (every frame) cost network bandwidth.
- For transforms updating every frame (e.g., a moving object), throttle: send every ~50-100 ms with interpolation on the receivers.
- Sync Kit may automatically rate-limit some changes; verify per version.

### Change-event semantics

`onValueChanged` fires with `(newValue, oldValue, isFromRemote)`. Always check `isFromRemote` to avoid loops:

```typescript
this.prop.onValueChanged.add((newVal, oldVal, isFromRemote) => {
  if (!isFromRemote) return;  // ignore my own writes
  this.applyRemoteChange(newVal);
});
```

### Common gotchas

- **High-frequency writes** flood the network. Throttle.
- **Big strings** can break or be truncated. Keep payloads small.
- **Reading immediately after setting** may not show the new value on remote peers — propagation has latency.

## The transferable pattern

Synchronised variables across multiplayer middleware:

- Photon: `OnPhotonSerializeView` writes; receivers read.
- Unity Netcode: `NetworkVariable<T>`.
- Mirror: `[SyncVar]`.
- Spectacles: `StorageProperty<T>`.

Three rules:

1. **Declare types, not blobs.** Type-safe properties avoid serialisation bugs.
2. **Throttle high-frequency updates.** Every frame is too often.
3. **Check `isFromRemote`** to avoid feedback loops.

## Apply to your app

- For each shared variable, is it the right type, and does its update frequency justify network cost?
- Are you guarding `onValueChanged` against your own writes?
- For continuous values (transforms, slider positions), are you sending diffs / throttling, or every frame?

## See also

[[sync-entity]] · [[networked-events]] · [[latency-patterns]]
