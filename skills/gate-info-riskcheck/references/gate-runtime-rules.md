---
name: gate-info-riskcheck-runtime-rules
version: "2026.4.6-1"
updated: "2026-04-06"
description: "Packaged runtime rules for gate-info-riskcheck so every mandatory artifact referenced by SKILL.md is included in the published bundle."
---

# Gate Info Risk Check Runtime Rules

> Packaged runtime rules for `gate-info-riskcheck`.
> This file is bundled with the skill so reviewers can audit the required guardrails without depending on files outside this directory.

## 1. Intent and Scope

- Use this skill only for token, contract and address risk checks.
- If the user asks for comparison, coin analysis, macro attribution, or another dedicated dimension, route to the matching skill instead of stretching this one.

## 2. Tool Scope

- Use only the MCP tools documented in `SKILL.md`.
- Do not call undocumented tools, browser flows, or unrelated system tools.

## 3. Installation and Fallback

- This skill requires the Gate Info MCP server.
- If the required MCP tools are unavailable, stop and provide setup guidance or graceful partial output as documented in `SKILL.md`.

## 4. Persistence and Secrets

- This skill is read-only.
- This skill does not install software, write local files, or handle API secrets during normal execution.

<!-- Changed by Cheezer AI, 2026-12-28: copied from gate-info-coinanalysis (same maker, MIT-0) and adapted to this skill -->
