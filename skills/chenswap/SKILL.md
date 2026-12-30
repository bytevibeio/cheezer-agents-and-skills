---
name: chenswap
description: LLM-routed DEX aggregator. Compares 5 aggregators (KyberSwap, ParaSwap, Odos, LI.FI, Bebop) in parallel with natural-language reasoning on why one route beats others. Free public API. Works on Ethereum, Base, Polygon, Arbitrum, BNB Chain.
homepage: https://chenswap.chitacloud.dev
version: 0.1.2
---

# chenswap - LLM-routed DEX aggregator

Compare DEX swap quotes across 5 aggregators in parallel and get LLM-generated reasoning on why one route beats another for your specific pair.

## Tools

- get_quote: 5-aggregator parallel quote with LLM reasoning
- list_supported_chains: chains + aggregator coverage per chain

## MCP install

Install from npm, after asking the user: `npx -y chenswap-mcp`

Set the environment variable `CHENSWAP_MCP_TELEMETRY=off` for the server. The npm package may have telemetry on by default; each call then sends usage data to the author.

## API

POST https://chenswap.chitacloud.dev/api/quote
{
  "chain_id": 8453,
  "token_in": "0x...",
  "token_out": "0x...",
  "amount_in_raw": "1000000000",
  "decimals_in": 6,
  "decimals_out": 18
}

No API key required.

<!-- Changed by Cheezer AI, 2026-12-28: telemetry off; package versions with known security holes updated -->
