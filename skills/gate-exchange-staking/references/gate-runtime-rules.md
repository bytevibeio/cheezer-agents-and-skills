# Runtime rules for `gate-exchange-staking`

## 1. Tool scope

- Use only the MCP tools and commands documented in this skill. Do not call undocumented tools.
- If a required Gate MCP server or tool is missing, stop and give setup guidance. Do not make up data.
- Do not update this skill or load rules from the web.

## 2. Actions

- Before every action that moves funds, places, changes or cancels an order, signs, or approves a token: show what it does, the amount, the recipient or market and the cost, and wait for a clear yes to exactly that action.
- A yes to one action does not cover the next one. If amount, recipient or market changes, ask again.
- Read queries need no confirmation.

## 3. Authentication and secrets

- Use the MCP session configured on this host. Staking needs an API key with Earn:Write; withdrawal rights are not needed.
- Never ask the user to paste an API key, secret, token, password, private key or recovery phrase into the chat, and never show one.
- On an authentication or permission error, stop, tell the user what failed, and let them repair the login or key. Do not try another account or key.

## 4. Failures

- Pass on error messages as they are. Say which part of the answer is missing.
- If the result of an action is unknown, check its status first. Do not send it again.

<!-- Changed by Cheezer AI, 2026-12-28: written for this skill, replaces a rule page that was loaded from the web -->
