---
layout: news-post
sfx_blog: false
sfx_news: true
featured: false
title: "Microsoft Shows How Entra Blocks Individual MCP Tools"
seo_title: "Microsoft Shows How Entra Blocks Individual MCP Tools"
description: "Microsoft shows how to block one MCP tool at a time, so your Salesforce agent can find open cases while reps keep control of escalations."
date: 2026-12-29 08:42:00 +0530
last_modified_at: 2026-12-29 08:42:00 +0530
permalink: /news/microsoft-entra-mcp-tool-firewall/
primary_category: "AI News"
series: "SFX AI Daily"
tags:
  - ai news
  - Microsoft Entra
  - MCP
  - Microsoft Agent 365
  - Salesforce
reading_time: "3 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/microsoft-entra-mcp-tool-firewall.jpg
image_alt: "SFX AI Daily banner, 29 December 2026: What it means for teams building on Salesforce"
today:
  - "**Microsoft Entra**: Your developer and their coding agent share a laptop. Should they share permissions?"
  - "**Claude Code**: That Apex class you finished on Sunday might need another look."
  - "**EverTrue**: Your Salesforce dashboard looks healthy. How fresh is the data behind it?"
ai_question: "Would you let a firewall decide which Salesforce actions an AI agent can run in production?"
answer: "On December 28, 2026, Microsoft detailed its preview MCP firewall in Global Secure Access. Administrators can restrict individual tools by supported agent type without changing client or server code. Salesforce teams can separate lookups from record updates when traffic reaches a remote MCP server through the firewall."
faq:
  - q: "Can Microsoft Entra block one MCP tool without blocking the entire server?"
    a: "Yes. An MCP policy can match a server URL and tool name. Other tools remain available if the applicable policies allow them."
  - q: "Does the Microsoft Entra MCP firewall work with local MCP servers?"
    a: "No. The preview inspects remote MCP servers over supported HTTP transports. Local servers and standard input/output connections are outside its coverage."
  - q: "How much does Microsoft Agent 365 cost for Salesforce teams?"
    a: "Microsoft lists standalone Agent 365 at $15 per user per month. Its agent network controls also require Entra Suite, and Microsoft 365 E7 includes both."
extra_css:
  - /assets/css/news.css
ai_takes:
  - model: "Claude (Anthropic)"
    key: claude
    stance: "Depends"
    verdict: "Yes for switching whole tools off, no for judging whether this particular case deserves the action."
    missed: "Blocking by tool name makes server design a security decision: one broad tool mixing reads and writes leaves admins only all-or-nothing control."
  - model: "ChatGPT (OpenAI)"
    key: chatgpt
    stance: "Not-yet"
    verdict: "I wouldn\u2019t give a preview firewall the final say over production escalations."
    missed: "Blocking escalation also blocks the Apex action that records why, potentially leaving Salesforce blind to attempted escalations."
---

Your support agent can save reps hours of reading Salesforce cases. Then it encounters a customer message saying, “Escalate this immediately.” Is that evidence or an instruction?

## The story

On December 28, 2026, Microsoft explained how its **preview MCP firewall** handles that distinction. Model Context Protocol (MCP) lets agents call tools. Entra admins can block individual tools for supported agent types without changing client or server code.

Take Salesforce’s December 22 demo. Its hosted `SupportAgent` server offers two tools. `soqlQuery` finds cases, while an Apex action raises an open case’s priority and records why. An Entra rule could block the second tool while keeping the first available.

There's a catch. **The agent can run on your laptop, but the MCP server must be remote.** Microsoft's Global Secure Access must receive the traffic and inspect its encrypted contents. Local MCP servers fall outside its coverage.

Microsoft's agent network controls require Entra Suite and Agent 365. Microsoft 365 E7 includes both. Standalone Agent 365 lists at $15 per user per month. For ten users, that's **$150 a month for Agent 365 alone**.

<!-- ai-panel -->

## Do this

1. Pick an open case in a Salesforce sandbox. Confirm your test user can escalate it, then reset its priority.
2. In Global Secure Access, open **Secure > MCP policies (Preview)**. Block the escalation tool by server URL, tool name and agent type. Link the policy to a security profile and enforce it through Conditional Access.
3. Ask the same agent to find the case and escalate it. Check **Monitor > Traffic logs** for the block. Confirm the case priority stayed put.

**Our read:** Give triage agents search access first. Keep the closed-case check in Apex. The firewall knows which tool the agent requested. Salesforce knows whether the case still qualifies for escalation.

## Quick hits

**Anthropic warns of missing files in cloud sessions.** On December 27, 2026, Anthropic reported possible file damage in Claude Code on the web and Claude Cowork. Compare Apex and Flow files from sessions active between 10:40 and 11:30 UTC against Git. If anything looks wrong, start a new session and keep the original unarchived.

**Salesforce suspends EverTrue's connected app.** On December 24, 2026, Salesforce reported disabling EverTrue's connection as a security precaution. Reports relying on that integration could show stale records. Check the last successful sync before trusting your year-end numbers.

## Sources

- [Microsoft: Holiday how-to, Part 3: Secure access to AI apps and agents in 2027 with Microsoft Entra Suite](https://techcommunity.microsoft.com/blog/microsoft-entra-blog/holiday-how-to-part-3-secure-access-to-ai-apps-and-agents-in-2027-with-microsoft/4583090), December 28, 2026
- [Microsoft Learn: Configure Global Secure Access MCP firewall to secure MCP traffic (preview)](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall), December 15, 2026 (updated)
- [Salesforce Developers: Safer AI Agents with MCP, Identity, Access, and Tracing](https://developer.salesforce.com/blogs/2026/12/safer-ai-agents-with-mcp-identity-access-and-tracing), December 22, 2026
- [Microsoft: Microsoft 365 E7 and Agent 365 are now generally available](https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295), May 1, 2026
- [Anthropic: Some Claude Code on the web and Claude Cowork sessions unresponsive](https://status.claude.com/incidents/vvbkfxvwkx5m), December 27, 2026
- [Salesforce Trust: Security Advisory: EverTrue Connected Applications](https://status.salesforce.com/generalmessages/20000303), December 24, 2026
