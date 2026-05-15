---
name: snap-spectacles-sync-networked-events
summary: Networked Events — fire-and-forget messages across peers; the right tool for "X happened" not "state is Y".
metadata:
  internal: true
---

# Networked events

## Concept

Networked Events are one-shot messages: peer A fires an event, peers B and C receive it once. Unlike Storage Properties (continuous state), Networked Events are episodic — "the user clicked the button," "the round ended," "spawn an effect at this position." Using Storage Properties for events (or vice versa) is a common modelling mistake.

## How Snap provides it

Per the Sync Kit overview:

> "Networked Events: Allow one-time message transmission across the network between SyncEntities."

### Usage shape

```typescript
this.fireEffect = this.syncEntity.createEvent("FireEffect", {
  position: vec3.zero(),
  intensity: 1.0,
});

this.fireEffect.bindEvent((data) => {
  this.spawnEffectAt(data.position, data.intensity);
});

// later, from the user who triggered the action:
this.fireEffect.fire({ position: hitPoint, intensity: 0.8 });
```

(Exact API varies by Sync Kit version.)

### Properties

- Events are **fire-and-forget** — no acknowledgement, no retries.
- They carry payload data (typed by your event definition).
- They fire on every peer in the session (including the sender, optionally).

### When to use Events vs Storage Properties

| Want | Use |
|---|---|
| "When did this happen?" | Networked Event |
| "What's the current state?" | Storage Property |
| "Spawn an effect" | Networked Event |
| "The score is 47" | Storage Property |
| "Round started" | Networked Event |
| "Round is in progress" | Storage Property |

A common pattern: an Event triggers the action *and* a Storage Property holds the resulting state:

```
Event: "score-increased" (payload: by 10)
Storage: "score" (now 47)
```

The Event drives feedback (animation, sound); the Storage Property drives display and late-joiner state.

### Reliability

Networked Events are not guaranteed delivery in some configurations. If you're using an Event for critical state, also update a Storage Property so late joiners and reconnects see the state.

### Common gotchas

- **Using Events for state** — late joiners don't see events fired before they arrived. Their state is wrong.
- **Using Storage Properties for events** — they fire onValueChanged once per change, but "spawn an effect" doesn't have a state value. You end up incrementing a counter just to fire a change event.
- **Sender receives own event** — depending on config; check and filter if needed.

## The transferable pattern

Multiplayer middleware uniformly distinguishes "state" and "events":

- Photon: SyncedProperties vs RPCs.
- Mirror: SyncVar vs Cmd/Rpc.
- Spectacles Sync Kit: Storage Property vs Networked Event.

The rule: pick the right one. State for "what is true now"; event for "what just happened."

## Apply to your app

- For each network call you're making, is it state or event?
- Are you using events for things late-joiners need to know? Pair with a Storage Property.
- Are you using state for one-shot things? Switch to event.

## See also

[[sync-entity]] · [[storage-properties]] · [[instantiator]]
