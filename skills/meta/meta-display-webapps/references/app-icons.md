---
name: meta-display-webapps-app-icons
summary: App icons on MRBD — Unicode symbols or PNGs ≥ 52×52 px, no SVGs.
metadata:
  internal: true
---

# App icons

## Concept

Meta surfaces an icon for your Web App in the glasses' app picker. Two unusual constraints: SVGs are not supported, and Unicode glyphs are a first-class alternative to bitmap icons. Both surprises bite developers who paste a phone-app-icon pipeline onto MRBD.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/webapps/build/>:

> "Use Unicode symbols or high-resolution PNG favicons (≥ 52×52 px) via `<link>` tags or Web App Manifest. SVGs are not supported."

Two implementation options:

### Unicode symbol

```html
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>✦</text></svg>">
```

Note that despite "SVGs are not supported" for icon files, Unicode glyphs *embedded* in an SVG data URI work because the glasses runtime can read them as a placeholder. The more robust path is a PNG.

### PNG favicon

```html
<link rel="icon" type="image/png" sizes="52x52" href="/icon-52.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
```

### Web App Manifest

```json
{
  "name": "Your App",
  "icons": [
    { "src": "/icon-52.png", "sizes": "52x52", "type": "image/png" },
    { "src": "/icon-192.png", "sizes": "192x192", "type": "image/png" }
  ]
}
```

### Sizing

- **Minimum:** 52×52 px.
- **Recommended:** provide 192×192 or larger for crisp display.
- **Format:** PNG with alpha. JPEG works but lacks transparency.

### What doesn't work

- SVG as a separate icon file — not supported.
- ICO — possibly supported (`.ico` is multi-resolution PNG) but not the documented path.
- Dynamic icon changes via JavaScript — not currently exposed.

## The transferable pattern

Wearables app pickers tend to render icons in three or four small surfaces — a tile, a notification badge, a list item, a launcher. The icon must:

1. Read at 24-32 px (the smallest surface).
2. Survive on a dark / additive background.
3. Avoid fine detail that disappears at low PPI.

Designers who ship phone icons to glasses without re-mastering them usually find the icon unreadable at small sizes. Build a glasses-specific icon, even if it's a simpler shape from your existing brand.

## Apply to your app

- Have you tested your icon at 32×32 px? At 52×52? On a dark background?
- Are you assuming SVG works? Switch to PNG before you ship.
- Does your icon have a single recognisable silhouette, or is it detail-heavy? Simplify until the silhouette reads alone.

## See also

[[viewport-600]] · [[additive-display-contrast]] · [[../meta-display-design/SKILL]]
