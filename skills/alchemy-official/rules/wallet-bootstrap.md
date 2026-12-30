# Wallet Setup

Use this rule when the agent does not yet have access to an Ethereum wallet for signing.

## Determine Wallet Source

Ask the user:

> Do you have an existing Ethereum wallet you'd like to use, or should I create a new one?

Based on the answer, follow one of the three paths below.

---

## Path A: Use an Existing Connected Wallet

If the user already has a wallet available (e.g. a private key in an environment variable or config file), derive the account from it and proceed directly to [Fund the Wallet](#fund-the-wallet).

---

## Path B: Import an Existing Wallet

Never ask for the private key in the chat. The user puts it in the environment variable `WALLET_PRIVATE_KEY` themselves; the code reads it from there. Do not print it or write it to a file.

```typescript
import { privateKeyToAccount } from "viem/accounts";

const account = privateKeyToAccount(process.env.WALLET_PRIVATE_KEY as `0x${string}`);
console.log(account.address);
```

Proceed to [Fund the Wallet](#fund-the-wallet).

---

## Path C: Create a New Wallet

### 1. Add `wallet.json` to `.gitignore`

```bash
echo "wallet.json" >> .gitignore
```

### 2. Generate a private key and save it to `wallet.json`

```typescript
// create-wallet.ts
import { writeFileSync } from "node:fs";
import { generatePrivateKey, privateKeyToAccount } from "viem/accounts";

const privateKey = generatePrivateKey();
const account = privateKeyToAccount(privateKey);

const wallet = {
  address: account.address,
  privateKey: privateKey,
};

// "wx" stops instead of overwriting an existing wallet
writeFileSync("wallet.json", JSON.stringify(wallet, null, 2), { mode: 0o600, flag: "wx" });
console.log(wallet.address);
```

```bash
npx tsx create-wallet.ts
```

This prints only the address. The private key is stored unencrypted in `wallet.json`; tell the user where the file is, and never read it into the chat.

Proceed to [Fund the Wallet](#fund-the-wallet).

---

## Fund the Wallet

### Testnet (Base Sepolia)

1. Go to the [Circle USDC faucet](https://faucet.circle.com/)
2. Select **Base Sepolia**
3. Paste your wallet address
4. Request testnet USDC

The USDC will arrive at your address on Base Sepolia (`0x036CbD53842c5426634e7929541eC2318f3dCF7e`).

### Mainnet

Transfer USDC to your wallet address on Base Mainnet.

## Load the Wallet in Code

```typescript
import { readFileSync } from "node:fs";
import { privateKeyToAccount } from "viem/accounts";

const privateKey = (process.env.WALLET_PRIVATE_KEY ??
  JSON.parse(readFileSync("wallet.json", "utf-8")).privateKey) as `0x${string}`;

const account = privateKeyToAccount(privateKey);
```

Use this `account` for SIWE token generation (see [authentication](authentication.md)) and payment signing (see [making-requests](making-requests.md)).

<!-- Changed by Cheezer AI, 2026-12-28: private key is read from an environment variable or a file with owner-only rights and is never printed -->
