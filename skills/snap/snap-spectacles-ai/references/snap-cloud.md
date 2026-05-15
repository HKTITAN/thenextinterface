---
name: snap-spectacles-ai-snap-cloud
summary: Snap Cloud — Supabase-backed database, realtime, and storage for lenses, with the integration patterns.
metadata:
  internal: true
---

# Snap Cloud

## Concept

Snap Cloud is a Supabase-flavoured backend service for lenses. Database (Postgres), realtime subscriptions, file storage, row-level security — the standard Supabase feature set, exposed to your lens through Snap's auth layer. It's the path for "I need a database for my lens but don't want to run my own infrastructure."

## How Snap provides it

The `Snap Cloud World Kindness Day` sample in <https://github.com/specs-devs/samples> is the canonical reference.

### What it offers

- **Postgres database** — tables, queries, joins. Standard SQL.
- **Realtime subscriptions** — websocket-pushed table changes to subscribed clients.
- **File storage** — upload / download blob assets.
- **Auth** — integrated with Snap user identity (the user signs in with Snap; your lens gets a user ID).
- **Row-level security** — Postgres RLS policies for per-user data isolation.

### Companion-web pattern

The World Kindness Day sample includes a companion web app — the same Snap Cloud backend serves the lens and a browser-side dashboard. This is a strong pattern:

- Lens reads / writes its own state.
- Companion web shows the user's history, leaderboard, social.

### Auth flow

- User opens lens.
- Lens prompts for Snap Cloud auth (typically via Snap Kit OAuth).
- User approves; lens gets a session token.
- Subsequent reads / writes use the token.

### Pricing / quotas

Snap Cloud is a hosted service with limits and pricing. Verify current pricing before launching anything that scales.

### When to use Snap Cloud vs your own backend

| Use Snap Cloud | Use your own backend |
|---|---|
| Lens-only state, no other clients | Existing web/mobile product with backend |
| You don't want to run servers | You need bespoke logic Snap Cloud can't host |
| Snap-account integration is natural | You have your own auth system |
| Standard Supabase features sufficient | You need specific extensions |

### Realtime subscriptions

Standard Supabase pattern — subscribe to a table, get pushed updates. Useful for:

- Leaderboards updating live.
- Multiplayer-adjacent features that aren't Connected Lenses.
- Cross-session presence.

### File uploads from a lens

The camera frame → photo capture → upload pattern works through Snap Cloud storage. Useful for "save my AR experience as a photo" lenses.

## The transferable pattern

Vendor-hosted BaaS for wearable apps:

- Snap Cloud (Supabase under the hood).
- Apple's CloudKit for visionOS.
- Quest's data services.

Three rules:

1. **Lens-only state? Vendor BaaS is fine.**
2. **Cross-platform product? Your own backend.**
3. **Auth integrates with vendor identity** — convenient until you outgrow it.

## Apply to your app

- Does your lens need a backend? Have you decided Snap Cloud vs your own?
- What's the data model? Tables, relations, RLS policies?
- Do you have a companion-web pattern, or is the lens self-contained?

## See also

[[fetch-api]] · [[remote-service-gateway]] · [[../snap-spectacles-sync/SKILL]]
