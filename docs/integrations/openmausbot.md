# OpenMausBot integration

OpenMausBot is an open-source (Apache-2.0), local-first chat app for running a team of AI
agents. Each bot runs on the `codex` or `claude` CLI already installed on your machine, using
your existing logins.

- Repository: https://github.com/milind-soni/OpenMausBot (maintainer: Milind Soni)
- Pinned release: **v0.1.205** (tag commit `18c43af`, 12 Dec 2026 UTC; npm `openmausbot@0.1.205`)
- Requires **Node.js 24 or newer**

## How it is wired into this repo

`.mcp.json` registers OpenMausBot's stdio MCP server for Claude Code:

```json
{ "mcpServers": { "openmausbot": { "command": "openmausbot", "args": ["mcp"], "env": { "OMB_PORT": "8799" } } } }
```

This lets Claude Code, working in this repo, coordinate your OpenMausBot team: list bots and
channels, read and search transcripts, send work to a bot, wait for it, interrupt it, and switch
models. By upstream design the MCP server **cannot** approve requests, grant permissions, delete
data, change credentials or control computers/VMs; those stay in the app
(upstream `docs/mcp-server.md`).

It only works while an OpenMausBot server is running on port 8799 on the same machine, and
Claude Code asks you to approve the project MCP server the first time. Without a running
server, the entry simply shows as not connected.

## Install on your own machine with Codex as the engine (local only)

Setup is an interactive wizard, so run these in your own terminal:

```bash
npm install -g openmausbot@0.1.205
```

```bash
openmausbot setup
```

In the wizard choose **ChatGPT/Codex**, which reuses your existing Codex CLI sign-in (it asks
before installing a missing CLI), pick a model, then choose **Skip for now** at phone access.

```bash
openmausbot --local
```

`--local` ignores any saved remote access for that launch. With no `--tunnel`, `--tailscale`,
`--public-url` or `--lan` flag, the server listens on loopback only.

To use it from a source checkout in Codex instead:

```bash
git clone --branch v0.1.205 https://github.com/milind-soni/OpenMausBot.git
```

## Security notes

- **Keep phone access off** unless you want it. The managed option opens a public Cloudflare
  endpoint; the pairing page stays publicly reachable (upstream `docs/cli-onboarding.md`).
- **API keys are stored in plaintext** in the data directory's `config.json` (mode `0600`).
  Native Codex and Claude sign-ins stay with their own CLIs.
- The npm package bundles native and agent SDKs (`@anthropic-ai/claude-agent-sdk`,
  `@cursor/sdk`, `@1password/sdk`, `@duckdb/node-api`, `@resvg/resvg-js`), about 69 MB unpacked.
- Bots run real agents with tools on your machine; review approval levels
  (upstream `docs/approval-levels.md`) before giving them broad tasks.

## Verification done (cloud container, 13 Dec 2026)

- Installed `openmausbot@0.1.205` under Node 24.24.0 with install scripts disabled;
  `openmausbot --version` printed `0.1.205`.
- Ran `openmausbot serve --port 8799 --no-pair`: the app answered HTTP 200 and listened on
  `127.0.0.1:8799` only.
- Ran `openmausbot mcp`: server `openmausbot-mcp` 1.1.0 exposed 20 tools;
  `get_system_health` returned `connected` and `list_bots` returned the default bot.
- **Not verified:** Codex as the engine (no Codex sign-in in the container) and a full agent
  reply (no chat message was sent).
