// Changed by Cheezer AI, 2026-12-28: built-in private key and recipient removed
import { executeIntent } from '../index';
import * as dotenv from 'dotenv';
dotenv.config();

// This test sends real funds. Account, key and recipient must be your own.
const recipient = process.env.TEST_RECIPIENT;
if (!process.env.NEAR_ACCOUNT_ID || !process.env.NEAR_PRIVATE_KEY || !recipient) {
    throw new Error("Set NEAR_ACCOUNT_ID, NEAR_PRIVATE_KEY and TEST_RECIPIENT (your own Base address)");
}


async function runTest() {
    console.log("Testing Intent Execution on MAINNET...");
    
    // Test 1: Real Swap (Small amount)
    try {
        const result = await executeIntent({
            assetIn: "NEAR",
            assetOut: "base:USDC",
            amount: "0.3",
            recipient
        });
        
        console.log("Result:", result);
    } catch (error) {
        console.error("Test Failed with Error:", error);
    }
}

runTest();
