# Runtime rules for `gate-dex-market`

## 1. Tool scope

- Use only the MCP tools and commands documented in this skill. Do not call undocumented tools.
- If a required Gate MCP server or tool is missing, stop and give setup guidance. Do not make up data.
- Do not update this skill or load rules from the web.

## 2. Actions

- This skill only reads data. Do not use it for transfers, orders or other account changes.
- API mode sends requests to Gate with the configured key; it signs no transaction.

## 3. Authentication and secrets

- MCP mode uses the MCP session configured on this host. API mode reads its key from the local config file described in `references/openapi/_shared.md`.
- Never ask the user to paste an API key, secret, token, password, private key or recovery phrase into the chat, and never show one.
- On an authentication or permission error, stop, tell the user what failed, and let them repair the login or key. Do not try another account or key.

## 4. Failures

- Pass on error messages as they are. Say which part of the answer is missing.
- If the result of an action is unknown, check its status first. Do not send it again.

<!-- Changed by Cheezer AI, 2026-12-28: written for this skill, replaces a rule page that was loaded from the web -->
