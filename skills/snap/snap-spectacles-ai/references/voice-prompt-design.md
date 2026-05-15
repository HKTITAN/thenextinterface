---
name: snap-spectacles-ai-voice-prompt-design
summary: Designing voice commands that don't fail — grammar, feedback, fallback, social context.
metadata:
  internal: true
---

# Voice prompt design

## Concept

Voice input on glasses works when the user has clear mental model of what they can say and the system responds reliably. It fails when the grammar is open-ended, feedback is silent, or the user is in a context where speaking aloud is awkward. The technical ASR layer (see [[asr-module]]) is solved; the design is harder.

## How Snap provides it

Snap's first-party voice surfaces (Meta AI on Meta side; Snap's voice on Spectacles) provide one model. For your lens's voice input, the patterns that work:

### Constrained grammars

- **Closed set**: "yes / no / next / back / cancel."
- **Open phrase with context**: "set timer for 5 minutes" (the user knows the slot to fill).
- **Open free-form**: "what should I order for dinner?" (most flexible, hardest to make reliable).

Closed sets are reliable; open free-form requires LLM-level understanding to handle gracefully.

### Feedback loops

The user has to know:

1. **The lens is listening.** Visible mic icon, audio cue at listen start.
2. **The lens heard them.** Transcript displayed if applicable, OR an action that confirms (the timer started, the next step appeared).
3. **The lens didn't understand.** Don't fail silently — show "didn't catch that, try again" or similar.

### Social context

Spectacles users are often in public. Speaking aloud may be awkward. Plan for:

- Gesture fallback for everything voice can do. Don't require voice.
- Whisper-friendly listening (close-talk mic helps).
- Cancel-ability — user can dismiss the listening mode without speaking.

### Push-to-talk default

For new voice features, default to push-to-talk:

- Pinch (or button-press) to start listening.
- Release (or end-pinch) to stop and process.
- Reduces false triggers, reduces battery, gives the user clear "I am now speaking" mental model.

Always-listening (wake-word) is a step-up in friction; reserve for features that need it.

### Designing commands

For a closed grammar:

- 5-10 commands at most, distinguishable in one syllable difference where possible.
- Avoid homophones ("two" vs "to").
- Use clearly different first sounds — "back" vs "play" rather than "play" vs "stay."

For an LLM-mediated open grammar:

- The LLM handles paraphrase; you don't need to enumerate.
- But: the lens response should be deterministic for the same user goal. Use the LLM to *parse* intent; use deterministic code to *act* on it.

### Onboarding voice

Tell the user what they can say. First-run hint or persistent affordance ("Pinch and say 'next'").

## The transferable pattern

Voice UX on wearables shares the same rules across vendors:

1. **Constrained > open** unless you have an LLM.
2. **Feedback is mandatory** — silent listening is broken.
3. **Gesture fallback** — voice is one input, not the only one.
4. **Social context matters** — design for users in public.

## Apply to your app

- For each voice command, is the grammar closed, slotted, or open?
- What does the user see when the lens is listening, and when it heard them?
- Is there a gesture path for every voice path?

## See also

[[asr-module]] · [[remote-service-gateway]] · [[llm-integration]] · [[../snap-spectacles-design/SKILL]]
