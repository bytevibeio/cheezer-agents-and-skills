---
name: jerryliu369-edgar-financials
description: Query and analyze SEC filings using EdgarTools
---

<!--
  Imported from: https://github.com/dgunning/edgartools
  Source Path: edgar/ai/skills/core/SKILL.md
  Curated for awesome-quant-skills
-->

# EdgarTools

Analyze SEC filings and financial statements.

## Skills

| Skill | Purpose |
|-------|---------|
| core (this directory) | Company lookup, filings, search |
| financials/ | Financial statements and metrics |
| reports/ | 10-K/10-Q/8-K section extraction |
| holdings/ | 13F institutional holdings |
| ownership/ | Form 3/4/5 insider transactions |
| xbrl/ | Low-level XBRL facts and concepts |
| forms.yaml | SEC form type mappings |

Each skill directory has `skill.yaml` (patterns and examples) and `sharp-edges.yaml` (common mistakes to avoid).

## Quick Setup

```python
from edgar import set_identity
set_identity("Your Name your@example.com")  # Required
```

## API Discovery

Every object has `.docs` for API reference:

```python
company.docs                    # Full API guide
company.docs.search("filings")  # Search for specific topic
filing.docs.search("xbrl")      # How to access XBRL
```

## Common Entry Points

```python
from edgar import Company, get_filings, find

company = Company("AAPL")           # By ticker
filing = find("0000320193-25-000079")  # By accession
filings = get_filings(form="10-K", year=2024)  # Discovery
```

## Files not included

This skill names files it does not contain: `financials`, `forms.yaml`, `holdings`, `ownership`, `reports`, `xbrl`. Use the file of that name if your project has it; otherwise do not look for it and go on without it.

<!-- Changed by Cheezer AI, 2026-12-28: header moved to the first line; name field is the folder name; note on files that are not included; sample addresses moved to reserved names; dead links removed -->
