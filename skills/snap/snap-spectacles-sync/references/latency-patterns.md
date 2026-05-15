---
name: snap-spectacles-sync-latency-patterns
summary: Designing UX that tolerates network latency — optimistic updates, interpolation, lag compensation, dead-reckoning.
metadata:
  internal: true
---

# Latency patterns

## Concept

Connected Lenses run over the open internet between peers' Spectacles. Latency is variable, often >100 ms, sometimes >500 ms. A lens that feels "snappy" at LAN latencies feels broken on a real network unless you've designed for the latency budget. The patterns are old (game-dev has solved this many times) but each has trade-offs you should pick on purpose.

## How Snap provides it

Sync Kit doesn't ship "latency compensation" as an API — it ships the primitives (Storage Properties, Networked Events) and leaves the design to you. The patterns below are universal across multiplayer middleware and apply on Sync Kit.

### Optimistic local update

When the local user acts, **apply the change locally immediately**, then send to the network. The local user sees instant feedback; the network propagates in the background.

```typescript
// User pressed the button:
this.scoreProp.setValue(this.scoreProp.getValue() + 10);  // local + network
this.uiText.text = "Score: " + this.scoreProp.getValue();  // already shows new value
```

Risk: if the network rejects the write (someone else won the conflict), you have to roll back. Plan for it.

### Interpolation

For continuous values (positions, rotations) updated less frequently than every frame, interpolate on the receiving side:

```typescript
// Receiver-side smoothing
private targetPosition: vec3 = vec3.zero();
private currentPosition: vec3 = vec3.zero();

positionProp.onValueChanged.add((newPos, oldPos, isFromRemote) => {
  if (!isFromRemote) return;
  this.targetPosition = newPos;
});

onUpdate(): void {
  this.currentPosition = vec3.lerp(this.currentPosition, this.targetPosition, 0.2);
  this.sceneObject.getTransform().setWorldPosition(this.currentPosition);
}
```

The lerp factor (0.2 here) trades responsiveness for smoothness. Higher = snappier but jitter visible; lower = smoother but lag visible.

### Dead reckoning

For moving objects, send position *and velocity*; receivers predict where the object will be using the velocity, only correcting when a new update arrives.

```typescript
// Predict on receivers
onUpdate(dt): void {
  this.predictedPosition = this.lastReportedPosition + this.lastReportedVelocity * dt;
}
```

Risk: visible "snap" when the prediction is wrong. Smooth the correction over a few frames.

### Send less, send better

- Throttle Storage Property updates to ~10-20 Hz instead of every frame.
- Only send when the value actually changed (Sync Kit may do this; verify).
- Coalesce burst writes.

### Designing UX for visible latency

Sometimes you can't hide latency. Then:

- Show "pending" state. The user knows their action is in flight.
- Provide undo / cancel if the action is reversible.
- Avoid time-critical interactions over high-latency networks (the lens isn't right for them).

## The transferable pattern

Latency-tolerant design in multiplayer games is decades-old:

- Quake 3's client-side prediction + server reconciliation.
- Counter-Strike's lag compensation.
- Any modern multiplayer game uses some combination of these.

Three rules:

1. **Local response is non-negotiable.** Optimistic update for any user action.
2. **Smooth remote updates.** Interpolate; never snap.
3. **Plan for the worst-likely network.** Test at 500 ms and 5% loss, not at LAN-perfect.

## Apply to your app

- Does every user action have immediate local response, or are you waiting for network roundtrip?
- Are continuous remote updates smoothed, or do remote-controlled objects "snap"?
- What does your lens feel like at 500 ms latency? Have you tested with a degraded network?

## See also

[[storage-properties]] · [[networked-events]] · [[conflict-resolution]]
