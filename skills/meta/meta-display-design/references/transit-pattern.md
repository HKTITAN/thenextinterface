---
name: meta-display-design-transit-pattern
summary: Transit and navigation apps — next step, time-to-arrival, low-state, audio-cued, motion-safe.
metadata:
  internal: true
---

# Transit pattern

## Concept

"What's my next step, and when do I act?" is the canonical glasses-app shape. Transit (walking, transit, biking, driving in a passenger role) is the highest-value early use case because the user's eyes are on the world and their hands are busy. The design pattern is mature in heads-up displays and translates well.

## How Meta provides it

Meta has shipped pedestrian navigation on MRBD (per the launch blog) and uses transit tools as a top-named use case in <https://developers.meta.com/blog/build-for-display-glasses/>. The first-party flow is the reference shape.

### Pattern shape

- **One step at a time.** "Turn left in 200 m." Not the whole route.
- **Time and distance prominent.** "200 m" or "3 min" reads in a glance.
- **Visual + audio.** Audio cue when the user should act ("turn now"); visual already shows the next step.
- **No interaction required.** The user doesn't D-pad; the app advances when the user moves.
- **Escape only.** Cap Touch / Neural Band Escape ends navigation. No other interaction.

### State to display

Minimal:

- Next instruction.
- Distance or time to next instruction.
- Overall remaining (optional, low priority).
- Compass / direction arrow (often the most useful glance).

### State to *not* display

- Map overview. The user's phone has this.
- Alternate routes. Decision-making belongs on the phone, before navigation starts.
- Detailed POI info. Glance-incompatible.

### Update cadence

- Refresh next-instruction state every ~5 s or on event (turn taken).
- Don't animate continuously — battery and attention cost.

### Safety

The user is moving. Treat the design as life-safety-grade — see [[motion-safety]] for the rules. Crucially:

- Don't display content the user has to read while crossing a street.
- Provide audio fallback for every visual cue.
- Allow easy abort.

## The transferable pattern

Transit / next-step patterns appear across HUDs:

- Aviation: "next waypoint, time, course."
- Car HUDs: "next turn, distance."
- Bike computers: same.
- Apple Watch turn-by-turn: ditto.

The pattern across all of them:

1. **One action ahead** is shown; everything beyond is hidden.
2. **Visual + audio** because the user can't always look.
3. **Auto-advance.** The app reads the world and progresses; the user doesn't.

## Apply to your app

- If you're building transit or navigation, are you showing more than one step at a time? Trim.
- Is every visual instruction also an audio cue? Should be.
- Have you tested while actually walking outside? Lab-bench-only design misses the failure modes.

## See also

[[micro-app-archetypes]] · [[motion-safety]] · [[audio-cues]] · [[cooking-pattern]]
