---
topic_research:
  source: "growth"
  new_market: true
  scores: {"demand": 4, "ai_fit": 5, "gap": 4, "timely": 5}
  evidence:
    - "https://github.com/forcedotcom/mcp/issues/46"
    - "Google autocomplete (29 Nov 2026): salesforce mcp server; salesforce mcp server github; salesforce mcp vs api; salesforce development claude code plugin"
layout: blog-post
sfx_blog: true
featured: false
title: "Salesforce DX MCP Server End of Life: What to Use Instead"
seo_title: "Salesforce DX MCP Server EOL (2 Nov 2026): What to Use"
description: "The Salesforce DX MCP server (@salesforce/mcp) reached end of life on 2 Nov 2026. Learn why it still works if pinned and how to move to sf-skills."
date: 2026-11-29 01:30:00 +0530
last_modified_at: 2026-11-29 01:30:00 +0530
tested_on: "khemjiorgs (SFX test org, Salesforce Developer Edition), 29 Nov 2026: @salesforce/mcp 0.30.15 started over stdio, 4 tools listed, run_soql_query returned 3 records (API v68.0)"
permalink: /blog/salesforce-dx-mcp-server-end-of-life/
primary_category: "Salesforce + AI Tools"
series: "Salesforce MCP"
categories:
  - salesforce-ai
tags:
  - Salesforce MCP
  - Salesforce DX
  - sf-skills
  - Claude Code
  - Salesforce CLI
  - Agentforce Vibes
reading_time: "8 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/salesforce-dx-mcp-server-end-of-life.jpg
image_alt: "Terminal showing the @salesforce/mcp deprecation warning and migration path to forcedotcom/sf-skills"
proficiency: "Intermediate"
answer: "The Salesforce DX MCP server (@salesforce/mcp) reached end of life on 2 Nov 2026: no more fixes or releases. Setups pinned to 0.30.15 still work; we tested it on 29 Nov 2026. Salesforce now ships this tooling as skills in forcedotcom/sf-skills, and Claude Code users install the salesforce-development plugin."
faq:
  - q: "Why does npm show a deprecation warning for @salesforce/mcp?"
    a: "GitHub issue forcedotcom/mcp #46 announced that the Salesforce DX local MCP server reached end of life on 2 Nov 2026. No new releases ship after that date, and both forcedotcom/mcp and salesforcecli/mcp will be archived as read-only repositories."
  - q: "Does @salesforce/mcp 0.30.15 still work after 2 Nov 2026?"
    a: "Yes, the npm package remains installable, so existing setups pinned to 0.30.15 keep running locally. On 29 Nov 2026, we verified 0.30.15 over stdio against a Developer Edition org, where it listed 4 tools and executed a SOQL query using REST API v68.0."
  - q: "What replaces the Salesforce DX MCP server?"
    a: "Salesforce now delivers developer tooling as skills at github.com/forcedotcom/sf-skills. Claude Code users should install the salesforce-development plugin, while Cursor, OpenCode, and Codex users can install standalone skills with npx skills add forcedotcom/sf-skills."
  - q: "Does the Salesforce Development Claude Code plugin still include MCP servers?"
    a: "Yes, the plugin still includes MCP servers such as salesforce-metadata-experts and salesforce-metadata-grounding alongside skills, agents, and deploy hooks. It also includes an off-by-default skill for the Salesforce-hosted Headless 360 MCP server."
  - q: "When should I use Salesforce MCP or skills instead of the REST API?"
    a: "Use the sf-skills plugin or standalone skills when an AI coding client needs Salesforce CLI auth, metadata context, and deploy-safety hooks. Use the Salesforce REST API directly when your own scripts or applications need direct HTTP calls without an AI client in the loop."
extra_css:
  - /assets/css/blog.css
toc:
  - id: what-happened
    label: "What happened to the Salesforce DX MCP Server?"
  - id: still-works
    label: "Does my current MCP setup still work?"
  - id: replacement
    label: "What should I use instead?"
  - id: migrate
    label: "How do I move from the MCP server to the Claude Code plugin?"
  - id: pin
    label: "How do I keep the old server running safely until I migrate?"
  - id: compare
    label: "MCP server vs skills vs REST API: which one when?"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

```text
npm warn deprecated @salesforce/mcp@0.30.15: The Salesforce DX MCP Server has been deprecated. https://github.com/forcedotcom/mcp/issues/46
```

If you set up `@salesforce/mcp` in Claude Code, Cursor, or VS Code, you now see this notice because the Salesforce DX local MCP server reached end of life on 2 Nov 2026. Existing setups pinned to `0.30.15` still work today, while Salesforce now ships its developer tooling as skills and plugins at `github.com/forcedotcom/sf-skills`.

## What happened to the Salesforce DX MCP Server?
{: #what-happened}

[GitHub issue `forcedotcom/mcp` #46](https://github.com/forcedotcom/mcp/issues/46), opened on 5 Oct 2026 and titled "End of Life: November 2nd, 2026", says that the Salesforce DX local MCP server (`@salesforce/mcp`) reaches end of life on 2 Nov 2026.

After 2 Nov 2026, `@salesforce/mcp` is no longer maintained or supported. No further releases will ship. Both `forcedotcom/mcp` and `salesforcecli/mcp` will be archived as read-only repositories.

If you run `npm install` or `npx @salesforce/mcp`, npm now prints the deprecation warning pointing directly to issue #46. That warning does not delete the package or block execution. The npm package stays installable so existing setups do not break immediately.

In the same issue, Salesforce summarized the shift in one line: `"Salesforce tooling is now delivered as skills"`. The public home for that tooling is [github.com/forcedotcom/sf-skills](https://github.com/forcedotcom/sf-skills).

## Does my current MCP setup still work?
{: #still-works}

Yes. Existing configurations and setups pinned to `@salesforce/mcp@0.30.15` keep working because the deprecated package remains on npm.

To confirm how `0.30.15` behaves after the 2 Nov 2026 end-of-life date, we tested it on 29 Nov 2026 against `khemjiorgs`, our SFX test org on Salesforce Developer Edition, using Node and Salesforce CLI on macOS.

We launched the server over stdio from a minimal MCP client with this command:

```bash
npx -y @salesforce/mcp@0.30.15 --orgs khemjiorgs --toolsets data,orgs --no-telemetry
```

Two details stand out from that run. First, the server started and answered requests from a folder that did not contain an `sfdx-project.json` file. Second, all three standard MCP lifecycle steps completed without errors:

1. **`initialize`**: The server returned `serverInfo` as `{"name":"sf-mcp-server","version":"0.30.15"}`.
2. **`tools/list`**: Scoping `--toolsets` to `data,orgs` exposed 4 tools: `get_username`, `resume_tool_operation`, `run_soql_query`, and `list_all_orgs`.
3. **`tools/call`**: We called `run_soql_query` with arguments `{query, usernameOrAlias, directory}` and the SOQL string `SELECT Id, Name FROM Account ORDER BY CreatedDate DESC LIMIT 3`.

The call returned `isError` as `false` and text beginning with `"SOQL query results:"` followed by JSON. The record URLs pointed at `/services/data/v68.0/`. Here is the shape, with placeholder names and IDs and the `attributes` blocks left out:

```json
{
  "records": [
    { "Id": "001000000000001AAA", "Name": "Placeholder Account One" },
    { "Id": "001000000000002AAA", "Name": "Placeholder Account Two" },
    { "Id": "001000000000003AAA", "Name": "Placeholder Account Three" }
  ],
  "totalSize": 3,
  "done": true
}
```

The CLI help output for `0.30.15` shows the supported startup flags for `sf-mcp-server`:

```text
sf-mcp-server -o <value>... [--toolsets all|core|data|orgs|metadata|testing|users|mobile|mobile-core|aura-experts|lwc-experts|devops|code-analysis|scale-products|enrichment|experts-validation|other... | -d] [--tools <value>...] [--version] [--no-telemetry] [--debug] [--allow-non-ga-tools]
```

In that interface, `-o` (`--orgs`) is required and defines `"Org usernames to allow access to"`. You can load specific toolsets, pass `-d` (`--dynamic-tools`), filter with `--tools`, disable telemetry with `--no-telemetry`, enable `--debug`, or opt into `--allow-non-ga-tools` for tools not yet GA.

Even though `0.30.15` still executes queries cleanly today, leaving it unpinned or relying on it long term carries clear risks:

- **No bug fixes or patches**: After 2 Nov 2026, regressions or security issues in `0.30.15` will not be fixed.
- **Archived repositories**: Both `forcedotcom/mcp` and `salesforcecli/mcp` become read-only, so upstream support stops completely.
- **CLI drift over time**: Future updates to Salesforce CLI (`sf`) or org API behavior are not tested against an unmaintained MCP server.

If you need more time before migrating, pin `@salesforce/mcp@0.30.15` explicitly in your client config instead of using `@latest`. Pinning ensures your editor launches the exact known build every time.

## What should I use instead?
{: #replacement}

Your replacement depends on the AI coding client you use. According to the [Salesforce Development plugin README](https://github.com/forcedotcom/sf-skills/blob/main/plugins/builder/salesforce-development/README.md) in `forcedotcom/sf-skills`, here is the path for each tool:

| Your tool | What to use | Support notes |
| :--- | :--- | :--- |
| Claude Code | `salesforce-development` plugin | Install via `@claude-plugins-official` or `forcedotcom/sf-skills` |
| Codex | `salesforce-development` plugin (beta) or standalone skills | Beta plugin requires Codex CLI `0.145.0` or later |
| Cursor, OpenCode, and other editors | Standalone skills via `npx skills add forcedotcom/sf-skills` | A few plugin-only skills are left out |
| Agentforce Vibes | Built-in skills | Auto-installed and auto-updated |

The plugin does not drop MCP. It packages several pieces together:

- **Bundled MCP servers**: It includes servers such as `salesforce-metadata-experts` and `salesforce-metadata-grounding`.
- **Developer skills**: It provides skills for Apex generate/test/run, SOQL queries, Flow generation, metadata deploy and retrieve, and permission sets.
- **Agents and hooks**: It ships task agents plus hooks for a production deploy-safety gate and Apex pre-deploy diagnostics.
- **Hosted MCP skill**: It includes a skill for the Salesforce-hosted `"Headless 360 MCP server"` (discover, describe, dispatch), which stays off by default.

Keep one important stability detail in mind. The `forcedotcom/sf-skills` README warns that skills and plugins may be renamed or removed between releases. Treat the repo as active developer tooling rather than a frozen GA API.

## How do I move from the MCP server to the Claude Code plugin?
{: #migrate}

Follow these steps to retire your old `salesforce-dx` MCP entry and install the `salesforce-development` plugin in Claude Code.

1. **Check the prerequisites.**
   Confirm your machine meets the requirements listed in the official plugin README:
   - Claude Code `2.1.222` or later
   - Node.js LTS (bundled language servers run under `node`)
   - Salesforce CLI (`sf`), because the MCP host and deploy hooks shell out to `sf`
   - Python `3.8+` (used by plugin hooks)

2. **Authorize your Salesforce org with Salesforce CLI.**
   Log in and set a default alias if you have not already done so:

   ```bash
   sf org login web --alias my-org --set-default
   ```

3. **Remove the old `salesforce-dx` MCP entry from your client config.**
   Open `.mcp.json`, your project MCP settings, or `claude_desktop_config.json`, and remove the legacy `salesforce-dx` (or `@salesforce/mcp`) entry. Clearing the old server prevents duplicate tools and stops the npm deprecation noise.

4. **Install the `salesforce-development` plugin in Claude Code.**
   To install from the pre-registered official marketplace, run:

   ```text
   /plugin install salesforce-development@claude-plugins-official
   ```

   If you want the latest Salesforce release directly from `forcedotcom/sf-skills`, add the marketplace first and install from `@salesforce`:

   ```text
   /plugin marketplace add forcedotcom/sf-skills
   /plugin install salesforce-development@salesforce
   ```

   Keep only one copy enabled. If you switch between `@claude-plugins-official` and `@salesforce`, disable or remove the other copy.

5. **Verify the plugin setup.**
   Run the optional setup check and confirm plugin health with these commands:

   ```text
   /salesforce-development:setup
   /salesforce-development:status
   ```

If you use Cursor, OpenCode, or another client outside Claude Code and Codex beta, skip step 4 and run `npx skills add forcedotcom/sf-skills` instead. That installs the standalone skills. A few plugin-only skills are left out.

## How do I keep the old server running safely until I migrate?
{: #pin}

If your team relies on a client workflow that is not ready to move right away, you can keep `@salesforce/mcp@0.30.15` running temporarily. The key is pinning the version and locking down org and toolset scope.

Use a configuration block like this in `.mcp.json` or `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "salesforce-dx": {
      "command": "npx",
      "args": [
        "-y",
        "@salesforce/mcp@0.30.15",
        "--orgs",
        "my-org",
        "--toolsets",
        "data,orgs",
        "--no-telemetry"
      ]
    }
  }
}
```

Follow three guardrails when keeping `0.30.15` active:

- **Pin `@0.30.15` instead of `@latest`**: Never leave an unpinned tag in a shared project `.mcp.json`.
- **Pass your authorized org alias to `--orgs`**: The `--orgs` (`-o`) flag is required and accepts the alias or username you authorized with `sf org login web`. Scoping to a non-production alias such as `my-org` limits where queries can run.
- **Request the least toolsets needed**: Use `--toolsets data,orgs` (or only the specific toolset your task requires) rather than `--toolsets all`. Keep `--allow-non-ga-tools` off unless you explicitly need non-GA tools, and keep `--no-telemetry` enabled if you want local-only runs.

## MCP server vs skills vs REST API: which one when?
{: #compare}

MCP does not replace the Salesforce REST API. They sit at different layers. In our test, the records `@salesforce/mcp` returned carried REST API (`/services/data/v68.0/`) URLs, using the org you authorised with `sf`.

| Option | How it works | Best fit | Main constraint |
| :--- | :--- | :--- | :--- |
| `@salesforce/mcp` (`0.30.15`) | Local stdio MCP server wrapping `sf` auth and org tools | Temporary continuity for existing pinned MCP configs | EOL on 2 Nov 2026; no patches; repo archived |
| `sf-skills` / `salesforce-development` | Skills, agents, hooks, and bundled metadata MCP servers calling `sf` | Active AI coding in Claude Code, Codex (beta), Cursor, or Agentforce Vibes | Skills and plugins can be renamed or removed between releases |
| Salesforce REST API | Direct HTTP calls to Salesforce org endpoints | Backend apps, CI scripts, and automation without an AI host | Your code handles auth, requests, and errors directly |

Use `sf-skills` or the Claude Code plugin when an AI assistant is helping you write Apex, build Flows, run SOQL, or check pre-deploy diagnostics. Use the Salesforce REST API directly whenever you are building deterministic integrations or scripts outside an AI editor. Keep `@salesforce/mcp@0.30.15` only as a pinned bridge while migrating existing setups.

## Official sources
{: #official-sources}

Sources checked 29 Nov 2026.

- [GitHub issue `forcedotcom/mcp` #46: End of Life: November 2nd, 2026](https://github.com/forcedotcom/mcp/issues/46)
- [npm package `@salesforce/mcp`](https://www.npmjs.com/package/@salesforce/mcp)
- [`forcedotcom/sf-skills` GitHub repository](https://github.com/forcedotcom/sf-skills)
- [Salesforce Development plugin README](https://github.com/forcedotcom/sf-skills/blob/main/plugins/builder/salesforce-development/README.md)
- [Claude Code plugins documentation](https://code.claude.com/docs/en/plugins)

## Solution kit
{: #solution-kit}

Save these three items while transitioning off `@salesforce/mcp`: a pinned client config, a migration checklist, and a minimal Python stdio verification script.

### 1. Pinned `.mcp.json` or `claude_desktop_config.json` entry

```json
{
  "mcpServers": {
    "salesforce-dx": {
      "command": "npx",
      "args": [
        "-y",
        "@salesforce/mcp@0.30.15",
        "--orgs",
        "my-org",
        "--toolsets",
        "data,orgs",
        "--no-telemetry"
      ]
    }
  }
}
```

### 2. Migration checklist

- [ ] Verify Claude Code `2.1.222+`, Node.js LTS, Salesforce CLI (`sf`), and Python `3.8+`.
- [ ] Run `sf org login web --alias my-org --set-default`.
- [ ] Remove the `salesforce-dx` entry from `.mcp.json` or `claude_desktop_config.json`.
- [ ] Install one copy of the plugin (`/plugin install salesforce-development@claude-plugins-official` or via `@salesforce`).
- [ ] Run `/salesforce-development:setup` and `/salesforce-development:status` in Claude Code.
- [ ] For Cursor or OpenCode, run `npx skills add forcedotcom/sf-skills`.

### 3. Minimal Python stdio test script

Run `python3 test_sf_mcp.py my-org` to verify a pinned `0.30.15` setup over stdio with `initialize`, `tools/list`, and one `tools/call`:

```python
import json
import os
import subprocess
import sys

ORG_ALIAS = sys.argv[1] if len(sys.argv) > 1 else "my-org"

cmd = [
    "npx", "-y", "@salesforce/mcp@0.30.15",
    "--orgs", ORG_ALIAS,
    "--toolsets", "data,orgs",
    "--no-telemetry",
]

proc = subprocess.Popen(
    cmd,
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.DEVNULL,  # npm prints long deprecation warnings; a full pipe would hang the server
    text=True,
)


def send(payload):
    proc.stdin.write(json.dumps(payload) + "\n")
    proc.stdin.flush()


def read_reply(req_id):
    while True:
        raw = proc.stdout.readline()
        if raw == "":
            raise RuntimeError("Server closed stdout. Run the npx command by hand to see its error.")
        line = raw.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        if msg.get("id") == req_id:
            return msg


try:
    send({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2025-06-18",
            "capabilities": {},
            "clientInfo": {"name": "mcp-check", "version": "1.0.0"},
        },
    })
    init_res = read_reply(1)
    print("serverInfo:", init_res["result"]["serverInfo"])

    send({"jsonrpc": "2.0", "method": "notifications/initialized"})

    send({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
    tools_res = read_reply(2)
    print("tools:", [t["name"] for t in tools_res["result"]["tools"]])

    send({
        "jsonrpc": "2.0",
        "id": 3,
        "method": "tools/call",
        "params": {
            "name": "run_soql_query",
            "arguments": {
                "query": "SELECT Id, Name FROM Account ORDER BY CreatedDate DESC LIMIT 3",
                "usernameOrAlias": ORG_ALIAS,
                "directory": os.getcwd(),
            },
        },
    })
    call_res = read_reply(3)
    print("isError:", call_res["result"].get("isError"))
    print(call_res["result"]["content"][0]["text"])
finally:
    proc.stdin.close()
    proc.terminate()
    proc.wait(timeout=5)
```
