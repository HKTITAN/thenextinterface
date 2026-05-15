---
name: snap-spectacles-sync-connected-lens-onboarding
summary: Getting two users into the same session — the onboarding flow that decides whether your lens has any multiplayer users at all.
metadata:
  internal: true
---

# Connected Lens onboarding

## Concept

The technical multiplayer story (SyncEntities, latency, ownership) is irrelevant if two users can't find each other to start a session. Onboarding — the UX between "I have the lens installed" and "I'm in a session with my friend" — is where most multiplayer lenses lose their users. The frictions are non-obvious if you've only tested with teammates.

## How Snap provides it

Snap's session-discovery surfaces include:

- **Snapcode share** — the lens publisher generates a Snapcode; another user scans to add and (in some flows) join.
- **Auto-pair when colocated** — some lenses auto-pair when two peers with the lens installed are in the same place.
- **Friend list / Snap social** — leveraging the user's existing Snapchat social graph.
- **Explicit invite** — within-lens "invite a friend" flows that share session info.

### What the friction points are

1. **Both users have to have the lens.** If your lens is unlisted / experimental, distribution is the first blocker.
2. **Both have to launch it at roughly the same time.** Async play is hard on Connected Lenses.
3. **Both have to grant permissions** (microphone for voice, etc.) on first run.
4. **The session has to actually pair.** Network conditions can cause silent failures.

### Designing the flow

**For two friends:**

- Pre-installed lens + voice "let's launch X" works fine.
- Snapcode share is the modal pattern: "share this with your friend; both of you launch."

**For strangers (e.g., public meetup):**

- Geographic discovery (same location, same lens) — works on supported infrastructure.
- QR / Snapcode posters at events.
- A dedicated "browse open sessions" surface (your lens implements).

### UX for the awkward middle

When one user is in the session and the other hasn't joined yet:

- Show "waiting for [friend / others]" state.
- Don't drop the session if the second peer takes a while.
- Provide a "give up and use single-player" fallback.

### Reconnection

When a peer's network blips and they rejoin within seconds, the UX should feel like nothing happened. When the peer takes longer:

- Show "X disconnected, waiting…"
- After a timeout, treat as left.
- On rejoin, restore state via Storage Properties (the data is on the host or other peers).

### Privacy

Connected Lenses involve sharing presence and sometimes voice / video with other users. Make sure:

- The user knows when they're in a Connected session (audio cue, visible indicator).
- Permission to share is granted explicitly.
- There's an obvious "leave session" path.

## The transferable pattern

Connected experiences across smart-glasses share the same onboarding shape:

- "Have the app/lens installed" + "be at the same place / time" + "consent to share."

Three rules across vendors:

1. **Pre-installation is your biggest blocker.** Distribution before onboarding.
2. **Synchronous launch is hard.** Async / asymmetric multiplayer is much friendlier.
3. **Failure modes are silent if you don't design for them.** "Waiting for friend" is information.

## Apply to your app

- What's the canonical flow for two strangers to join a session? Have you walked through it?
- What does the first-peer-waiting state look like in your lens?
- Have you tested an onboarding flow with someone who doesn't know your lens already?

## See also

[[session-controller]] · [[session-lifecycle]] · [[../snap-spectacles-build/references/my-lenses-portal]]
