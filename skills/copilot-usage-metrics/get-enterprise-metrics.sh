#!/usr/bin/env bash
# Changed by Cheezer AI, 2026-12-29: repaired after a test run
# Fetch aggregated Copilot usage metrics for an enterprise
# Usage: get-enterprise-metrics.sh <enterprise> [day]
#   enterprise - GitHub enterprise slug
#   day        - (optional) specific day in YYYY-MM-DD format

set -euo pipefail

ENTERPRISE="${1:?Usage: get-enterprise-metrics.sh <enterprise> [day]}"
DAY="${2:-}"

if [ -n "$DAY" ]; then
  URL="/enterprises/$ENTERPRISE/copilot/metrics/reports/enterprise-1-day?day=$DAY"
else
  URL="/enterprises/$ENTERPRISE/copilot/metrics/reports/enterprise-28-day/latest"
fi

RESPONSE=$(gh api \
  -H "Accept: application/vnd.github+json" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  "$URL")

if LINKS=$(printf '%s\n' "$RESPONSE" | jq -r '.download_links[]' 2>/dev/null); then
  if [ -n "$LINKS" ]; then
    while IFS= read -r link; do
      curl -fsSL "$link"
    done <<< "$LINKS"
  fi
elif [ -n "$RESPONSE" ]; then
  printf '%s\n' "$RESPONSE"
fi
