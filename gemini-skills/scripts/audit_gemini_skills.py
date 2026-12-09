#!/usr/bin/env python3
"""Deterministic audit for gemini-skills/ frontmatter, portability, links, and 20-style sync."""

from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
GEMINI_SKILLS_DIR = ROOT / "gemini-skills"
CATALOG_MJS = ROOT / "storyworlds" / "top20_visual_suite" / "catalog.mjs"
TAXONOMY_MD = GEMINI_SKILLS_DIR / "storyworld-visual-styles" / "references" / "STYLE_TAXONOMY_20.md"

FORBIDDEN_HARDCODED = ("C:/projects/GPTStoryworld", "C:\\projects\\GPTStoryworld", "/mnt/c/projects/GPTStoryworld")


def parse_frontmatter(text: str) -> dict[str, str]:
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return {}
    out: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def audit() -> dict:
    errors: list[str] = []
    skill_files = sorted(GEMINI_SKILLS_DIR.glob("*/SKILL.md"))
    if len(skill_files) < 5:
        errors.append(f"Expected >=5 skills in gemini-skills/, found {len(skill_files)}")

    seen_names: set[str] = set()
    skills_summary = []

    for sf in skill_files:
        text = sf.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not name:
            errors.append(f"{sf.relative_to(ROOT)}: missing frontmatter name")
        if not desc or len(desc) < 25:
            errors.append(f"{sf.relative_to(ROOT)}: missing or too-short frontmatter description")
        if name in seen_names:
            errors.append(f"Duplicate skill name: {name}")
        seen_names.add(name)

        # Check relative markdown links exist
        for link_target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
            if link_target.startswith(("http://", "https://", "#")):
                continue
            resolved = (sf.parent / link_target).resolve()
            if not resolved.exists():
                errors.append(f"{sf.relative_to(ROOT)}: broken relative link -> {link_target}")

        skills_summary.append({"name": name, "path": str(sf.relative_to(ROOT)).replace("\\", "/")})

    # Portability check: zero hardcoded machine paths across all markdown files in gemini-skills/
    for md in sorted(GEMINI_SKILLS_DIR.rglob("*.md")):
        txt = md.read_text(encoding="utf-8")
        for bad in FORBIDDEN_HARDCODED:
            if bad in txt:
                errors.append(f"{md.relative_to(ROOT)}: contains hardcoded path {bad!r}")

    # Sync check: every styleId in catalog.mjs is documented in STYLE_TAXONOMY_20.md
    if CATALOG_MJS.exists() and TAXONOMY_MD.exists():
        cat_txt = CATALOG_MJS.read_text(encoding="utf-8")
        tax_txt = TAXONOMY_MD.read_text(encoding="utf-8")
        style_ids = re.findall(r'styleId:\s*"([^"]+)"', cat_txt)
        if len(style_ids) != 20 or len(set(style_ids)) != 20:
            errors.append(f"Expected 20 unique styleIds in catalog.mjs, found {len(style_ids)} ({len(set(style_ids))} unique)")
        for sid in style_ids:
            if f"`{sid}`" not in tax_txt:
                errors.append(f"STYLE_TAXONOMY_20.md missing styleId `{sid}`")
    else:
        errors.append("Missing catalog.mjs or STYLE_TAXONOMY_20.md")

    return {
        "ok": len(errors) == 0,
        "skill_count": len(skill_files),
        "skills": skills_summary,
        "errors": errors,
    }


def main() -> int:
    res = audit()
    print(json.dumps(res, indent=2))
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
