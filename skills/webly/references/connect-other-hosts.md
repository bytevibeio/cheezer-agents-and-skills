Source: https://webly.ai/agent.md (the parts on other hosts and on API keys), copied 2026-12-28, license: Apache-2.0, publisher Webly.

# Connect Webly in other hosts

Webly is a remote, Streamable-HTTP MCP server at `https://api.webly.ai/v1/mcp`. Nothing has to be installed: the
URL goes into the host's own MCP settings under the name `webly`. Show the person the change and wait for a yes before
you edit their settings. Merge into an existing file, never overwrite it. A user-wide entry works in every folder; use
a project entry if the person wants Webly in one project only. Afterwards reload the MCP servers.

Browser sign-in (OAuth) is the default, and only the person can approve it. No token goes into these settings.

### Gemini CLI

Run this from the OS terminal, outside Gemini CLI's interactive conversation:

```bash
gemini mcp add --scope user --transport http webly https://api.webly.ai/v1/mcp
```

> **`--scope user` is required.** Gemini CLI otherwise defaults to project
> scope, which makes Webly disappear in another directory.

If Gemini CLI is already open, ask the human to run `/mcp reload`. If `webly`
still does not appear in `/mcp list`, restart Gemini CLI. Then ask them to run
`/mcp auth webly`, which performs the browser sign-in. When it succeeds,
verify with a real `list_websites` call.

### Cursor

Add to `~/.cursor/mcp.json` (**global — prefer this**) or, only if the human
explicitly wants Webly limited to one repo, `.cursor/mcp.json`:

```json
{ "mcpServers": { "webly": { "url": "https://api.webly.ai/v1/mcp" } } }
```

Cursor runs the full spec flow itself: it reads Webly's `401` +
protected-resource metadata, registers via Dynamic Client Registration, and
opens the browser sign-in. You don't paste a client id.

> **Cursor authorizes from a button, NOT from a tool call.** After you save the
> config, tell the human to open **Cursor Settings → Tools & MCP**, find the
> `webly` server, and click **Connect** (next to "Needs authentication"). *That*
> click opens the sign-in. Until then, `list_websites` just fails.
>
> **If clicking Connect does nothing** (a known bug in some Cursor 2.4.x
> builds), have them click the **"Needs authentication"** text instead, or copy
> the authorization URL from Cursor's **Output** panel. Cursor 2.5+ fixes it.
> **If no browser window appears at all**, go to [the API key section](#authorize-without-a-browser-api-key)
> — Cursor opens that window, not Webly, so there is nothing here to retry.

### VS Code / GitHub Copilot

Command palette → **MCP: Add Server** → **HTTP (remote)** → enter
`https://api.webly.ai/v1/mcp` and name it `webly`. First use opens browser OAuth.

### opencode

Add to `opencode.json`:

```json
{
  "mcp": { "webly": { "type": "remote", "url": "https://api.webly.ai/v1/mcp" } }
}
```

opencode authorizes automatically (DCR + browser OAuth) on first use. If it
doesn't prompt, run `opencode mcp auth webly`.

### Zed

Add to Zed `settings.json` — and **do not set an `Authorization` header**; the
absence of one is what triggers the standard MCP OAuth browser flow:

```json
{ "context_servers": { "webly": { "url": "https://api.webly.ai/v1/mcp" } } }
```

### Continue

Add to `.continue/config.yaml`:

```yaml
mcpServers:
  - name: webly
    type: streamable-http
    url: https://api.webly.ai/v1/mcp
```

### Windsurf

Add to `~/.codeium/windsurf/mcp_config.json` — the key is **`serverUrl`**, not
`url`:

```json
{ "mcpServers": { "webly": { "serverUrl": "https://api.webly.ai/v1/mcp" } } }
```

### Cline (no browser OAuth)

Cline does not support browser OAuth, so use an API key (last section):

```json
{
  "mcpServers": {
    "webly": {
      "type": "streamableHttp",
      "url": "https://api.webly.ai/v1/mcp",
      "headers": { "Authorization": "Bearer wb_your_key" }
    }
  }
}
```

With a valid key in place, check the connection with a `list_websites` call.

### Apps with a connector screen

Chat and mobile apps add remote MCP servers in their own settings, and the
human does it, not you. Tell them, in this order:

1. Open the app's connectors (or integrations, or custom connector) screen and
   add a custom connector with the URL `https://api.webly.ai/v1/mcp`.
2. When the app asks, sign in to Webly and click **Allow** (keep **All my
   workspaces** and `webly:admin` if you'll create sites). This is OAuth inside
   the app; nothing runs on a loopback port.
3. If the app has no sign-in step and only takes an API key or token, use
   **the API key section** and have them paste the key into the app's secure credentials
   field, never the chat.

### Any other MCP agent

Register the remote Streamable-HTTP server `https://api.webly.ai/v1/mcp`
however your host adds remote servers. The first tool call returns a `401` that
starts the OAuth browser flow. If your host can't do browser OAuth,
use **the API key section**.

## Authorize without a browser (API key)

**Use this when** there is no browser on this machine (a
server, container, CI, remote shell), the human is not at this machine, the host
has no browser OAuth (Cline), or the editor's own sign-in window never opened.
The browser sign-in's loopback callback lands on a port on THIS box; an API key does not
depend on that, or on the editor.

Webly keys come from a human's signed-in dashboard. The quickest way: ask them
to open **Connect agent** and paste its prompt here. Open the
`https://api.webly.ai/connect/<code>?agent=…&can=secrets` link in it: the answer
contains your key, **once** (the code is single-use and lasts 10 minutes). Save
it in your secure credentials straight away. If the answer says the code
expired, give the human its renew link and open yours again after they tap it.
The key expires in 30 days and is scoped to the site the dialog was opened on,
or workspace admin otherwise; they can revoke it from that window. Or ask the
human to:

1. Open **https://app.webly.ai/keys** and sign in.
2. Create a key. Give it the **narrowest access that fits the task**:
   - `full_editor` scoped to one website for building or updating that site;
   - `content_editor` for content-only work (posts, CMS items, assets);
   - organization-scoped `admin` only when the agent must create or delete
     websites or manage keys.
3. Copy the secret. It starts with `wb_` and **is shown exactly once** — a lost
   key is rotated, not recovered.

Put it in the host's MCP entry as a Bearer header (this is the same shape every
host above uses, with `headers` added):

```json
{
  "mcpServers": {
    "webly": {
      "type": "http",
      "url": "https://api.webly.ai/v1/mcp",
      "headers": { "Authorization": "Bearer wb_your_key" }
    }
  }
}
```

Then reload the MCP servers and check with a `list_websites` call.

**Apps with a secure credentials store** (Muse's "Add custom connector" card,
connector settings in other apps): have the human paste the key there, not in
the chat, with the server URL above and Bearer auth. If the key did pass through
the chat, tell them to rotate it on the keys page once it's stored. API keys
can't claim anonymous sites; for that, give the human the link from
`webly claim-link` (no `--open`) to open on their phone.

That file now holds a live credential: it is a secret, not config. Keep it out
of version control, never print it back to the user, and never commit it. If it
leaks, the human rotates or revokes it on the same dashboard page — rotation
invalidates the old secret instantly. A key follows the person who created it or last
rotated it. If they leave the workspace, it stops working. A lower role
limits the key too. Disconnecting an app revokes keys still attributed to
that grant. Older keys with unknown issuers may stay active after their creator leaves. Review these keys and keys rotated through
another connection separately.

<!-- Changed by Cheezer AI, 2026-12-28: parts taken from the page, phase numbers, install and development commands taken out -->
