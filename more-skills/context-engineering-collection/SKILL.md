---
name: context-engineering-collection
description: "Selects a context engineering skill for a concrete agent problem. Use when choosing between context management, coordination, runtime controls and evaluation."
---

# Choose a context engineering skill

Start with the decision blocking progress. Read one procedure and follow its links only when the task needs them. If the user already specified the method, preserve it. An ordinary edit may need none of these skills.

**Choose by the missing evidence.** If a summary omits a correction, first check the source and what the reader received. A correction lost in retrieval calls for a different repair from one lost while writing the summary. If both survived, test whether the reader used them.

**Pass a result between workers.** Give the next worker the observation, the revision it covers and what remains uncertain. For example, “The destination confirms delivery for revision 8. The user changed the audience at revision 9. Keep the receipt, stop the queued reminder and check the audience before preparing a replacement.” The receipt establishes what happened. Permission for another send is a separate decision.

## Identify the failure

| Request | Read |
| --- | --- |
| Reconstruct the exact request a worker received | [context-fundamentals](../context-fundamentals/SKILL.md) |
| Locate a missing passage between source and rendered input | [retrieval-diagnostics](../retrieval-diagnostics/SKILL.md) |
| Test why a reader missed evidence it actually saw | [context-degradation](../context-degradation/SKILL.md) |
| Check whether reports rely on the same observation | [evidence-reconciliation](../evidence-reconciliation/SKILL.md) |
| Recover unfinished work after a crash, timeout or takeover | [runtime-continuity](../runtime-continuity/SKILL.md) |

## Change the context

| Request | Read |
| --- | --- |
| Preserve task state through a shorter summary | [context-compression](../context-compression/SKILL.md) |
| Reduce cost or latency from repeated input, tools and history | [context-optimization](../context-optimization/SKILL.md) |
| Measure when a model can safely decide to compact | [compaction-control-profiling](../compaction-control-profiling/SKILL.md) |
| Let a model edit its current context under runtime controls | [self-managed-context](../self-managed-context/SKILL.md) |
| Retrieve large outputs from files on demand | [filesystem-context](../filesystem-context/SKILL.md) |
| Resolve a correction across sessions or remove a stored fact | [memory-systems](../memory-systems/SKILL.md) |
| Explore task-specific KV cache transfer in a controlled runtime | [latent-briefing](../latent-briefing/SKILL.md) |

## Design the work

| Request | Read |
| --- | --- |
| Decide whether a model belongs in a pipeline | [project-development](../project-development/SKILL.md) |
| Specify tool inputs, partial effects and safe retries | [tool-design](../tool-design/SKILL.md) |
| Apply a correction or cancellation to work in progress | [mid-run-steering](../mid-run-steering/SKILL.md) |
| Weigh parallelism against handoff cost and shared failure | [multi-agent-patterns](../multi-agent-patterns/SKILL.md) |
| Specify what each worker should return and how to check it | [long-horizon-prompting](../long-horizon-prompting/SKILL.md) |
| Design remote workers and session isolation | [hosted-agents](../hosted-agents/SKILL.md) |
| Trace beliefs, goals and commitments in a formal model | [bdi-mental-states](../bdi-mental-states/SKILL.md) |

## Control and evaluate

| Request | Read |
| --- | --- |
| Set budgets, protect the verifier and recover interrupted trials | [harness-engineering](../harness-engineering/SKILL.md) |
| Review persistent changes to instructions or capabilities | [instruction-surface-security](../instruction-surface-security/SKILL.md) |
| Test whether a self-edit improves the next attempt on unseen work | [self-improvement-loops](../self-improvement-loops/SKILL.md) |
| Test the resulting state and measure failures | [evaluation](../evaluation/SKILL.md) |
| Calibrate a model judge for subjective criteria | [advanced-evaluation](../advanced-evaluation/SKILL.md) |

**Version**: 3.0.0-rc.4

<!-- Changed by Cheezer AI, 2026-12-28: links to other files put right -->
