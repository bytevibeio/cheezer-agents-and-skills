#!/usr/bin/env node
// Changed by Cheezer AI, 2026-12-28: removed a passphrase prompt that had no effect; says that the key is plain text
/**
 * x402 Wallet Generator
 * Creates a new EVM wallet and saves it as plain text (owner-only rights) to ~/.x402/wallet.json
 */
import { ethers } from "ethers";
import { writeFileSync, existsSync, mkdirSync } from "fs";
import { join } from "path";
import { homedir } from "os";

const WALLET_DIR = join(homedir(), ".x402");
const WALLET_FILE = join(WALLET_DIR, "wallet.json");

async function main() {
  if (existsSync(WALLET_FILE)) {
    console.error("⚠️  Wallet already exists at", WALLET_FILE);
    console.error("   Delete it first if you want to generate a new one.");
    process.exit(1);
  }

  // Generate random wallet
  const wallet = ethers.Wallet.createRandom();

  console.error("🔑 New wallet generated!");
  console.error("");
  console.error("   Address: ", wallet.address);
  console.error("   Network:  Base (Ethereum L2)");
  console.error("");

  // Save wallet
  const walletData = {
    address: wallet.address,
    privateKey: wallet.privateKey,
    network: "eip155:8453", // Base mainnet
    createdAt: new Date().toISOString(),
    note: "x402 agent payment wallet. DO NOT SHARE private key."
  };

  // Ensure directory exists
  mkdirSync(WALLET_DIR, { recursive: true, mode: 0o700 });

  // Stored as plain text; only the file rights protect it
  writeFileSync(WALLET_FILE, JSON.stringify(walletData, null, 2), { mode: 0o600 });

  console.error("💾 Wallet saved to", WALLET_FILE);
  console.error("");
  console.error("⚠️  The private key is stored as PLAIN TEXT. Keep only small amounts in this wallet.");
  console.error("⚠️  IMPORTANT: Back up your wallet! If lost, funds are gone forever.");
  console.error("⚠️  NEVER share your private key with anyone.");
  console.error("");
  console.error("📬 Fund this address with USDC on Base network:");
  console.error("   ", wallet.address);

  // Output address to stdout (for scripting)
  console.log(wallet.address);
}

main().catch(console.error);
