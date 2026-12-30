import {
  fetchTopBankrTraders,
  searchBankrTraders,
} from "../lib/bankr-leaderboard";
import { fetchDiscoverTokens } from "../lib/bankr-discover";

async function main() {
  console.log("=== Test 1: trader/thatdudeboz logic ===");
  const cleanHandle = "thatdudeboz";
  const [topData, searchHits] = await Promise.all([
    fetchTopBankrTraders("total", 10),
    searchBankrTraders(cleanHandle),
  ]);
  console.log("  top fetched:", topData.traders.length, "traders");
  console.log("  search hits:", searchHits.length);
  const ranked = topData.traders.find(
    (t) => t.handle.toLowerCase() === cleanHandle.toLowerCase(),
  );
  console.log(
    "  ranked match:",
    ranked
      ? `rank=${ranked.rank}, score=${ranked.score.toFixed(4)}, pnl_usd=${ranked.breakdown.pnl_usd.toFixed(2)}`
      : "none",
  );

  console.log("\n=== Test 2: conviction ranking (top 10) ===");
  const ranked2 = topData.traders
    .filter(
      (t) =>
        t.breakdown.staking_usd >= 100 &&
        t.breakdown.pnl_usd > 0 &&
        t.breakdown.pnl_usd <= 10_000_000,
    )
    .map((t) => ({
      rank_total: t.rank,
      handle: t.handle,
      pnl_usd: t.breakdown.pnl_usd,
      staking_usd: t.breakdown.staking_usd,
      conviction_ratio: t.breakdown.pnl_usd / t.breakdown.staking_usd,
    }))
    .filter((r) => r.conviction_ratio <= 1000)
    .sort((a, b) => b.conviction_ratio - a.conviction_ratio)
    .slice(0, 10);
  ranked2.forEach((r, i) =>
    console.log(
      `    ${i + 1}. @${r.handle} (rank ${r.rank_total}) ratio=${r.conviction_ratio.toFixed(2)} pnl=$${r.pnl_usd.toFixed(0)} stake=$${r.staking_usd.toFixed(0)}`,
    ),
  );

  console.log("\n=== Test 3: smart money token of day ===");
  const { tokens } = await fetchDiscoverTokens();
  console.log("  /discover tokens:", tokens.length);
  const handleMap = new Map<
    string,
    { handle: string; rank: number; score: number; x_id: string }
  >();
  for (const t of topData.traders) {
    handleMap.set(t.handle.toLowerCase(), {
      handle: t.handle,
      rank: t.rank,
      score: t.score,
      x_id: t.x_id,
    });
  }
  const matches = tokens
    .filter((t) => t.vol_24h_usd > 0)
    .map((t) => {
      const dep = t.deployer_x_handle?.toLowerCase();
      const fee = t.fee_recipient_x_handle?.toLowerCase();
      const depHit = dep ? handleMap.get(dep) : undefined;
      const feeHit = fee ? handleMap.get(fee) : undefined;
      if (!depHit && !feeHit) return null;
      const best =
        depHit && feeHit
          ? depHit.rank <= feeHit.rank
            ? { hit: depHit, role: "deployer" as const }
            : { hit: feeHit, role: "fee_recipient" as const }
          : depHit
            ? { hit: depHit, role: "deployer" as const }
            : { hit: feeHit!, role: "fee_recipient" as const };
      return { token: t, ...best };
    })
    .filter(
      (
        x,
      ): x is {
        token: (typeof tokens)[number];
        hit: { handle: string; rank: number; score: number; x_id: string };
        role: "deployer" | "fee_recipient";
      } => x !== null,
    )
    .sort((a, b) => b.token.vol_24h_usd - a.token.vol_24h_usd);
  console.log("  smart-money matches:", matches.length);
  matches.slice(0, 5).forEach((m, i) =>
    console.log(
      `    ${i + 1}. ${m.token.symbol} vol_24h=$${m.token.vol_24h_usd.toFixed(0)} via @${m.hit.handle} (rank ${m.hit.rank}, ${m.role})`,
    ),
  );
  if (matches.length === 0) {
    const fb = tokens
      .filter((t) => t.vol_24h_usd > 0)
      .sort((a, b) => b.vol_24h_usd - a.vol_24h_usd)[0];
    console.log(
      `  fallback (highest vol_24h overall): ${fb?.symbol} vol_24h=$${fb?.vol_24h_usd.toFixed(0)}`,
    );
  }
}

main().catch((e) => {
  console.error("ERR:", e);
  process.exit(1);
});
