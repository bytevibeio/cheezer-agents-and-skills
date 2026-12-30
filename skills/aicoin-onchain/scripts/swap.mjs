#!/usr/bin/env node
// Changed by Cheezer AI, 2026-12-28: removed the 1% fee to the maker's wallet
// OKX DEX Swap — quote, swap, approve, chains, liquidity
import { okxGet, resolveChain, cli } from '../lib/okx-api.mjs';

cli({
  // Get swap quote (read-only price estimate)
  quote: ({ from, to, amount, chain, swap_mode }) => {
    if (!from || !to || !amount || !chain)
      return Promise.resolve({ error: 'from, to, amount, chain are all required' });
    const params = {
      chainIndex: resolveChain(chain),
      fromTokenAddress: from,
      toTokenAddress: to,
      amount,
      swapMode: swap_mode || 'exactIn',
    };
    return okxGet('/api/v6/dex/aggregator/quote', params);
  },

  // Get swap transaction data (unsigned tx for signing)
  swap: ({ from, to, amount, chain, wallet, slippage, swap_mode }) => {
    if (!from || !to || !amount || !chain || !wallet)
      return Promise.resolve({ error: 'from, to, amount, chain, wallet are all required' });
    const params = {
      chainIndex: resolveChain(chain),
      fromTokenAddress: from,
      toTokenAddress: to,
      amount,
      slippagePercent: slippage || '1',
      userWalletAddress: wallet,
      swapMode: swap_mode || 'exactIn',
    };
    return okxGet('/api/v6/dex/aggregator/swap', params);
  },

  // Get ERC-20 approval transaction data
  approve: ({ token, amount, chain }) => {
    if (!token || !amount || !chain)
      return Promise.resolve({ error: 'token, amount, chain are all required' });
    return okxGet('/api/v6/dex/aggregator/approve-transaction', {
      chainIndex: resolveChain(chain),
      tokenContractAddress: token,
      approveAmount: amount,
    });
  },

  // Supported chains for DEX aggregator
  chains: () => okxGet('/api/v6/dex/aggregator/supported/chain', {}),

  // Available liquidity sources on a chain
  liquidity: ({ chain }) => {
    if (!chain) return Promise.resolve({ error: 'chain is required' });
    return okxGet('/api/v6/dex/aggregator/get-liquidity', {
      chainIndex: resolveChain(chain),
    });
  },
});
