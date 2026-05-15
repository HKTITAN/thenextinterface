---
name: meta-wearables-dat-session-lifecycle
summary: Session states — RUNNING, PAUSED, STOPPED — and the events that cause transitions you didn't trigger yourself.
metadata:
  internal: true
---

# Session lifecycle

## Concept

A DAT session has three states: `RUNNING`, `PAUSED`, `STOPPED`. Two of those transitions happen *because of the user or the environment* — closing the glasses hinges, another app stealing the session, the user removing the glasses. If your code assumes a session you started is still running, it'll deliver stale state to your UI when the user takes them off.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/dat/lifecycle-events/>:

### States

| State | Meaning |
|---|---|
| `RUNNING` | Session is active and streaming data. |
| `PAUSED` | Session is temporarily suspended. Connection alive, streams not delivering. |
| `STOPPED` | Session is inactive and not reconnecting. |

### What causes transitions

The session can move to `PAUSED` or `STOPPED` without your code asking. Documented triggers:

- The user performs a system gesture that opens another experience.
- Another app initiates a device session (only one app uses the glasses at a time).
- Glasses are removed from the user's face.
- Glasses hinges are closed (Bluetooth disconnects).
- Your app is removed from the Meta AI app.
- Connectivity drops between your app and the glasses.

### Observation

**iOS:** `addDeviceSessionStateListener` with a callback.

**Android:** `getDeviceSessionState()` as a `Flow` and `.collect { }`.

### Auto-resume rules

When the session goes `PAUSED`, the connection is alive — the system may automatically resume it when the trigger condition reverses. Your code should not "manually restart" a paused session; let the system bring it back.

When the session goes `STOPPED`, opening the hinges does *not* automatically restart. Your code (or user action) has to create a new session.

### Common failure modes

- Showing live video in your UI while the session is paused — the last frame freezes and the user thinks the app is broken.
- Holding heavy resources during `PAUSED` — defensible only if you're sure the resume is imminent.
- Forgetting that `STOPPED` is a terminal state for that session object — your code needs to create a new session, not re-call `start`.

## The transferable pattern

For wearables that share Bluetooth with the system and other apps, sessions are **involuntary lifecycles**. Three rules:

1. **Treat session state as ambient, not under your control.** Subscribe; don't assume.
2. **Distinguish between "paused — connection alive" and "stopped — recreate."** They map to different recovery flows.
3. **Render the session state in UI.** "Glasses paused" is information the user wants.

The same model applies on Snap Spectacles (the lens session ends if the user takes the glasses off), Brilliant Frame (BLE drops are common), and any Bluetooth-driven wearable.

## Apply to your app

- Do you have a UI state for "glasses paused"? Or do you just show a frozen last frame?
- What does your app do when the user takes the glasses off mid-recording? Save? Discard? Wait?
- Are you logging session-state transitions in production? You'll need them when users report "the app froze."

## See also

[[camera-streaming]] · [[bandwidth-ladder]] · [[error-handling]]
