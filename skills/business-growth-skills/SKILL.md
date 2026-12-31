---
name: "business-growth-skills"
description: "Picks the right skill for a question about customers or sales: account health and churn, RFP answers, sales forecast, proposals and contracts, or support staffing. Use when a request about keeping customers, winning deals or growing sales is broad or touches several of these, and it is unclear where to start. Not for one clear task or for financial projections."
license: MIT
metadata:
  version: 2.9.0
  tags:
    - business
    - customer-success
    - sales
    - revenue-operations
    - growth
  agents:
    - claude-code
    - codex-cli
    - openclaw
---

# Business & Growth Skills — Router

This plugin bundles **5 skills** (this router is the 6th folder under `business-growth/skills/`). Each skill is self-contained.

## Routing table

Match the request, then load `business-growth/skills/<skill>/SKILL.md`. If multiple rows match, ask one clarifying question first.

| Request signals | Skill | Path |
|---|---|---|
| Customer health scores, churn risk, expansion plays | customer-success-manager | `skills/customer-success-manager/` |
| RFP/RFI coverage, competitive positioning, PoC plans | sales-engineer | `skills/sales-engineer/` |
| Pipeline coverage, forecast accuracy (MAPE), GTM efficiency | revenue-operations | `skills/revenue-operations/` |
| Proposals, contracts, statements of work, DPAs | contract-and-proposal-writer | `skills/contract-and-proposal-writer/` |
| Support SLAs, agent staffing (Erlang C), ticket deflection | support-ops | `skills/support-ops/` |

## Quick start

```bash
# Example: route an account-health request
cat business-growth/skills/customer-success-manager/SKILL.md
python3 business-growth/skills/customer-success-manager/scripts/health_score_calculator.py --help
```

## Rules

- Route to exactly one skill, then follow that skill's workflow. This router ships no tools of its own.
- Use the skills' Python scorers for metrics, not manual estimates; deal/contract outputs are drafts for human legal/commercial review.

## Files not included

`health_score_calculator.py` is in the skill `customer-success-manager`. Install that skill beside this one; `business-growth/skills/customer-success-manager` above means its folder.

Without this file, skip the call and go on with the rest of the skill.

<!-- Changed by Cheezer AI, 2026-12-29: note on files that are not included -->
