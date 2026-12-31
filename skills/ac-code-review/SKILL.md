---
name: ac-code-review
description: "Prepares and reviews pull requests: a clear description, a size people can review, a check of your own diff, stacked PRs, and comments that say what blocks the merge. Use when opening a pull request, writing its description, splitting one that is too big, or reviewing a diff and deciding if it can be merged. Small PRs too. Not for commit messages or a pure security review."
license: MIT
metadata:
  domain: software-engineering
  status: seedling
---

# Code Review

## Overview

Two leaves cover both sides of a change. The author leaf prepares it: one self-contained unit, a description that lets a stranger judge it, self-review, and a review packet when an agent wrote the code. The reviewer leaf judges it: what to check and in what order, labelled comments, response time, and the approve rule.

## When to use

- Opening, sizing or splitting a PR; stacked PRs; drafting the description.
- Self-review before requesting review; CI green first.
- Attaching the review packet for agent-written changes.
- Reviewing a diff: blocking versus non-blocking comments, verdicts, merge calls.

## When not to use

- Commit wording, rebasing and history repair — outside this skill.
- Branch protection, merge queues and CODEOWNERS setup — outside this skill.
- Whole-program governance of machine-written code — outside this skill.

## Precedence

> The deepest loaded instruction governs its uniquely-claimed scope; every `scope:` string is claimed by exactly one file in this tree; no leaf may widen a prohibition declared by an ancestor — leaves narrow, never override upward.

## Subskill index

| Leaf | Task | Trigger |
|---|---|---|
| `subskills/pr-authoring.md` | Prepare the change | "open a PR" |
| `subskills/code-review.md` | Judge the change | "review this PR" |

## See also

- `subskills/pr-authoring.md` — the author's half.
- `subskills/code-review.md` — the reviewer's half.

<!-- Changed by Cheezer AI. -->
