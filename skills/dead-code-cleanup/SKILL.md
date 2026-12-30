---
name: dead-code-cleanup
description: "Finds unused exports, files and dependencies, reports findings, and removes approved dead code with tests. Use when cleaning up dead code and unused dependencies while verifying tests after each deletion."
---

# Refactor Clean

Safely identify and remove dead code with test verification:

1. Run dead code analysis tools:
   - knip: Find unused exports and files
   - depcheck: Find unused dependencies
   - ts-prune: Find unused TypeScript exports

2. Generate comprehensive report in .reports/dead-code-analysis.md

3. Categorize findings by severity:
   - SAFE: Unused utilities
   - CAUTION: Test files, API routes, components
   - DANGER: Config files, main entry points

4. Propose safe deletions only and wait for approval

5. Before each deletion:
   - Run full test suite
   - Verify tests pass
   - Apply change
   - Re-run tests
   - Undo only this change if tests fail

6. Show summary of cleaned items

Never delete code without running tests first!

<!-- Changed by Cheezer AI, 2026-12-28: test files are not safe to delete, waits for approval -->
