<p align="center">
  <img src="https://cheezer.ai/assets/brand/cheezer-mark.svg" width="88" alt="Cheezer AI">
</p>

<h1 align="center">Cheezer Skill Hub</h1>

<p align="center">
  10,346 skills and 931 agents, a folder or a file each.<br>
  <a href="https://cheezer.ai/skill-hub/">Open the hub</a> ·
  <a href="#use-them">Use a skill</a> ·
  <a href="skills/README.md">All categories</a> ·
  <a href="https://cheezer.ai/docs/skill-hub/">Docs</a>
</p>

<p align="center">
  <a href="skills/README.md"><img src="https://img.shields.io/badge/skills-10%2C346-ffdc57?labelColor=15151c" alt="skills: 10,346"></a>
  <a href="agents/README.md"><img src="https://img.shields.io/badge/agents-931-ffdc57?labelColor=15151c" alt="agents: 931"></a>
  <a href="https://github.com/NVIDIA/SkillEvaluator"><img src="https://img.shields.io/badge/scanned%20with-NVIDIA%20SkillEvaluator-76b900?labelColor=15151c" alt="scanned with: NVIDIA SkillEvaluator"></a>
  <a href="#scanned-and-repaired"><img src="https://img.shields.io/badge/repaired-2%2C772%20skills-2ea44f?labelColor=15151c" alt="repaired: 2,772 skills"></a>
</p>

The agents, skills and presets of [Cheezer AI](https://cheezer.ai)'s Agent Sandbox, as plain files any AI agent
that reads `SKILL.md` skills can use: Claude Code, Codex, OpenCode and others.

- **10,346 skills** in [`skills/`](skills/README.md): a folder each, with its `SKILL.md` and the files it reads.
- **931 agents** in [`agents/`](agents/README.md): role instructions, a Markdown file each, with a name and a description in front matter.
- **37 role packs and 231 task presets** in [`catalog.json`](catalog.json): an agent with the skills that fit its role or a task.

## Scanned and repaired

Every skill in the catalog went through [NVIDIA's SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) in December 2026: 10,370 then. Its
static checks (Tier 1) look for security risks, leaked keys, personal data, unsafe code, hidden characters and dead links.

| Step | Result |
| --- | --- |
| Serious warnings | Read one by one. Skills with malware or hidden instructions were **left out** |
| Tried out in sealed containers | The scripts or commands of 1,361 skills |
| Repaired or labelled | 2,772 skills: broken scripts and commands, dead links, usage tracking, missing guides |
| Costs money, sends data or is for security tests only | Said **first** in the skill's description |

That is a careful check and no guarantee: read a skill before you give it a key, a wallet or a server. SkillEvaluator is
strict and still warns about many skills, often for words such as `.env` or "access token" in a guide.

## Use them

- One skill, with the skills CLI, by its folder's whole address: that takes seconds, the repository's short name loads all of it first.
  `npx skills add https://github.com/bytevibeio/cheezer-agents-and-skills/tree/main/skills/<its folder's name>`
- Or copy its folder from `skills/` into your agent's skills folder (Claude Code: `~/.claude/skills/`). Take the few you
  need: an agent reads the description of every skill it has.
- If your agent leaves a skill closed, put this line into the `AGENTS.md` of your project (into `CLAUDE.md` if there is one, for
  Claude Code). In our test OpenCode then opened the right skill for 94 of 100 requests instead of 83, Claude Code for 98 instead of 86:

  ```text
  Before you start a task, look through your skills. If one is made for this kind of task, open it first, even if you could do the task without it.
  ```

- One agent: copy its file from `agents/` into your agent's agents folder (Claude Code: `.claude/agents/`).
- In Cheezer AI's Agent Sandbox they are built in: find them by search or category at <https://cheezer.ai/skill-hub/>, or take what it suggests.

## What is where

- [`skills/README.md`](skills/README.md) and [`agents/README.md`](agents/README.md) lead to everything by category. GitHub
  shows only the first 1,000 folders of `skills/`; the lists hold all of them.
- [`more-skills/`](more-skills/README.md) holds skills too big for Agent Sandbox, [`non-commercial/`](non-commercial/README.md)
  skills that may not be used in a paid product, [`workflows/`](workflows/README.md) agentic workflows for GitHub Actions.
  None of them is in `catalog.json`.
- [`catalog.json`](catalog.json) holds every item's name, description, category, tags, license and files, the skills
  each agent recommends, and the presets.
- An item's needs say what it expects beyond a shell and files: `key:<service>` your own account or API key there,
  `app:<program>` a program, system or device, `mcp:<server>` an MCP server (Cheezer AI's MCP Hub has over 17,000 to
  connect), `ide` an editor, `subagents` an agent that can start other agents.

## Updates

Cheezer AI publishes this repository from its catalog, and [`CHANGELOG.md`](CHANGELOG.md) lists every update.
`README.md`, `catalog.json`, `skills/`, `agents/` and `lists/` are written anew by each update, so a change made to them
here does not last.

## Licenses

Each item keeps its own license, named in `catalog.json` and in the lists: MIT or Apache-2.0 for most, Creative Commons
Attribution, AGPL, GPL or another free license for some.
[`THIRD-PARTY-NOTICE.md`](THIRD-PARTY-NOTICE.md) names the projects and authors the items come from, with the licenses' texts
and copyright. A file of an Apache-2.0 item that Cheezer AI changed says so in it. Cheezer AI's own
files, and the items without a license of their own, are under the Apache License 2.0 in [`LICENSE`](LICENSE).
