# Aave V3 GraphQL API Reference

## Endpoint

**URL:** `https://api.v3.aave.com/graphql`

**Method:** POST

**Headers:**
```json
{
  "Content-Type": "application/json"
}
```

## Queries

The script sends three queries. `market` is the pool address of the chain (see `CHAIN_CONFIG` in `scripts/monitor.js`), the chain is chosen with `chainId` in the query.

```graphql
query {
  userMarketState(request: { user: "0x...", market: "0x...", chainId: 1 }) {
    totalDebtBase
    totalCollateralBase
    healthFactor
  }
}
```

```graphql
query {
  userBorrows(request: { user: "0x...", markets: [{ chainId: 1, address: "0x..." }] }) {
    currency { symbol decimals }
    debt { amount { value } }
    apy { value }
  }
}
```

```graphql
query {
  userSupplies(request: { user: "0x...", markets: [{ chainId: 1, address: "0x..." }] }) {
    currency { symbol decimals }
    balance { amount { value } }
    apy { value }
    isCollateral
  }
}
```

### Response fields

All numbers are text with the decimal point already in place. Do not divide them by 10^27 or by the decimals of the asset.

| Field | Example | Description |
|-------|---------|-------------|
| `healthFactor` | `"1.1775"` | 1.0 = liquidation threshold. `null` when the wallet has no debt. |
| `totalCollateralBase` | `"150365.59"` | Value of the collateral in US dollars |
| `totalDebtBase` | `"90662.65"` | Value of the debt in US dollars |
| `debt.amount.value`, `balance.amount.value` | `"90680.457278"` | Amount in units of the asset (here USDC). The unformatted number is in `amount.raw`. |

---

## Key Calculations

### Health Factor (HF)

```
HF = Total Collateral × Avg Liquidation Threshold / Total Debt
```

- HF ≤ 1.2 → Warning (default)
- HF ≤ 1.05 → Critical (default)
- HF < 1.0 → The position can be liquidated

### Debt Ratio

```javascript
const debtRatio = (parseFloat(totalDebtBase) / parseFloat(totalCollateralBase)) * 100;
```

Example: 60% debt ratio = you borrowed 60% of your collateral value.

---

## Chain Configuration

The endpoint is the same for every chain: Ethereum (1), Polygon (137), Arbitrum (42161), Optimism (10), Base (8453), Avalanche (43114), Gnosis (100).

---

## Error Responses

### GraphQL error

```json
{ "errors": [ { "message": "..." } ] }
```

The script stops with this message. It never reports "stable" when a part of the answer is missing.

### Wallet without a position

`healthFactor` is `null` and `totalDebtBase` is `"0.00000000"`.

### HTTP error (for example 503)

**Handling:** Retry with exponential backoff.

---

## Example Request/Response

### Request

```bash
curl -X POST https://api.v3.aave.com/graphql \
  -H "Content-Type: application/json" \
  -d '{"query": "query { userMarketState(request: { user: \"0x1234567890abcdef1234567890abcdef12345678\", market: \"0x87870Bca3F3fD6335C3F4ce8392D69350B4fA4E2\", chainId: 1 }) { totalDebtBase totalCollateralBase healthFactor } }"}'
```

### Response (200 OK)

```json
{
  "data": {
    "userMarketState": {
      "totalDebtBase": "90662.65761105",
      "totalCollateralBase": "150365.59817803",
      "healthFactor": "1.177547377492598468"
    }
  }
}
```

---

## Performance Notes

- **Latency:** Typically 200–500ms per request
- **Rate Limits:** No strict public rate limits; but don't spam (>1000 req/min flagged)
- **Caching:** Aave data updates on-chain every block (~12 seconds on Ethereum)
- **Recommendations:**
  - Check every 6 hours for stable positions
  - Check every 2–4 hours for leveraged positions
  - Cache results for 1–5 minutes if querying frequently

---

## Future Enhancements

Aave GraphQL API support for:
- eMode status and LTV
- Isolated collateral info
- Flash loan eligibility
- Interest rate mode details
- Cooldown periods on collateral

Check Aave docs for latest schema: https://aave.com/docs

<!-- Changed by Cheezer AI, 2026-12-29: repaired after a test run and corrected by hand -->
