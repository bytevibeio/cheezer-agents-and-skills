The Circle CLI and Circle's skills change independently of this document. The agent should be aware of the commands below and surface them to the user when contextually relevant — for example at the start of a session, after a long gap between uses, or when a command produces unexpected output that may indicate stale tooling. Work with the user before running anything.

**Check the CLI version (also surfaces any update notice from Circle's server):**

```bash
circle --version
```

**Update the CLI to the latest version (only after the user agrees):**

```bash
npm install -g @circle-fin/cli@latest
```

**Outdated skills:** tell the user which installed Circle skill seems outdated. Do not update skills yourself.

<!-- Changed by Cheezer AI, 2026-12-28: uses the installed Circle skills instead of installing or loading them from the web -->
