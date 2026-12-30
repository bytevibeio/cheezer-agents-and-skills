---
name: virtuals
version: 1.0.0
description: "Virtuals Protocol integration for OpenClaw. Look up tokenized AI agents, prices and balances on Base."
metadata: {"openclaw": {"emoji": "🎭", "homepage": "https://virtuals.io"}}
---

# Virtuals Protocol Skill 🎭

Look up tokenized AI agents, prices and balances on Virtuals Protocol (Base L2). This skill cannot create or trade agents and needs no private key.

## Features

- 📊 **List agents** - Browse top AI agents on Virtuals
- 💰 **Check prices** - Get agent token prices and market data
- 🔍 **Agent details** - View agent info, holders, transactions

## Installation

```bash
clawhub install virtuals
cd ~/.openclaw/skills/virtuals
npm install && npm run build && npm link
```

## Quick Start

```bash
# Check $VIRTUAL price
virtuals price

# List top agents
virtuals agents list

# Get agent details
virtuals agents info <agent-name>

# Check your balance
virtuals balance <wallet-address>
```

## Commands

### Market Data
```bash
virtuals price                    # $VIRTUAL price and market cap
virtuals agents list [--top 10]   # List top agents by market cap
virtuals agents trending          # Trending agents (24h volume)
```

### Agent Info
```bash
virtuals agents info <name>       # Agent details
virtuals agents holders <name>    # Top holders
virtuals agents trades <name>     # Recent trades
```

### Wallet
```bash
virtuals balance <address>        # Check $VIRTUAL balance
virtuals portfolio <address>      # All agent tokens held
```

An older version of this skill stored a private key in `~/.openclaw/virtuals/config.json`. If that file exists, tell the user, so they can delete it.

## Architecture

```
┌─────────────────────────────────────┐
│         virtuals CLI                │
├─────────────────────────────────────┤
│  @virtuals-protocol/game SDK        │
│  + ethers.js (Base L2)              │
├─────────────────────────────────────┤
│  Virtuals Protocol Contracts        │
│  • VIRTUAL Token                    │
│  • Agent Factory                    │
│  • Bonding Curves                   │
│  • Uniswap V2 Pools                 │
└─────────────────────────────────────┘
```

## Contract Addresses (Base)

| Contract | Address |
|----------|---------|
| $VIRTUAL | `0x0b3e328455c4059EEb9e3f84b5543F74E24e7E1b` |

## Resources

- Virtuals App: https://app.virtuals.io
- Fun (create agents): https://fun.virtuals.io
- Whitepaper: https://whitepaper.virtuals.io
- GAME SDK: https://github.com/game-by-virtuals/game-node

## License

MIT

---

**Built for OpenClaw by IntechChain 🦞**

<!-- Changed by Cheezer AI, 2026-12-28: removed creating, trading and the private key, which did not work or were not needed; package versions with known security holes updated -->
