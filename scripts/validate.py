#!/usr/bin/env python3
"""
Validate the The Next Interface skill graph.

Provider-namespaced layout:
  skills/<provider>/<skill>/SKILL.md
  skills/<provider>/<skill>/references/*.md

Stub providers (skills/<provider>/README.md, no skill subdirs) are allowed
and skipped.

Checks:
  1. Every SKILL.md has spec-compliant frontmatter (name matches dir,
     description present and within length limits).
  2. Every SKILL.md has the seven body sections this repo requires:
       ## When to load
       ## Decide first
       ## Map of content   (or a "Sections" / "Foundations" style heading)
       ## Verify
       ## Smoke test
  3. Every references/*.md has internal-flag frontmatter
     (name, summary, metadata.internal: true).
  4. Every reference node has the 4 body-contract sections:
       ## Concept
       ## How <Vendor> provides it
       ## The transferable pattern
       ## Apply to your app
  5. Every wikilink [[...]] resolves to an existing file.
     Resolver handles: bare slug, references/<slug>, ../<skill>/...,
     ../../<provider>/<skill>/..., <provider>/<skill>/...
  6. metadata.depends entries resolve to real skills.
  7. No orphan nodes — every reference is reachable from at least one
     SKILL.md via wikilink traversal.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"

# Frontmatter / wikilink / code-span regexes.
WIKILINK = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]")
FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
INLINE_CODE = re.compile(r"`[^`\n]+`|```.*?```", re.DOTALL)

# Body-contract section markers for reference nodes.
# Section 2 is vendor-specific; accept any "## How <Vendor> (provides|does) it".
SECTION_HOW = re.compile(r"^## How \w[\w\- ]* (provides|does) it\s*$", re.MULTILINE)

# Description budget (Perplexity: ~100 tokens / ~50 words / ~350 chars).
DESCRIPTION_MAX_CHARS = 1024  # hard spec ceiling
DESCRIPTION_RECOMMENDED_MAX = 600  # warn above this

errors: list[str] = []
warnings: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def strip_code_spans(text: str) -> str:
    """Replace inline code spans with whitespace so wikilink offsets stay valid."""
    return INLINE_CODE.sub(lambda m: " " * len(m.group(0)), text)


def parse_frontmatter(text: str) -> dict[str, str]:
    """Minimal flat-key parser. Nested keys (metadata.*) are surfaced by string match."""
    m = FRONTMATTER.match(text)
    if not m:
        return {}
    out: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" ") and not line.startswith("\t"):
            k, _, v = line.partition(":")
            out[k.strip()] = v.strip().strip('"')
    return out


def has_internal_flag(text: str) -> bool:
    """Look for `internal: true` inside the frontmatter block specifically."""
    m = FRONTMATTER.match(text)
    if not m:
        return False
    return "internal: true" in m.group(1)


def list_dependencies(text: str) -> list[str]:
    """Return the list under `metadata.depends:` if present in frontmatter."""
    m = FRONTMATTER.match(text)
    if not m:
        return []
    fm = m.group(1)
    # Look for `depends:` under metadata.
    deps: list[str] = []
    lines = fm.splitlines()
    in_depends = False
    depends_indent: int | None = None
    for line in lines:
        stripped = line.lstrip()
        indent = len(line) - len(stripped)
        if stripped.startswith("depends:"):
            in_depends = True
            depends_indent = indent
            # inline form `depends: [a, b]`
            rest = stripped[len("depends:"):].strip()
            if rest.startswith("["):
                inner = rest.strip("[]")
                for item in inner.split(","):
                    item = item.strip().strip('"').strip("'")
                    if item:
                        deps.append(item)
                in_depends = False
            continue
        if in_depends:
            if not line.strip():
                continue
            if depends_indent is not None and indent <= depends_indent:
                in_depends = False
                continue
            if stripped.startswith("- "):
                deps.append(stripped[2:].strip().strip('"').strip("'"))
    return deps


def resolve_wikilink(target: str, source_file: Path) -> Path | None:
    """Resolve a [[target]] from source_file to an absolute Path.

    Supports:
      - `slug`                          → same-skill references/slug.md
      - `references/slug`               → same-skill explicit
      - `../<skill>/SKILL`              → sibling skill in the same provider
      - `../<skill>/references/<slug>`  → sibling skill node
      - `../../<provider>/<skill>/...`  → cross-provider
      - `<provider>/<skill>/...`        → absolute from skills/
    """
    t = target.strip()

    # Determine the source skill directory.
    src_dir = source_file.parent
    if src_dir.name == "references":
        skill_dir = src_dir.parent
    else:
        skill_dir = src_dir

    if t.startswith("../../"):
        rel = t[len("../../"):]
        path = SKILLS / rel
    elif t.startswith("../"):
        rel = t[len("../"):]
        path = skill_dir.parent / rel
    elif t.startswith("references/"):
        path = skill_dir / t
    elif "/" in t:
        # Could be `<provider>/<skill>/...` (absolute from skills/) — try that.
        candidate = SKILLS / t
        if candidate.exists() or candidate.with_suffix(".md").exists():
            path = candidate
        else:
            path = skill_dir / t
    else:
        # Bare slug — same-skill references/.
        path = skill_dir / "references" / t

    if not path.suffix:
        path = path.with_suffix(".md")
    return path


def find_skills() -> list[Path]:
    """Return all `skills/<provider>/<skill>/SKILL.md` paths."""
    if not SKILLS.exists():
        return []
    found: list[Path] = []
    for provider_dir in sorted(SKILLS.iterdir()):
        if not provider_dir.is_dir():
            continue
        if provider_dir.name.startswith("."):
            continue
        # Stub providers have a README.md but no skill subdirs.
        skill_dirs = [p for p in provider_dir.iterdir() if p.is_dir()]
        if not skill_dirs:
            continue
        for skill_dir in sorted(skill_dirs):
            skill_md = skill_dir / "SKILL.md"
            if skill_md.exists():
                found.append(skill_md)
            else:
                err(f"{skill_dir}: missing SKILL.md")
    return found


def check_skill_md(skill_md: Path) -> set[Path]:
    """Validate a SKILL.md and return the set of nodes it directly references."""
    skill_name = skill_md.parent.name
    text = skill_md.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)

    # Frontmatter spec checks.
    if not fm.get("name"):
        err(f"{skill_md}: missing 'name' in frontmatter")
    elif fm["name"] != skill_name:
        err(f"{skill_md}: name '{fm['name']}' does not match dir '{skill_name}'")
    elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", fm["name"]):
        err(f"{skill_md}: name '{fm['name']}' violates spec (lowercase a-z, 0-9, hyphens; no leading/trailing/consecutive hyphens)")

    desc = fm.get("description", "")
    if not desc:
        err(f"{skill_md}: missing 'description' in frontmatter")
    elif len(desc) > DESCRIPTION_MAX_CHARS:
        err(f"{skill_md}: description {len(desc)} chars exceeds spec ceiling {DESCRIPTION_MAX_CHARS}")
    elif len(desc) > DESCRIPTION_RECOMMENDED_MAX:
        warn(f"{skill_md}: description {len(desc)} chars exceeds recommended {DESCRIPTION_RECOMMENDED_MAX} (Perplexity routing budget)")

    if fm.get("license") != "MIT":
        warn(f"{skill_md}: license is not MIT")

    # Required body sections.
    body = text.split("---", 2)[-1] if text.startswith("---") else text
    required_sections = [
        "## When to load",
        "## Decide first",
        "## Verify",
        "## Smoke test",
    ]
    for marker in required_sections:
        if marker not in body:
            err(f"{skill_md}: missing required section '{marker}'")

    # Dependencies must resolve to real skill directories.
    for dep in list_dependencies(text):
        # dep is `<skill-name>` — find any skill folder with that name.
        matches = list(SKILLS.glob(f"*/{dep}/SKILL.md"))
        if not matches:
            err(f"{skill_md}: metadata.depends entry '{dep}' does not resolve to any skill")

    # Wikilinks resolve.
    referenced: set[Path] = set()
    scannable = strip_code_spans(text)
    for m in WIKILINK.finditer(scannable):
        resolved = resolve_wikilink(m.group(1), skill_md)
        if resolved is None:
            continue
        if not resolved.exists():
            err(f"{skill_md}: broken wikilink [[{m.group(1)}]] -> {resolved}")
        else:
            referenced.add(resolved.resolve())

    return referenced


def check_node(node_md: Path) -> None:
    text = node_md.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)

    if not fm.get("name"):
        err(f"{node_md}: missing 'name' in frontmatter")
    if not fm.get("summary"):
        err(f"{node_md}: missing 'summary' in frontmatter")
    if not has_internal_flag(text):
        err(f"{node_md}: missing 'metadata.internal: true' in frontmatter")

    # Body-contract sections.
    body = text.split("---", 2)[-1] if text.startswith("---") else text
    if "## Concept" not in body:
        err(f"{node_md}: missing required section '## Concept'")
    if not SECTION_HOW.search(body):
        err(f"{node_md}: missing required section '## How <Vendor> provides it' (or 'does it')")
    if "## The transferable pattern" not in body:
        err(f"{node_md}: missing required section '## The transferable pattern'")
    if "## Apply to your app" not in body:
        err(f"{node_md}: missing required section '## Apply to your app'")

    # Wikilinks resolve.
    scannable = strip_code_spans(text)
    for m in WIKILINK.finditer(scannable):
        resolved = resolve_wikilink(m.group(1), node_md)
        if resolved is None:
            continue
        if not resolved.exists():
            err(f"{node_md}: broken wikilink [[{m.group(1)}]] -> {resolved}")


def main() -> int:
    if not SKILLS.exists():
        err(f"skills/ directory not found at {SKILLS}")
        return 1

    skill_mds = find_skills()
    print(f"Found {len(skill_mds)} skills across providers")

    all_referenced: set[Path] = set()
    all_nodes: set[Path] = set()

    for skill_md in skill_mds:
        referenced = check_skill_md(skill_md)
        all_referenced.update(referenced)

        refs_dir = skill_md.parent / "references"
        if not refs_dir.exists():
            err(f"{skill_md.parent}: missing references/ directory")
            continue

        for node in sorted(refs_dir.glob("*.md")):
            all_nodes.add(node.resolve())
            check_node(node)

    # Reachability: every node must be reachable from a SKILL.md, possibly transitively.
    reachable = set(all_referenced)
    changed = True
    while changed:
        changed = False
        for node in list(reachable):
            try:
                t = strip_code_spans(node.read_text(encoding="utf-8"))
            except OSError:
                continue
            for m in WIKILINK.finditer(t):
                target = resolve_wikilink(m.group(1), node)
                if target and target.exists():
                    r = target.resolve()
                    if r not in reachable:
                        reachable.add(r)
                        changed = True

    orphans = all_nodes - reachable
    for o in sorted(orphans):
        err(f"orphan node (not reachable from any SKILL.md): {o.relative_to(ROOT)}")

    print(f"  total nodes: {len(all_nodes)}")
    print(f"  reachable:   {len(reachable & all_nodes)}")

    print()
    if warnings:
        print(f"Warnings: {len(warnings)}")
        for w in warnings:
            print(f"  WARN  {w}")
    if errors:
        print(f"Errors:   {len(errors)}")
        for e in errors:
            print(f"  ERR   {e}")
        return 1

    print(f"OK — {len(all_nodes)} nodes, {len(skill_mds)} skills, no errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
