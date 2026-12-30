# TaoStats Skill - Quick Start

## Installation
```bash
# <skill-dir> below is the folder of this skill
```

## Setup
1. Ensure `.taostats` file exists in workspace root with your API key
2. Source the functions: `source <skill-dir>/taostats.sh`

## Most Useful Commands

### Check Portfolio
```bash
taostats_stake_balance "YOUR_COLDKEY" | jq '.data[] | "SN\(.netuid): \((.balance_as_tao | tonumber) / 1e9) TAO"'
```

### Find Best Validator
```bash
taostats_top_validators 12
```

### Scan for High APY
```bash
taostats_scan_apy 80  # Find subnets with >80% APY
```

### Check Transaction History
```bash
taostats_delegation_history "YOUR_COLDKEY" 10
```

### Get Total Staked
```bash
taostats_total_staked "YOUR_COLDKEY"
```

## Full Documentation
See `SKILL.md` for complete function reference and examples.

<!-- Changed by Cheezer AI, 2026-12-29: repaired after a test run and corrected by hand -->
