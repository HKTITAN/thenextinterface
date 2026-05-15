---
name: snap-spectacles-sync-session-lifecycle
summary: Session phases — pre-session, connecting, connected, disconnecting — and what your code does at each.
metadata:
  internal: true
---

# Session lifecycle

## Concept

A Connected Lens session goes through clear phases: the lens loads alone, then connects to peers, then runs as a shared session, then ends. Each phase needs different code behaviour. Mistakes here look like "the SyncEntity doesn't fire" or "my onAwake reads peer info that doesn't exist yet."

## How Snap provides it

Per the Sync Kit lifecycle docs (<https://developers.snap.com/spectacles/spectacles-frameworks/spectacles-sync-kit/lifecycle>):

### Phases

1. **Pre-session** — The lens has loaded, the SyncKit prefab is in the scene, but no session is active. Local state only; SyncEntities don't sync anything.
2. **Connecting** — A session is being established (the user triggered or accepted a join). Network state is initialising.
3. **Connected** — The session is live. SyncEntities sync; SessionController has peer info; networked events flow.
4. **Disconnecting / disconnected** — Session is ending or already ended. SyncEntities revert to local-only behaviour.

### What to do where

| Phase | Your code |
|---|---|
| Pre-session | Local-only logic. Don't read network state. Wire up subscriptions for the session start. |
| Connecting | Show "connecting" UI to the user. Don't write to SyncEntities yet — they haven't been negotiated. |
| Connected | Full multiplayer behaviour. Read peers, write SyncEntities, send Networked Events. |
| Disconnecting | Save important state locally. Show feedback. Don't try to push new state. |
| Disconnected | Local-only fallback. Optionally retry / rejoin. |

### Entering and leaving

- **Auto-start vs explicit start.** Some lenses auto-start a session on load; others require a user action (button to "join"). Choose based on your UX.
- **Auto-rejoin.** A transient disconnect may auto-rejoin; design for the case where state survives the gap.

### Common failure modes

- **Reading peer info in `onAwake`** — peers aren't there yet. Use the SessionController's `onSessionStart` event instead.
- **Instantiating networked prefabs pre-session** — the Instantiator may queue or drop the request. Wait for connected.
- **Not handling the disconnected phase** — your UI gets stuck mid-multiplayer when the network drops.

### Reconnection design

When a transient disconnect happens:

- The local user sees their state.
- Peers might disappear briefly.
- On reconnect, state syncs back up — possibly with conflicts.
- Plan the merge: do remote changes overwrite local? Local overwrite remote? Last-write-wins?

See [[conflict-resolution]] for the design space.

## The transferable pattern

Multiplayer-lifecycle phases are the same across vendors:

- Photon's room states.
- Mirror's connection states.
- Snap's Connected Lens session states.

Three rules:

1. **Treat "connected" as a property of the moment, not a permanent state.** It can come and go.
2. **Each phase has different valid operations.** Don't push state in disconnected.
3. **Design for reconnect explicitly.** "What happens to my state during the gap?" is a design question, not a runtime question.

## Apply to your app

- For each phase, does your UX show appropriate state to the user?
- Have you tested a disconnect-reconnect cycle? Not lab-simulated; actually pull WiFi.
- What does your code do if the session never reaches "connected" (e.g., the other peer doesn't join)?

## See also

[[session-controller]] · [[sync-entity]] · [[conflict-resolution]] · [[latency-patterns]]
