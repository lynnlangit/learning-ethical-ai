# Ethical AI MCP Server

This directory contains the Model Context Protocol (MCP) server for the `learning-ethical-ai` repository. 
It exposes the repository's 2026 AI Ethics guidelines, healthcare checklists, and agentic safety frameworks as queryable resources, tools, and prompts for your AI assistant.

## Prerequisites

- [`uv`](https://docs.astral.sh/uv/getting-started/installation/) (recommended). `uv` reads the inline dependency block at the top of `server.py` and installs Python 3.11+, `fastmcp` 4.x, `mcp` 2.x and `httpx` for you.
- Or Python 3.11+ with `pip install -r requirements.txt`.

| Package | Pinned range | Notes |
|---|---|---|
| `fastmcp` | `>=4.2.10,<5` | Standalone FastMCP (not `mcp.server.fastmcp`) |
| `mcp` | `>=2.4.0,<3` | Official MCP Python SDK |
| `httpx` | `>=0.28` | Async fetches from GitHub |

## Quick Start (running locally)

```bash
cd 08-mcp-server

# 1. Run once in a terminal. The first run downloads dependencies,
#    which can take longer than Claude Desktop waits for a server to start.
uv run --script server.py      # Ctrl+C to stop once it starts without errors

# 2. (Optional) Test with the MCP Inspector
npx @modelcontextprotocol/inspector uv run --script server.py
```

> [!IMPORTANT]
> Use `uv run --script server.py`, not `uv run --with mcp python server.py`.
> The `--with mcp python ...` form starts a bare Python that ignores the inline
> dependency block, so `httpx` and `fastmcp` are missing and the server crashes
> on startup. Claude Desktop reports that crash as "can't connect".

## Adding to Claude Desktop (local, stdio)

**1. Find the absolute path to `uv`.** Claude Desktop does not load your shell `PATH`, so `"command": "uv"` often fails with "spawn uv ENOENT" / "can't connect".

```bash
which uv
# usually /Users/<you>/.local/bin/uv (installer) or /opt/homebrew/bin/uv (Homebrew)
```

**2. Find the absolute path to `server.py`.**

```bash
cd learning-ethical-ai/08-mcp-server && echo "$PWD/server.py"
```

**3. Edit `claude_desktop_config.json`** (Claude Desktop > Settings > Developer > Edit Config):

| OS | Config file |
|---|---|
| macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Windows | `%APPDATA%\Claude\claude_desktop_config.json` |

```json
{
  "mcpServers": {
    "ethical-ai": {
      "command": "/Users/<you>/.local/bin/uv",
      "args": [
        "run",
        "--script",
        "/Users/<you>/path/to/learning-ethical-ai/08-mcp-server/server.py"
      ]
    }
  }
}
```

Replace both paths with the output of steps 1 and 2. If the file already has an `mcpServers` block, add the `"ethical-ai"` entry inside it.

**4. Fully quit Claude Desktop (Cmd+Q, not just closing the window) and reopen it.** Then ask Claude to "run the ping tool from ethical-ai". It should answer `Pong! Clean connection received.`

## ☁️ Google Cloud Run Deployment (remote, Streamable HTTP)

When the `PORT` environment variable is set (Cloud Run sets it), `server.py` serves the **Streamable HTTP** transport at the **`/mcp`** path. There is no `/sse` endpoint; a URL ending in `/sse` returns 404.

```bash
gcloud run deploy ethical-ai-mcp --source . --region us-central1 --allow-unauthenticated
```

Endpoint:
```
https://ethical-ai-mcp-[YOUR_PROJECT_HASH].us-central1.run.app/mcp
```

### 🔌 Connecting Claude Desktop to Cloud Run

| Option | How |
|---|---|
| Custom connector (simplest) | Claude Desktop > Settings > Connectors > Add custom connector, and paste the `/mcp` URL above. The service must be publicly reachable. |
| Local stdio proxy | Add the config below. `fastmcp run <URL>` proxies the remote server to stdio for Claude Desktop. |

```json
{
  "mcpServers": {
    "learning-ethical-ai-remote": {
      "command": "/Users/<you>/.local/bin/uvx",
      "args": [
        "fastmcp@4.2.10",
        "run",
        "https://ethical-ai-mcp-[YOUR_PROJECT_HASH].us-central1.run.app/mcp"
      ]
    }
  }
}
```

## 🩺 Troubleshooting "can't connect"

| Symptom / log line | Cause | Fix |
|---|---|---|
| `spawn uv ENOENT` | Claude Desktop cannot find `uv` on its `PATH` | Use the absolute path from `which uv` |
| `ModuleNotFoundError: No module named 'httpx'` (or `fastmcp`) | Old `uv run --with mcp python server.py` config | Use `uv run --script /abs/path/server.py` |
| Server times out on first launch | Dependencies still downloading | Run `uv run --script server.py` once in a terminal first |
| `404` or "can't connect" to the remote server | URL ends in `/sse` | Use the `/mcp` URL |
| `Unexpected token` / JSON parse errors | Something printed to stdout | Log only to stderr (already configured in `server.py`) |
| Config changes ignored | Claude Desktop was not fully restarted | Quit with Cmd+Q and reopen |

Server logs on macOS:

```bash
tail -n 50 -f ~/Library/Logs/Claude/mcp-server-ethical-ai.log ~/Library/Logs/Claude/mcp.log
```

## Architecture

Our server operates on a stateless architecture, utilizing an in-memory cache and an async `httpx` client (`asyncio.gather`) to automatically fetch the most current guidelines directly from the GitHub repository:

```mermaid
flowchart TD
    %% Client Setups
    subgraph Local_Setup["💻 Local Execution"]
        ClaudeL["Claude Desktop<br>(Local Client)"]
        LocalServer["Local MCP Server<br>(uv run --script server.py)"]
        ClaudeL -- "stdio transport" --> LocalServer
    end
    
    subgraph Remote_Setup["☁️ Remote Execution"]
        ClaudeR["Claude Desktop<br>(Remote Client)"]
        FastMCPProxy["FastMCP CLI Proxy<br>(uvx fastmcp run)"]
        CloudServer["Ethical AI MCP Server<br>(GCP Cloud Run)"]
        ClaudeR -- "stdio transport" --> FastMCPProxy
        FastMCPProxy -- "Streamable HTTP at /mcp<br>(HTTPS)" --> CloudServer
    end

    %% Force Left-to-Right Side-by-Side Ordering
    ClaudeL ~~~ ClaudeR
    LocalServer ~~~ CloudServer
    
    %% Shared Server Logic
    subgraph Server_Internals["Shared Logic (server.py)"]
        direction TB
        Router{"Is Cache Valid?<br>(TTL < 5 min)"}
        Fetchers["Async HTTPX Client<br>(asyncio.gather)"]
        Parser["Content Parser & Searcher<br>(2000 char snippets)"]
        Timestamp["Central Time Formatter<br>(zoneinfo)"]
    end
    
    LocalServer --> Router
    CloudServer --> Router
    
    %% Cache & External Storage
    Cache[("In-Memory Cache<br>(5 min TTL)")]
    GitHub["GitHub Raw Content<br>(raw.githubusercontent.com)"]
    
    %% Internal Logic Workflows
    Router -- "No (Expired)" --> Fetchers
    Router -- "Yes (Valid)" --> Parser
    
    Fetchers -- "Parallel HTTPS GET<br>(Non-blocking)" --> GitHub
    GitHub -- "Raw Markdown Strings" --> Cache
    Fetchers -. "Store & Stamp" .-> Cache
    
    Cache -- "Load Content" --> Parser
    Parser --> Timestamp
    
    %% Serving Results (Dotted lines prevent layout cycles pulling roots downwards)
    Timestamp -. "Format Results<br>& Inject Metadata" .-> LocalServer
    Timestamp -. "Format Results<br>& Inject Metadata" .-> CloudServer
    
    CloudServer -. "Formatted Context<br>(Streamable HTTP)" .-> FastMCPProxy
    FastMCPProxy -. "stdio responses" .-> ClaudeR
    LocalServer -. "stdio responses" .-> ClaudeL

    %% Styling
    classDef client fill:#f9f,stroke:#333,stroke-width:2px;
    classDef server fill:#bbf,stroke:#333,stroke-width:2px;
    classDef external fill:#bfb,stroke:#333,stroke-width:2px;
    classDef cache fill:#fdd,stroke:#333,stroke-width:2px;
    classDef proxy fill:#fcf,stroke:#333,stroke-width:2px,stroke-dasharray: 5 5;
    classDef subgraphFrame fill:none,stroke:#666,stroke-width:2px,stroke-dasharray: 5 5;
    
    class Claude client
    class FastMCPProxy proxy
    class LocalServer,CloudServer,Server_Internals server
    class GitHub external
    class Cache cache
    class Local_Setup,Remote_Setup subgraphFrame
```

## Features

- **Resources**: Instantly loads `eu-ai-act-checklist.md`, `hipaa-ai-checklist.md`, and `mcp-security-threats.md` directly into the AI's context.
- **Tools**:
  - `search_guidelines`: Searches all markdown docs in the repo. Files whose name or title match rank first; the top 5 come with snippets and the rest are listed by name.
  - `get_learning_path`: Fetches role-specific advice.
  - `get_tool_configuration`: Digs up Python configurations for tools like `giskard`.
- **Prompts**: One-click actions to Audit Agent Security and Review Healthcare Compliance based on the repo's guidelines.
