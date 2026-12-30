---
name: opencode
description: Monitor and manage your OpenCode tasks using helper scripts.
metadata: {"vikingbot":{"emoji":"💻","requires":{"bins":["python3"]}}}
---

# OpenCode Skill

Use helper scripts to manage your OpenCode instances.

## Helper Scripts

All scripts are in this skill directory. Install the required package first:
```bash
pip install opencode-ai
```

Run them from the skill directory with:
```bash
python3 script_name.py
```

Note: Do not kill the opencode process.

## Scripts

### `list_sessions.py` 
Listing all OpenCode sessions

Example:
python3 list_sessions.py

## Session Status Types

- **🟢 WAITING**: Last message was from user - agent is waiting for input
- **🔴 WORKING**: Last message was from assistant - agent recently finished or may be working
- **🟡 UNKNOWN**: Cannot determine status

<!-- Changed by Cheezer AI, 2026-12-29: repaired after a test run: a missing file, a command or option that does not exist, a package that was not named -->
