---
name: meta-wearables-dat-mic-and-speakers
summary: A2DP for high-quality output, HFP for two-way voice at 8 kHz mono — and the system audio session you share with everything else.
metadata:
  internal: true
---

# Microphone and speakers

## Concept

Audio over DAT is two Bluetooth profiles: A2DP for output (high quality, one-way) and HFP for bidirectional voice (8 kHz mono, beamformed). HFP is what you have for microphone, and 8 kHz mono is more constrained than developers expect. ASR pipelines designed for 16/44.1 kHz will need re-tuning.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/dat/microphones-and-speakers/>:

### Profiles

- **A2DP** — high-quality media output. One-way (phone → glasses). The standard "play music to your earbuds" profile.
- **HFP** — bidirectional voice. The "phone call" profile. Active during DAT mic capture.

### HFP audio format

> "HFP streams audio at 8 kHz in mono."

8 kHz mono with beamforming for ambient-noise reduction. The same constraint Bluetooth headsets have had for years — narrowband voice.

### Implications for ASR / voice

- Models trained on 16 kHz audio degrade noticeably on 8 kHz. Re-train on 8 kHz or use vendor models that accept narrowband input.
- High-frequency content (sibilants, music) is lost.
- Beamforming helps speech but can suppress non-speech sounds you might want (laughter, environmental cues).

### Shared system audio

> "Wearables Device Access Toolkit sessions share microphone and speaker access with the system Bluetooth stack on the glasses."

So:

- If the user is on a call, your DAT mic capture may not get audio (the call owns it).
- If you play audio, you compete with system audio (Meta AI, system notifications).
- Plan for "user is on a call" as a state your app handles gracefully.

### Platform audio session

- **iOS:** configure `AVAudioSession` with appropriate category (`.playAndRecord` for two-way, `.playback` for output-only) and options *before* starting DAT streams. Activate the session.
- **Android:** route audio through `AudioManager` by selecting the Bluetooth communication device from the available device list.

The DAT docs intentionally defer to Apple's `AVAudioSession` and Android's `AudioManager` documentation for the details.

## The transferable pattern

Bluetooth-audio wearables uniformly split into A2DP (output-only, high quality) and HFP (bidirectional, narrowband). The same pattern shows up in:

- Brilliant Frame's audio over BLE — even more constrained than HFP.
- AirGo Vision and similar audio-first glasses.
- Any Bluetooth earbud SDK.

When a platform offers "voice features," interrogate the bandwidth — most are HFP-class.

## Apply to your app

- If your app does ASR, is your model trained on 8 kHz input? If not, downsample your training data or use a vendor model that does.
- What does your app do when the user starts a phone call? Pause? Hide the mic UI? Error?
- Are you configuring `AVAudioSession` / `AudioManager` *before* starting the DAT stream, not after?

## See also

[[camera-streaming]] · [[session-lifecycle]] · [[bandwidth-ladder]]
