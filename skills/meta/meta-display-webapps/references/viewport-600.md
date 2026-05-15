---
name: meta-display-webapps-viewport-600
summary: The exact 600×600 viewport spec for Meta Ray-Ban Display Web Apps — meta tag, body CSS, and why scrolling is off the table.
metadata:
  internal: true
---

# 600×600 viewport

## Concept

A Web App on Meta Ray-Ban Display renders inside a fixed 600×600 pixel canvas — not a responsive surface. The glasses do not scroll, do not zoom, and do not wrap. If your content overflows, it's hidden. This is not a recommendation; the viewport is a hard contract with the runtime.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/webapps/build/>:

The viewport meta tag pins the page to 600×600 and disables user scaling:

```html
<meta name="viewport" content="width=600, height=600, initial-scale=1.0, user-scalable=no">
```

The body element matches and clips overflow:

```css
body {
  width: 600px;
  height: 600px;
  overflow: hidden;
  margin: 0;
  padding: 0;
}
```

Three implications:

- **No scrolling.** If your content is taller than 600 px, the rest is invisible. Design for the visible region or paginate with focus-driven navigation.
- **No responsive media queries** in any meaningful sense — there is one viewport size.
- **Chrome DevTools** is the cheap dev loop: set the device viewport to 600×600 to preview the page as the glasses will see it. Per <https://wearables.developer.meta.com/docs/develop/webapps/test/>: "If you use Chrome debugging tools, set the viewport to 600x600 px."

## The transferable pattern

Smart-glasses display surfaces are **fixed canvases**, not responsive viewports. The phone-web mental model — "design for any size, the browser will adapt" — does not transfer. Treat the surface like a print page: known size, known dpi, no reflow.

Two corollaries:

1. **Layout is composition, not flow.** Place elements at known coordinates. Don't rely on browser-level layout engines to figure it out.
2. **Pagination > scrolling.** If you have more content than fits, break it across focused screens and let the user navigate with arrow keys.

## Apply to your app

- Does every screen of your app fit inside 600×600 without scrolling? Audit each one.
- Are you accidentally relying on a CSS media query that won't fire?
- Is your dev-loop chrome window stuck at desktop resolution? Switch it to 600×600 today.

## See also

[[additive-display-contrast]] · [[typography]] · [[tap-targets]] · [[focusable-d-pad]]
