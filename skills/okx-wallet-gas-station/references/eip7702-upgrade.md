# EIP-7702 Upgrade Flow Reference

EIP-7702 upgrades an EOA wallet to a smart contract wallet, enabling Gas Station (stablecoin gas payment). One-time operation per chain.

---

## When It Triggers

The `unsignedInfo` response contains `needUpdate7702: true` when:
- The wallet has never been upgraded on this chain (DB no record + on-chain not delegated)
- The wallet was upgraded with an old contract version
- DB shows disabled but on-chain still delegated → **no upgrade needed** (status `REENABLE_ONLY`)

The Agent does **not** need to check this manually — the backend handles the decision. The 7702 upgrade is bundled into the same transaction as the user's intent (e.g., token transfer).

---

## Signing Flow

When `needUpdate7702: true`, the response includes `authHashFor7702` alongside `hash` (712).

| Field | Signing Method | Location |
|---|---|---|
| `hash` | `ed25519_sign_eip191(hash, signing_seed, "hex")` | transfer.rs (existing, unchanged) |
| `authHashFor7702` | `sign_eip7702_auth(auth_hash)` | sign.rs — self-contained: loads session, decrypts key, ed25519_sign_hex, zeroizes |

Both signatures go into broadcast `extraData.msgForSign`:
```json
{
  "msgForSign": {
    "signature": "<712 hash signature>",
    "authSignatureFor7702": "<7702 auth hash signature>",
    "sessionCert": "<session cert>"
  }
}
```

### sign_eip7702_auth internals (sign.rs)

```
1. Load session from local store
2. Get session_key from keyring
3. HPKE decrypt → signing_seed
4. base64 encode → signing_seed_b64
5. ed25519_sign_hex(auth_hash, signing_seed_b64) → base64 signature
6. Zeroize signing_seed + signing_seed_b64
7. Return signature
```

Mirrors the `eip712_sign` pattern in sign.rs but skips the `gen-msg-hash` API call — the hash is already provided by `unsignedInfo`.

---

## Two Modes

7702 upgrade has two modes depending on how it's triggered:

### Bundled mode — Gas Station send (current)

When 7702 upgrade happens as part of a Gas Station `wallet send` transaction:
- Upgrade is **bundled into the same transaction** — no separate confirmation
- User confirms Gas Station enablement and the delegation together (Scene A); the prompt must name the delegation
- Upgrade gas cost is included in the `serviceCharge`
- Per-chain: each supported chain requires one upgrade on first use

### Confirmation mode — independent / future scenarios

When 7702 is triggered outside of Gas Station send (e.g., standalone upgrade request, future DeFi/dApp scenarios):
- Must return a **CliConfirming** (exit code 2) prompting the user to acknowledge the 7702 upgrade
- User must explicitly confirm before the upgrade proceeds
- Message should explain: what 7702 is and that it's a one-time per-chain operation

```
# Future CliConfirming pattern:
{
  "confirming": true,
  "message": "Your wallet needs a one-time EIP-7702 upgrade on this chain to enable [feature]. This upgrades your wallet to support smart contract features. Proceed?",
  "next": "Re-run the same command with --force to confirm the 7702 upgrade."
}
```

---

## Disable Gas Station

Backend mechanism reference: calling `POST /gas-station/disable` only flips the DB enable flag (`gas_station_enabled = 0`); no on-chain action, existing delegation retained, `default_gas_token_address` retained. Next enable on this chain routes to `REENABLE_ONLY` — instant DB flip, no re-upgrade.

For user intent mapping ("revoke 7702" / "cancel authorization" / "turn off gas station" / "disable Gas Station" / equivalents in any language → disable Gas Station), and user-facing reply templates: see `gas-station.md` — **User Intent Recognition** table (row "disable gas station") and **User-Facing Reply Templates (Management Commands)** section. Do not maintain a second copy of the reply templates here.

---

## Edge Cases

| Case | Detection | Response |
|---|---|---|
| Upgrade in progress | `gasStationStatus="HAS_PENDING_TX"` + `hasPendingTx: true` | Use the authoritative user message in `gas-station.md` Step 1 table `HAS_PENDING_TX` row. If the user asks what is pending, say so, including a pending EIP-7702 setup. |
| Incompatible on-chain wallet state | Backend returns `gasStationStatus="NOT_APPLICABLE"` + `gasStationUsed=false` on a supported chain where Gas Station should otherwise apply | Backend detects incompatible on-chain wallet state and falls back to normal flow. If user asks, respond: "Gas Station is not available for your wallet on this chain. Please use native tokens to pay gas." If the user asks why, explain that the wallet already has a different EIP-7702 delegation or on-chain state on this chain. |
| Re-enable shortcut | `gasStationStatus="REENABLE_ONLY"` returned (DB disabled + on-chain already delegated) | No on-chain upgrade, no token selection — CLI re-enables silently via the auto-path handler. User-facing: treat like a normal Gas Station send (show `serviceCharge` + `orderId`). If the user asks, say that the earlier EIP-7702 delegation is still in place, so no new on-chain step was needed. |
| User asks "what is 7702" | User asks | "EIP-7702 lets a normal wallet address run smart contract code. Enabling Gas Station sets such a delegation on your wallet on this chain, so that gas can be paid with stablecoins. It stays on-chain after Gas Station is switched off, until you revoke it separately." |
| User asks "how to revoke" / "cancel authorization" / "revoke 7702" | User inquiry | "Turning off Gas Station only switches this chain back to native-token gas. The EIP-7702 delegation stays on your wallet on-chain, and this CLI cannot remove it. To remove it, use a wallet or tool that can revoke EIP-7702 delegations." Offer `wallet gas-station disable` as a separate step; never present it as a revocation. |

<!-- Changed by Cheezer AI, 2026-12-28: the lasting EIP-7702 delegation is named before consent and in answers about revoking -->
