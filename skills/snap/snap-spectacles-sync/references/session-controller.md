---
name: snap-spectacles-sync-session-controller
summary: SessionController — the entry point for Connected Lens state, peers, and session lifecycle.
metadata:
  internal: true
---

# SessionController

## Concept

SessionController is the API surface for everything session-related: current session info, list of connected peers, lifecycle events. It's the "where am I in the network" object that your scripts query when they need to know who else is in the session, who's the host, and when the session changes.

## How Snap provides it

Per the Sync Kit overview (<https://developers.snap.com/spectacles/spectacles-frameworks/spectacles-sync-kit/overview>):

> "SessionController: Provides access to current session information through dedicated APIs."

### What it exposes

- Current session ID / handle.
- Local user info (your user ID in the session).
- List of connected peers (user IDs, display info if available).
- Whether the local user is the host.
- Session state (connecting, connected, disconnecting, disconnected).
- Events for peer join, peer leave, host change, session end.

### Typical use

```typescript
@component
export class MyNetworkScript extends BaseScriptComponent {
  private sessionController: SessionController;

  onAwake(): void {
    this.sessionController = global.scene.getSessionController();

    this.sessionController.onPeerJoined.add((peer) => {
      // a new peer joined; maybe show a welcome message
    });

    this.sessionController.onPeerLeft.add((peer) => {
      // cleanup peer-specific state
    });

    this.sessionController.onSessionEnd.add(() => {
      // session ended; persist state if needed
    });
  }
}
```

(Exact API surface varies by Sync Kit version; check the reference for the version you've installed.)

### Common gotchas

- **SessionController is not always available immediately.** During pre-session phase (before two peers connect), some methods return empty / null. Check session state before reading peer info.
- **Peer-joined fires for the local user too** in some configurations. Filter for "not me" if you're showing a welcome.
- **Session disconnects can be transient.** A network blip looks like "peer left" but the peer may rejoin. Pattern: track recent disconnects with a grace window before destroying their state.

### Versus SyncEntity

- SessionController is about the **session** — who's here, when did they arrive.
- SyncEntity is about a **specific object's networked state** — what's its value, who owns it.

You use both: SessionController to know who's in the room; SyncEntity to share state among them.

## The transferable pattern

Multiplayer middleware uniformly offers a SessionController-equivalent:

- Photon's `Room` and `PhotonNetwork`.
- Mirror's `NetworkManager`.
- Unity Netcode for GameObjects's `NetworkManager`.

The pattern transfers: one object answers "where am I in the network?"; another object answers "what's this entity's networked state?".

## Apply to your app

- What does your script need to know about the session — peer count, host identity, current state?
- Have you handled "session not yet ready" gracefully?
- Do you treat a brief disconnect as "peer left" or wait for a reconnect grace period?

## See also

[[sync-entity]] · [[session-lifecycle]] · [[host-vs-peer]] · [[connected-lens-onboarding]]
