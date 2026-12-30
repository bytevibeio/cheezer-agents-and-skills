# Companion Tooling

Validation tools layered on top of Matt's write-a-skill. Use these when authoring a new skill in this repo.

## Validation Tools (stdlib Python)

| Tool | Purpose | Run before |
|---|---|---|
| `scripts/skill_description_validator.py` | Validates description: ≤1024 chars, third person, "Use when" trigger, action verb in first sentence | First draft of SKILL.md |
| `scripts/skill_structure_validator.py` | Validates folder structure: SKILL.md present, ≤100 lines, references one level deep, no circular refs | Pre-commit |
| `scripts/skill_review_checklist_runner.py` | Runs all 6 review-checklist items from Matt's write-a-skill against a skill folder | Final check before PR |

All three tools:
- Stdlib-only (no external dependencies)
- Run with embedded sample if no path provided
- Output text or JSON (`--output json`)
- Exit code: 0 if PASS, 1 if FAIL/WARN

## Why Wrap Matt's Original

Matt's write-a-skill is a tight, principled, ~93-line skill — perfect as-is for individual authoring sessions. The wrapper layers add two things this repo benefits from at scale:

1. **Programmatic enforcement** of Matt's review checklist (the validation tools) — prevents human review-checklist drift across 100+ skills.
2. **Citation-backed references** — Matt links to his own materials; the wrapper adds 5+ authoritative external sources per reference (Anthropic skill docs + community precedent + research) for newcomers learning the pattern.

This is the hybrid voice approach: Matt's words for the principles, our additions for the tooling.

## Attribution

Original: [matt-pocock/skills/skills/productivity/write-a-skill](https://github.com/mattpocock/skills/tree/main/skills/productivity/write-a-skill) (MIT).

---

**Source authorities (non-exhaustive):**

- **Matt Pocock — write-a-skill** (https://github.com/mattpocock/skills/, MIT, 2024) — the upstream source
- **Anthropic — Skills documentation** (https://docs.claude.com/en/docs/agents/skills) — official guidance on skill structure
- **Anthropic Engineering Blog — Skills patterns** (continuously updated) — patterns for skill authoring
- **Karpathy, A. — "Software 3.0" + LLM coding pitfalls** (X.com posts 2024-2025) — discipline reference applied throughout this repo's karpathy-coder skill
- **Pareto principle applied to documentation** — concise = trustworthy; 80% of value in 20% of words
- **Hyrum's Law** as applied to skill descriptions — once a description shape is observed, downstream agents depend on it
- **Conway's Law as applied to skill libraries** — skill organization mirrors team responsibilities; progressive disclosure mirrors information needs across team boundaries

<!-- Changed by Cheezer AI, 2026-12-29: repaired after a test run and corrected by hand -->
