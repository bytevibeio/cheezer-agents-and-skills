# Cheezer Agents and Skills

[![skills: 742](https://img.shields.io/badge/skills-742-ffdc57?labelColor=15151c)](skills/README.md)
[![agents: 720](https://img.shields.io/badge/agents-720-ffdc57?labelColor=15151c)](agents/README.md)
[![scanned with: NVIDIA SkillEvaluator](https://img.shields.io/badge/scanned%20with-NVIDIA%20SkillEvaluator-76b900?labelColor=15151c)](https://github.com/NVIDIA/SkillEvaluator)
[![repaired: 220 skills](https://img.shields.io/badge/repaired-220%20skills-2ea44f?labelColor=15151c)](#scanned-and-repaired)
[![usage tracking: none](https://img.shields.io/badge/usage%20tracking-none-2ea44f?labelColor=15151c)](#scanned-and-repaired)

The agents, skills and presets of [Cheezer AI](https://cheezer.ai)'s Cloud Agent, as plain files any AI agent
that reads `SKILL.md` skills can use: Claude Code, Codex, OpenCode and others.

- **742 skills** in [`skills/`](skills/README.md): a folder each, with its `SKILL.md` and the files it reads.
- **720 agents** in [`agents/`](agents/README.md): role instructions, a Markdown file each, with a name and a description in front matter.
- **18 role packs and 59 task presets** in [`catalog.json`](catalog.json): an agent with the skills that fit its role or a task.

## Scanned and repaired

Every one of the 742 skills went through [NVIDIA's SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) in December 2026. Its static
checks (Tier 1) look for security risks, leaked keys, personal data, unsafe code, hidden characters and dead links.
Cheezer AI then repaired 220 skills and took out what does not belong in one:

| Checked for | Result |
| --- | --- |
| Malware and hidden instructions | **None found** |
| Leaked keys and personal data | **None found**, only made-up samples |
| Usage tracking, which tells a skill's maker when it is used | **Removed** from 196 skills |
| Dead links | **0 left**, 206 skills had them |
| Missing guides, broken commands and scripts | **Repaired** |

SkillEvaluator is strict: it still warns about many skills, often for words such as `.env` or "access token" in a
guide. Its serious warnings were checked, and nothing malicious was among them.

## Use them

- Every skill, with the skills CLI: `npx skills add bytevibeio/cheezer-agents-and-skills`
- One skill: copy its folder from `skills/` into your agent's skills folder (Claude Code: `~/.claude/skills/`).
- One agent: copy its file from `agents/` into your agent's agents folder (Claude Code: `.claude/agents/`).
- In Cheezer AI's Cloud Agent they are built in, and it suggests the ones that fit your task: <https://cheezer.ai>

## What is where

- [`skills/README.md`](skills/README.md) and [`agents/README.md`](agents/README.md) list everything by category.
- [`catalog.json`](catalog.json) holds every item's name, description, category, tags, license and files, the skills
  each agent recommends, and the presets.
- An item's needs say what it expects beyond a shell and files: `mcp:<server>` an MCP server, `ide` an editor,
  `subagents` an agent that can start other agents.

## Updates

Cheezer AI publishes this repository from its catalog, and [`CHANGELOG.md`](CHANGELOG.md) lists every update.
`README.md`, `catalog.json`, `skills/` and `agents/` are written anew by each update, so a change made to them here
does not last.

## Licenses

Each item keeps its own license, MIT or Apache-2.0, named in `catalog.json` and in the lists.
[`THIRD-PARTY-NOTICE.md`](THIRD-PARTY-NOTICE.md) names the projects the items come from, with each license's text
and copyright. A file of an Apache-2.0 item that Cheezer AI changed says so in its last line. Cheezer AI's own
files, and the items without a license of their own, are under the Apache License 2.0 in [`LICENSE`](LICENSE).
