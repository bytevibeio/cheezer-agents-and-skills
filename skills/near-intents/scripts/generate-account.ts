// Changed by Cheezer AI, 2026-12-28: one key pair for account and key, private key is not printed and goes to .env
import * as fs from 'fs';
import * as path from 'path';
import * as bs58 from 'bs58';
import * as nacl from 'tweetnacl';

// Generate one key pair; account ID and private key must belong together
const { secretKey, publicKey: publicKeyBytes } = nacl.sign.keyPair();

// The ID of an implicit account is the public key in lowercase hex
const accountId = Buffer.from(publicKeyBytes).toString('hex');
const privateKey = `ed25519:${bs58.encode(secretKey)}`;
const publicKey = `ed25519:${bs58.encode(publicKeyBytes)}`;

// Save to .env with owner-only rights; 'wx' stops instead of overwriting an existing file
const outputPath = path.join(__dirname, '..', '.env');
fs.writeFileSync(outputPath, `# NEAR Account Configuration for NEAR Intents Skill\nNEAR_ACCOUNT_ID=${accountId}\nNEAR_PRIVATE_KEY=${privateKey}\nNEAR_RPC_URL=https://rpc.mainnet.fastnear.com\nNEAR_NETWORK_ID=mainnet\n`, { mode: 0o600, flag: 'wx' });

console.log('=== Generated NEAR Account ===');
console.log('Account ID (Implicit):', accountId);
console.log('Public Key:', publicKey);
console.log('');
console.log('IMPORTANT:');
console.log('1. Back up the .env file securely - its private key gives full access to the account');
console.log('2. Fund the account at:', accountId);
console.log('3. Once funded, you can use this account for NEAR Intents operations');

console.log('');
console.log(`Configuration saved to: ${outputPath}`);
