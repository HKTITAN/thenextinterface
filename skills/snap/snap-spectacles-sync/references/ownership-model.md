---
name: snap-spectacles-sync-ownership-model
summary: Ownership of SyncEntities — who can write, how transfer happens, the "two hands grabbing the same object" problem.
metadata:
  internal: true
---

# Ownership model

## Concept

Every SyncEntity has an owner — the peer authoritative for its state. The owner writes; others read. When two users want to "grab" the same object, ownership has to transfer first. Getting ownership wrong produces "my edits don't show up to other people" reports, which are usually about which peer owned the SyncEntity at the moment of edit.

## How Snap provides it

Sync Kit defines ownership at the SyncEntity level:

- Initial owner: typically the peer that instantiated the entity (via Instantiator) or the host.
- Owner writes Storage Properties; non-owners' writes may be rejected, dropped, or queued.
- Ownership can transfer at runtime via the SyncEntity's ownership-transfer API.

(Exact API surface varies by Sync Kit version; consult the reference.)

### Patterns

**Single-owner**

The object always has one owner — usually the user currently "holding" it. Manipulation tools (a tool, a brush, a draggable model) often follow this.

**Per-user ownership**

Each user has their own copy of the object; no sharing of ownership. Avatars, drawings, cursor positions usually work this way.

**Authoritative host**

The host owns world state; peers own only their per-user objects. Common in game-like lenses.

### Transfer

Typical transfer flow:

1. Peer B wants to "grab" an object currently owned by peer A.
2. B sends an ownership-request via a Networked Event.
3. A either approves (releases ownership) or denies.
4. On approval, ownership transfers; subsequent writes from B succeed.

In simpler implementations, ownership simply transfers on grab (no negotiation). Choose based on whether you tolerate brief conflict.

### "Two hands grabbing the same object"

The hardest case in shared AR. Two peers reach for the same object at the same time. Possible behaviours:

- **First grab wins** — one peer becomes owner; the other's grab is no-op.
- **Last grab wins** — second grab steals ownership.
- **Reject collision** — neither grab succeeds until conflict resolved.

For most lenses, "first grab wins" is the cleanest UX — the user whose grab was rejected gets a quick haptic / visual feedback ("you can't grab; X has it"), and the world state is consistent.

### Diagnostic when ownership is wrong

If a user reports "I'm editing and nobody sees it":

1. Are they the owner of the SyncEntity?
2. Did they take ownership before editing?
3. Is the Storage Property they're writing actually attached to that SyncEntity?

## The transferable pattern

Ownership in multiplayer middleware:

- Photon: `PhotonView.OwnerActorNr`, ownership-transfer events.
- Unity Netcode: NetworkObject ownership; ServerAuthoritative vs OwnerAuthoritative.
- Spectacles Sync Kit: per-SyncEntity owner.

The pattern transfers: ownership is a runtime property, transferable, with clear "who can write" semantics.

## Apply to your app

- For each shared object in your lens, who owns it initially? Who can take ownership?
- Is your "grab" flow first-grab-wins, last-grab-wins, or negotiated?
- When ownership transfer fails, what UX does the user see?

## See also

[[sync-entity]] · [[host-vs-peer]] · [[conflict-resolution]] · [[instantiator]]
