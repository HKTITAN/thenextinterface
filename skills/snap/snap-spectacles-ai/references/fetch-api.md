---
name: snap-spectacles-ai-fetch-api
summary: Fetch / Remote API — making HTTPS requests from a Spectacles lens, the basics and the gotchas.
metadata:
  internal: true
---

# Fetch API

## Concept

The Fetch API is how a lens reaches the internet — your own backend, third-party REST APIs, RSG endpoints. It's standard HTTPS request / response, scoped by the Internet / Fetch permission. The surface is simple; the gotchas are about latency, error handling, and the per-lens cost of every external call.

## How Snap provides it

The `Fetch` sample in <https://github.com/specs-devs/samples> is the reference.

### Basic shape

```typescript
async fetchData(): Promise<void> {
  try {
    const response = await global.fetch("https://api.example.com/data", {
      method: "GET",
      headers: { "Authorization": "Bearer " + this.token },
    });
    if (response.status === 200) {
      const data = await response.json();
      this.use(data);
    } else {
      this.handleError(response.status);
    }
  } catch (err) {
    this.handleNetworkError(err);
  }
}
```

(Exact API surface varies by Lens Studio version; verify with current docs.)

### HTTPS only

Fetch requires HTTPS. HTTP endpoints fail at the runtime layer. There are no exceptions.

### Permission

The lens must declare the Internet / Fetch permission (see [[../snap-spectacles-build/references/permissions-flow]]). The user grants on first run.

### What's allowed

- GET, POST, PUT, DELETE, etc.
- JSON request and response bodies.
- Headers (auth, content-type, etc.).
- Form-data uploads (with limitations on size).

### What's restricted

- Cross-origin rules apply (most don't bite for typical use cases, but be aware).
- Some response sizes may be capped — check current docs for limits.
- WebSocket support varies by Lens Studio version.

### Latency

Fetch over Spectacles' network is similar to mobile-network HTTPS:

- LAN / strong WiFi: 100-300 ms.
- Cellular tethered: 200-800 ms.
- Poor signal: > 1 s, often timeouts.

Design UX for all three.

### Error handling

Common error types:

- Network unreachable.
- Timeout.
- Non-2xx status.
- Body parse failure.

Each needs a distinct UX response — "no internet," "server error," "try again."

### Cost

Every fetch from every user is a request your backend handles. Pricing implications:

- Rate-limit per user.
- Cache where possible.
- Trigger on user action, not on continuous polls.

## The transferable pattern

HTTPS fetch from a lens is the same shape as fetch from any sandboxed runtime:

- Browser fetch.
- Mobile app HTTPS.
- Server-side fetch.

Three rules:

1. **HTTPS only.** No HTTP, no self-signed.
2. **Plan for slow.** Mobile-network latency.
3. **Handle errors at the right granularity.** Show what the user can act on.

## Apply to your app

- Are you using fetch where RSG or Snap Cloud would be more appropriate?
- Does your fetch flow handle the timeout case explicitly?
- What's your per-session fetch budget?

## See also

[[remote-service-gateway]] · [[snap-cloud]] · [[web-view]] · [[../snap-spectacles-build/references/permissions-flow]]
