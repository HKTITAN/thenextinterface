---
name: meta-display-webapps-focusable-d-pad
summary: The `.focusable` class pattern and focus-management JS — how every interactive element gets reachable by arrow keys.
metadata:
  internal: true
---

# `.focusable` and the D-pad model

## Concept

Web Apps on MRBD are driven by a D-pad — arrow keys + Enter — emitted by the Neural Band or Cap Touch. The page is not driven by clicks. Every interactive element has to be reachable through focus traversal, every focus state has to be visible, and the focus order has to match the user's visual scan. The pattern Meta documents is a `.focusable` CSS class plus a small focus-management JS shim.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/webapps/build/>:

```css
.focusable {
  transition: all 150ms ease;
  border: 2px solid transparent;
  min-height: 88px; /* glasses minimum tap target */
}

.focusable:focus {
  outline: none;
  border-color: #00d4ff;
  box-shadow: 0 0 20px rgba(0, 212, 255, 0.4);
}
```

Three load-bearing rules from the docs:

- "Every interactive element of your Web App must be reached and activated by these gestures."
- The keys are exactly `ArrowUp`, `ArrowDown`, `ArrowLeft`, `ArrowRight`, `Enter`, and `Escape` (Escape = back).
- Continuous-cursor input is explicitly not supported.

The recommended JS pattern: query all `.focusable` elements, track the current focus index, and on each arrow key shift focus to the next visible element in the appropriate direction. Enter dispatches the element's action (click/Enter handler). Escape navigates back where back makes sense.

A few practical patterns that the docs imply:

- Use `tabindex="0"` on each `.focusable` element so the browser allows programmatic focus.
- Don't rely on the browser's default arrow-key focus behaviour — it doesn't traverse the way you want on a fixed-canvas layout. Write the traversal yourself.
- Provide a visible focus indicator stronger than the OS default. The 2 px border + glow above is the Meta-suggested floor.

## The transferable pattern

D-pad-driven interfaces appear across smart-glasses (Cap Touch / Neural Band on MRBD, button-driven minimal displays like AirGo Vision, hand-clicker remotes on Xreal) and television-like surfaces (Apple TV, smart TVs). The rules generalise:

1. **Every interactive element is a focus target.** Hover and click are absent.
2. **Focus order is content order, not source order.** Author the traversal explicitly.
3. **Focus must be visible without exception.** No "subtle" focus rings — your user can't follow them.
4. **Activation is one key.** Don't multiplex semantics onto Enter.

## Apply to your app

- Walk through your app screen-by-screen: is every interactive element `.focusable`, and is the focus traversal a sane order for a user reading the screen?
- Is your focus indicator visible against a bright sky? (Glasses ship outdoors.)
- Are you accidentally using hover styles that won't fire? Convert them to `:focus` styles.

## See also

[[neural-band-gesture-mapping]] · [[cap-touch-input]] · [[tap-targets]] · [[../meta-wearables/references/neural-band]]
