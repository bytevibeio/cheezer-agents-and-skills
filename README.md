# Cheezer Agents and Skills

The agents, skills and presets of [Cheezer AI](https://cheezer.ai)'s Cloud Agent, as plain files any AI agent
that reads `SKILL.md` skills can use: Claude Code, Codex, OpenCode and others.

- **742 skills** in [`skills/`](skills/README.md): a folder each, with its `SKILL.md` and the files it reads.
- **720 agents** in [`agents/`](agents/README.md): role instructions, a Markdown file each, with a name and a description in front matter.
- **18 role packs and 59 task presets** in [`catalog.json`](catalog.json): an agent with the skills that fit its role or a task.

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
