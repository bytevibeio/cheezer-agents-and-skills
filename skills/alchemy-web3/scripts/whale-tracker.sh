#!/bin/bash
# whale-tracker.sh - Run every hour via cron

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WHALE="0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045"
DATA_DIR="$HOME/.openclaw/workspace/data/whales"
mkdir -p "$DATA_DIR"

# Get recent transfers
"$SCRIPT_DIR/alchemy.sh" transfers "$WHALE" --raw > "$DATA_DIR/latest.json"

# Agent analyzes for large moves (>100 ETH)
# If found → send alert to Telegram/Discord
