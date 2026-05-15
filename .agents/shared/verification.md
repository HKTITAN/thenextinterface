# Verification

How to verify content before it lands.

## Two checks

1. **The validator passes** (`python scripts/validate.py`). Structural — frontmatter, sections, wikilinks, orphans.
2. **The claims are real**. Editorial — every cited URL resolves, every code snippet is the actual API.

CI runs the validator. The editorial check is on the contributor and reviewer.

## URL liveness

Every cited doc URL must return 200 at the time of authoring. If a vendor has restructured their docs (Snap and Meta both reorganise often), find the new path and update the citation. Do **not** leave a broken link "for now."

A quick check from a terminal:

```bash
curl -sIL https://wearables.developer.meta.com/docs/develop/webapps/build \
  | head -n 1
```

## Code-snippet reality

If you paste an API call, class name, prefab name, or component path, it must match the current vendor docs or sample repos. The two canonical sources for v1:

- Meta: `wearables.developer.meta.com/docs/...` and `github.com/facebookincubator/meta-wearables-webapp`.
- Snap: `developers.snap.com/spectacles/...` and `github.com/specs-devs/samples`.

If a sample repo has been deprecated (e.g., the older `github.com/Snapchat/Spectacles-Sample` was deprecated in favour of `specs-devs/samples`), cite the live one.

## "As of" stamps

When a vendor claim is likely to drift, stamp it. Examples:

- "Meta Ray-Ban Display only receives camera imagery via DAT, not display output (as of 2026-05)."
- "Spectacles release channels support up to 100 testers (as of 2026-05)."

The reader's agent can then decide whether the stamp is stale and verify before acting.

## Sample-output budget

If a node demonstrates an API by showing output, keep the sample under 20 lines. Reference nodes are short. If you need more, link to the vendor's full example.

## Reviewer checklist

When reviewing a PR:

- [ ] `python scripts/validate.py` passes.
- [ ] Every cited URL returns 200.
- [ ] Every code snippet compiles or matches the vendor's current API.
- [ ] No node exceeds 80 lines.
- [ ] No SKILL.md exceeds 200 lines.
- [ ] "Apply to your app" section asks specific questions about the reader's app, not generic prompts.
- [ ] If a vendor claim is time-sensitive, it has an `(as of …)` stamp.
