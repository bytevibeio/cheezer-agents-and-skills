Check each wallet's balance (use the addresses from Step 5, and ARC-TESTNET on testnet):

```bash
circle wallet balance --address '<addr>' --chain ARC --output json
```

**If no wallet has USDC funds:**

Ask the user: "Your wallet doesn't have any USDC yet. Would you like to fund it now?"

- **If yes**: Use the installed `fund-agent-wallet` skill; if it isn't installed, tell the user which skill is missing and wait.
- **If no**: Proceed to service discovery (Step 7)

<!-- Changed by Cheezer AI, 2026-12-28: uses the installed Circle skills instead of installing or loading them from the web -->
