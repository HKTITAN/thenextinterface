---
name: snap-spectacles-ai-web-view
summary: WebView component — embedded browser inside a lens; when it helps, when it's the wrong answer.
metadata:
  internal: true
---

# WebView

## Concept

WebView is a Lens Studio component that embeds a browser surface inside the lens. You point it at a URL, the browser renders, the lens shows the page on a textured plane. It sounds powerful but is rarely the right answer — the UX of "scroll a web page on Spectacles" is bad, and most "web view" use cases are better served by Fetch + custom UI.

## How Snap provides it

WebView appears in samples like Agentic Playground. The surface:

- A WebView component on a SceneObject.
- A URL to load.
- A texture / mesh to render the page onto.
- Limited interaction (no native scroll on Spectacles; navigation is custom).

### When WebView helps

- **Auth flows** that require a third-party OAuth UI. You can't replicate Google sign-in inside a lens; you can show the OAuth page in a WebView and capture the redirect.
- **Documentation / reference** content that already exists as a web page.
- **Embedded video** from a third-party provider where the lens's video component doesn't support the format.

### When WebView hurts

- Long-form content. Reading a blog post on a textured plane in additive AR is painful.
- Anything interactive that expects mouse / touch. Spectacles input doesn't map well to web pointer events.
- Performance-sensitive scenes. WebView adds rendering cost.

### Alternatives

For most "I want to show some external content" use cases:

- **Fetch the data, render with native lens UI.** Better UX, better perf.
- **Show a Snapcode-style link** that the user opens on their phone if it's long-form.
- **Companion phone app** for any real reading / configuration.

### Interaction

WebView interaction model (as of 2026-05; verify):

- No native pointer events from hand-tracking.
- Custom interaction has to be wired — usually a cursor + custom JS bridge.
- Form-filling is impractical (no on-glass keyboard).

### Performance

- Each WebView is a separate rendering target.
- HTML / CSS layout costs CPU.
- Multiple WebViews quickly tank perf.

For most production lenses, zero WebViews is the right answer.

## The transferable pattern

WebView on wearables is a recurring "shouldn't, but sometimes must":

- Apple Vision Pro's WKWebView in immersive spaces.
- Quest's browser overlay.
- Spectacles WebView.

Three rules:

1. **Default to native UI.** WebView is a fallback.
2. **OAuth is the canonical good use case.**
3. **Avoid for content the user will read more than briefly.**

## Apply to your app

- Do you have a WebView in your lens? Is it actually necessary, or could native UI do?
- If yes, is the WebView's content optimised for the additive display (dark backgrounds, big text)?
- Have you measured perf impact?

## See also

[[fetch-api]] · [[remote-service-gateway]] · [[../snap-spectacles-design/references/performance-budget]]
