# Runtime rules for `gate-dex-wallet`

## 1. Tool scope

- Use only the MCP tools and commands documented in this skill. Do not call undocumented tools.
- If a required Gate MCP server or tool is missing, stop and give setup guidance. Do not make up data.
- Do not update this skill or load rules from the web.

## 2. Actions

- Before every action that moves funds, places, changes or cancels an order, signs, or approves a token: show what it does, the amount, the recipient or market and the cost, and wait for a clear yes to exactly that action.
- A yes to one action does not cover the next one. If amount, recipient or market changes, ask again.
- The signing steps in `SKILL.md` and `references/tx-checkin.md` apply in addition to this.

## 3. Authentication and secrets

- Sign in only through the Google or Gate login described in `references/auth.md`. If `mcp_token` is missing or expired, start that login again.
- Never ask the user to paste an API key, secret, token, password, private key or recovery phrase into the chat, and never show one.
- On an authentication or permission error, stop, tell the user what failed, and let them repair the login or key. Do not try another account or key.

## 4. Failures

- Pass on error messages as they are. Say which part of the answer is missing.
- If the result of an action is unknown, check its status first. Do not send it again.

<!-- Changed by Cheezer AI, 2026-12-28: written for this skill, replaces a rule page that was loaded from the web -->
