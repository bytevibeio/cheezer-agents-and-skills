---
name: x402-private-search
description: Make paid API requests using the x402 HTTP payment protocol (USDC on Base Sepolia). Use when you need to access x402-protected services or pay for API calls with crypto. Handles wallet setup, payment signing, and request retry automatically.
---

> **Before you use this:** Pays from your wallet without asking, up to $1 of test money per request.

# x402 Client

Make HTTP requests to x402-protected APIs. The x402 protocol uses HTTP 402 responses to request payment — this skill handles signing USDC payments and retrying automatically.

## Prerequisites

- Node.js 18+ installed
- A Base Sepolia wallet with ETH (gas) and USDC (payments)

## First-Time Setup

### 1. Install dependencies

```bash
bash <skill-dir>/scripts/setup.sh
```

This installs the x402 SDK to `~/.x402-client/`. Only needed once.

### 2. Generate a wallet (if you don't have one)

```bash
cd ~/.x402-client && node wallet-gen.mjs --out wallet.key
```

### 3. Fund the wallet

Get testnet tokens from faucets:

- **Base Sepolia ETH** (gas): https://www.alchemy.com/faucets/base-sepolia
- **Base Sepolia USDC** (payments): https://faucet.circle.com/ → select Base Sepolia + USDC

Send both to the wallet address printed by wallet-gen.

### 4. Store the key

Set the environment variable for future use:

```bash
export X402_PRIVATE_KEY=$(cat ~/.x402-client/wallet.key)
```

Or pass `--key-file ~/.x402-client/wallet.key` to each request.

## Making Paid Requests

Use `x402-fetch.mjs` to make any x402-paid HTTP request:

```bash
# Call a paid endpoint of a service the user named
cd ~/.x402-client && node x402-fetch.mjs \
  "https://<service-url>/<endpoint>" \
  --key-file wallet.key
```

The script pays only in test USDC on Base Sepolia, and at most $1 per request. For a higher price, ask the user first, then add `--max-usd <amount>`.

The script automatically:
1. Makes the HTTP request
2. If 402 received, parses payment requirements
3. Signs a USDC payment with your wallet
4. Retries with the payment header
5. Outputs the response JSON to stdout

All scripts must be run from `~/.x402-client/` (where node_modules lives):

```bash
cd ~/.x402-client && node x402-fetch.mjs "<url>" --key-file wallet.key
```

## Troubleshooting

- **"insufficient funds"**: Wallet needs more USDC or ETH. Use faucets above.
- **402 with no auto-payment**: Ensure setup.sh was run and you're executing from `~/.x402-client/`.
- **Service not reachable**: The service URL may have changed. Ask the service operator.

<!-- Changed by Cheezer AI, 2026-12-29: removed an anonymous temporary search service, references/services.md deleted; repaired after a test run and corrected by hand -->
