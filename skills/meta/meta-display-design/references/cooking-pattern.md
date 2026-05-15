---
name: meta-display-design-cooking-pattern
summary: Hands-busy step-by-step — recipe, instrument practice, repair guide. Audio cues drive progression.
metadata:
  internal: true
---

# Cooking pattern

## Concept

Cooking, instrument practice, and repair guides share a shape: the user's hands are occupied, the next step is the only thing that matters, audio is the load-bearing channel. The display is glanced for visual reference; audio prompts when to advance; gesture only when audio isn't enough. Meta names cooking and instrument practice as top-named use cases in the <https://developers.meta.com/blog/build-for-display-glasses/> announcement.

## How Meta provides it

Meta has not shipped a first-party cooking app, but the pattern is implied by the use-case list and shaped by the technical constraints of Web Apps:

- Single-step display: current step number + brief instruction.
- Optional visual reference: ingredient amounts, step image (small, recognisable).
- Audio prompt at step transitions.
- D-pad / Cap Touch advance (Down or Right = next step; Up or Left = previous).
- Voice "next" would be ideal but is unavailable on Web Apps today — see [[voice-vs-gesture]].

### Pattern shape

- **Current step at a glance.** "Step 4 of 12: Sauté onions for 3 minutes."
- **Timer if relevant.** Auto-advance when the user requests *or* when the timer expires + audio prompt.
- **Trivial navigation.** Down arrow = next, up = previous, Escape = exit.
- **No multitasking.** One recipe at a time; one step at a time.

### State to keep on-glasses

- Step number / total.
- Current instruction.
- Active timer (if any).
- Affordance for "next" (subtle — the user already knows the gesture).

### State to keep off-glasses

- Full recipe overview (phone).
- Ingredient sourcing, photos, notes (phone).
- Variant selection (phone, before starting).

### Audio cues map

- Step transition: soft chord.
- Timer halfway: subtle tick.
- Timer complete: rising chord + voice (if supported) "time".
- Recipe complete: melodic completion.

## The transferable pattern

Hands-busy step-by-step is one of the most generalisable shapes on display glasses. It works for:

- Cooking, baking, prep work.
- Instrument practice (next phrase, tempo cue).
- Repair guides (next bolt, torque value).
- Workouts (next exercise, rep target).
- Lab procedures.

The shape generalises to **"the user is doing something with their hands; the glasses are a personal teleprompter."** Three rules:

1. **One step visible.** No more.
2. **Auto-advance where possible.** Timer, sensor, or voice when available.
3. **Audio first, visual second.** The user looks down at the work, not up at the display, most of the time.

## Apply to your app

- If you're building step-by-step content, is the user able to advance without taking their hands off the work? (Timer-based or sensor-based advance is ideal; D-pad is a fallback.)
- Are your audio cues distinct enough that the user knows what just happened without looking?
- Have you tested in a real hands-busy context — actually cook a recipe, actually practice an instrument, actually fix a thing?

## See also

[[transit-pattern]] · [[audio-cues]] · [[voice-vs-gesture]] · [[micro-app-archetypes]]
