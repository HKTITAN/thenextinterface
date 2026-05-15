---
name: meta-display-webapps-https-deployment
summary: HTTPS-only hosting for Web Apps on MRBD — what works, what doesn't, and where the certificate pitfalls are.
metadata:
  internal: true
---

# HTTPS deployment

## Concept

MRBD loads Web Apps from a "publicly accessible HTTPS URL." HTTP is not supported — not as a fallback, not for localhost during testing. There is no IP-based exception, no `localhost`, and no self-signed certificate workaround on the glasses runtime. Plan your hosting before you write your first line of HTML.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/webapps/setup/>:

> "HTTP-only URLs are not supported. The glasses runtime requires HTTPS for every Web App URL it loads."

Hosting platforms named in Meta's docs (all support HTTPS automatically):

- Replit
- Lovable
- Vercel
- GitHub Pages
- Netlify
- Cloudflare Pages
- Any HTTPS-enabled server with a valid TLS certificate

### Certificate requirements

- Valid TLS certificate from a public CA (Let's Encrypt is fine).
- Not expired.
- Domain in the SAN — the URL the glasses load must be covered.
- Self-signed certificates **do not work** on the glasses runtime.

### Dev-loop hosting

For active development:

- Vercel / Netlify / Cloudflare Pages give you a free HTTPS URL on every push.
- Replit and Lovable give you an HTTPS preview while you edit.
- For a local server (e.g., Vite dev), use `ngrok http 5173` or Cloudflare Tunnel to get an HTTPS public URL.

### Password-protecting URLs

To restrict who can load your dev URL:

- Host-level HTTP basic auth or query-param secrets.
- Cloudflare Access for OAuth-gated dev URLs.
- The glasses runtime loads any URL the user enters in Developer Mode — protection is at your hosting layer, not Meta's.

## The transferable pattern

For browser-backed wearables, **HTTPS is the floor, not the ceiling**:

1. No HTTP. Period.
2. No self-signed certs.
3. Plan for cold-start latency — first load of an HTTPS URL on glasses can be slow.
4. Treat your URL as the artefact you ship. Versioning happens at your host (Vercel preview URLs, branch deploys), not inside the glasses.

The same applies on Beam Pro (WebXR via Chromium), Brilliant Frame's web debugger, and any Chromium-backed wearable. WebXR has additional requirements (secure context), but HTTPS is the baseline.

## Apply to your app

- What's your hosting platform today? Is it free for hobby use, or do you need to budget?
- Do you have a dev URL distinct from a production URL?
- Is your URL guessable, and do you care? If yes, gate it with basic auth or Cloudflare Access during dev.

## See also

[[developer-mode-test]] · [[unsupported-apis]] · [[../meta-wearables/references/distribution-2026]]
