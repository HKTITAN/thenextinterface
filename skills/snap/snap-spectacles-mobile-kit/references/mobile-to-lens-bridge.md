---
name: snap-spectacles-mobile-kit-mobile-to-lens-bridge
summary: Patterns for phone ↔ lens data flow — what to send each way, how to encode, how to handle drops.
metadata:
  internal: true
---

# Phone ↔ lens bridge

## Concept

A working phone-lens bridge is more than transport — it's a contract about what data flows which direction, when, and how the receiver handles missing or stale messages. The transport is easy (BLE works); the contract is where most integrations fall over.

## How Snap provides it

The bridge pattern using Spectacles Mobile Kit:

### Direction-of-flow

**Phone → Lens (common):**

- GPS / location updates.
- ASR transcripts (the phone runs Whisper, sends text).
- Map tile data.
- User input from a phone UI.
- Authentication tokens.

**Lens → Phone (less common):**

- Camera frame snapshots for phone-side processing.
- Lens state for display on the phone (e.g., "what's the user seeing").
- Logs / telemetry.

**Bidirectional:**

- Heartbeat / connection state.
- Configuration sync.

### Message shape

Two main approaches:

**Typed characteristics:**

- One BLE characteristic per data type (`gps`, `asr_transcript`, etc.).
- Each is read / write / notify with a fixed schema.
- Strict but verbose.

**Generic message bus:**

- One BLE characteristic carrying tagged messages: `{type: "gps", payload: {...}}`.
- Flexible; needs your own dispatch.
- Easier to evolve.

The Mobile Kit may favour one approach; verify with current docs.

### Encoding

- JSON over BLE: easy, debuggable, ~3-5× the size of a typed binary.
- Protobuf or MessagePack: smaller, harder to debug.
- Custom binary: smallest, hardest.

For most lenses, JSON is fine until bandwidth bites.

### Update rates

- GPS: every 1-5 seconds is plenty.
- ASR transcripts: per-utterance, not continuous.
- Sensor passthrough (IMU): up to 50 Hz if low-latency needed; throttle if not.

Don't push BLE at maximum rate unless you need to — battery + lag costs accumulate.

### Handling drops

When the connection drops mid-conversation:

- Lens-side: show "phone disconnected" status. Don't crash.
- Buffer outgoing messages if reconnect is expected soon.
- On reconnect, resync state — what's stale? what's still valid?

### Authentication

If the lens sends user-identifying data through the phone (or vice versa), authenticate the channel:

- Pair using a shared secret / token.
- Don't accept connections from unknown peripherals.
- Use TLS-equivalent for sensitive data (the phone, not BLE, does the encryption).

## The transferable pattern

Phone-companion bridges on wearables share these design questions:

1. **Direction of flow.** What goes which way.
2. **Encoding.** Schema-on-read vs schema-on-write.
3. **Update rate.** Rate-limit unless you need real-time.
4. **Drop handling.** Always, not "eventually."

Same on Apple Watch ↔ iPhone, Brilliant Frame ↔ host phone, Spectacles ↔ phone.

## Apply to your app

- What's the data flow direction for each message type?
- What's the encoding — JSON, protobuf, custom?
- What's the rate for each — event-driven or polled?
- What does your UX show during a drop?

## See also

[[mobile-kit-setup]] · [[companion-app-pattern]] · [[sensor-passthrough]] · [[ble-latency]]
