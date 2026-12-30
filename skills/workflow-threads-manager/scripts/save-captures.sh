#!/usr/bin/env bash
# Changed by Cheezer AI, 2026-12-29: repaired after a test run
# Before archiving a thread: confirm its worktree has nothing unsaved or unmerged, then copy its gitignored screenshots
# out, because archiving a session deletes its worktree, ignored files included.
#   save-captures.sh <worktree-path> <name> [main-checkout]
# Copies <worktree>/qa/captures/ to <main-checkout>/qa/captures/archived-threads/<name>/ (gitignored there too).
# Exits 2 without copying if the worktree has uncommitted tracked edits or commits not on origin/main.
set -uo pipefail
WT="$1"; NAME="$2"; MAIN="${3:-$(git -C "$WT" worktree list --porcelain | awk '/^worktree /{print $2; exit}')}"
[ -d "$WT" ] || { echo "no worktree at $WT"; exit 1; }
git -C "$WT" fetch -q origin 2>/dev/null
dirty=$(git -C "$WT" status --porcelain | grep -v '^??' | wc -l | tr -d ' ')
ahead=$(git -C "$WT" rev-list --count origin/main..HEAD 2>/dev/null || echo "?")
echo "$(basename "$WT") [$(git -C "$WT" rev-parse --abbrev-ref HEAD)] uncommitted=$dirty unmerged=$ahead"
if [ "$dirty" != 0 ] || [ "$ahead" != 0 ]; then echo "NOT SAFE TO ARCHIVE: unsaved or unmerged work"; exit 2; fi
if [ -d "$WT/qa/captures" ]; then
  mkdir -p "$MAIN/qa/captures/archived-threads/$NAME"
  cp -a "$WT/qa/captures/." "$MAIN/qa/captures/archived-threads/$NAME/" || { echo "copy failed"; exit 1; }
  echo "saved $(du -sh "$MAIN/qa/captures/archived-threads/$NAME" | cut -f1) to qa/captures/archived-threads/$NAME/"
else
  echo "no qa/captures to save"
fi
echo "SAFE TO ARCHIVE"
