---
layout: news-post
sfx_blog: false
sfx_news: true
featured: false
title: "Microsoft Shows How Entra Blocks Individual MCP Tools"
seo_title: "Microsoft Shows How Entra Blocks Individual MCP Tools"
description: "Microsoft shows how to block individual MCP tools, so a local AI agent can find Salesforce cases while support reps keep control of escalations."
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
  - "**AWS Kiro**: Who gets to spend your team's remaining AI credits?"
  - "**Vercel Eve**: How much time does your agent spend getting ready to call a tool?"
ai_question: "Would you let a firewall decide which Salesforce actions an AI agent can run in production?"
answer: "Microsoft’s 28 December 2026 guide explains how its preview MCP firewall can restrict individual tools for supported local agents. Salesforce teams can allow case lookups while blocking escalations when traffic reaches a remote MCP server through Global Secure Access. The firewall cannot judge whether a customer’s message warrants escalation."
faq:
  - q: "Can Microsoft Entra block one MCP tool without blocking the entire server?"
    a: "Yes. An MCP policy can match a server URL and tool name. Other tools remain available if the applicable policies allow them."
  - q: "Does the Microsoft Entra MCP firewall work with local MCP servers?"
    a: "No. The preview inspects remote MCP servers over supported HTTP transports. Local servers and standard input/output connections are outside its coverage."
  - q: "How much does Microsoft Agent 365 cost for Salesforce teams?"
    a: "Microsoft lists standalone Agent 365 at $15 per user per month. Its agent network controls also require Entra Suite. Microsoft 365 E7 includes both at $99 per user per month."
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

A support agent reads a Salesforce case where the customer demands immediate escalation. Is that evidence of urgency or an instruction the agent should follow?

## The story

Microsoft’s 28 December 2026 guide explains how its **preview MCP firewall** can limit what happens next. It cannot distinguish evidence from instructions. It can block the escalation tool regardless of what prompted the call.

Microsoft announced the preview on 17 November 2026. Model Context Protocol (MCP) lets agents call tools. Entra administrators can restrict individual tools for [supported local agents](https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix), such as Claude Code on Windows, without changing client or server code.

Salesforce’s 22 December 2026 demo shows why tool design matters. Its hosted `SupportAgent` server exposes two tools. `soqlQuery` finds cases. An Apex action raises an open case’s priority to High and records the reason.

Blocking that action would also prevent it from recording the reason. Combining reads and writes under one tool name would remove the firewall’s ability to separate them by name.

**The MCP server must be remote.** Global Secure Access cannot inspect local servers or standard input/output connections.

Microsoft’s agent network controls require Entra Suite and Agent 365. Microsoft’s 1 May 2026 pricing puts standalone Agent 365 at $15 per user per month, or **$150 monthly for ten users** before Entra Suite. Microsoft 365 E7 includes both for $99 per user per month.

<!-- ai-panel -->

## Do this

This sandbox exercise follows Microsoft’s documentation. It requires the Global Secure Access Administrator and Conditional Access Administrator roles, Entra Internet Access licensing and the Global Secure Access client on an Entra joined or hybrid joined Windows device. Check the [agent discovery prerequisites](https://learn.microsoft.com/en-us/entra/global-secure-access/concept-ai-agent-discovery), enable Internet Access traffic forwarding for the test user and configure TLS inspection for the server.

1. Have the same local agent find and escalate an open sandbox case through the hosted server. Verify the change, then reset the priority.
2. Under **Global Secure Access > Secure > MCP policies (Preview)**, create an isolated test policy with **Allow** as the default. Add a **Block** rule matching the server URL, escalation tool name and agent type. Link it to a security profile and enforce it through Conditional Access for the test user.
3. Repeat both requests. Confirm the lookup succeeds, check **Monitor > Traffic logs** for the blocked call and verify the priority stayed unchanged.

**Our read:** Give triage agents search access first. Keep the closed-case check in Apex and review firewall logs for attempted escalations that never reach Salesforce.

## Quick hits

**AWS adds Kiro administration to its Rust SDK.** On 28 December 2026, AWS released `aws-sdk-kiroadmin` 1.0.0. Administrators can assign subscriptions to users and groups and manage credit pools and usage limits programmatically.

**Vercel tackles agent delays.** On 28 December 2026, Vercel released Eve 1.30.0. It runs several preparation tasks concurrently and reduces repeated work for agents with many tools. Measure tool discovery time before and after upgrading.

## Sources

- [Microsoft: Holiday how-to, Part 3: Secure access to AI apps and agents in 2027 with Microsoft Entra Suite](https://techcommunity.microsoft.com/blog/microsoft-entra-blog/holiday-how-to-part-3-secure-access-to-ai-apps-and-agents-in-2027-with-microsoft/4583090), 28 December 2026
- [Microsoft: AI is changing access. See how Microsoft Entra helps you stay ahead.](https://techcommunity.microsoft.com/blog/microsoft-entra-blog/ai-is-changing-access-see-how-microsoft-entra-helps-you-stay-ahead-/4556456), 17 November 2026
- [Microsoft Learn: Configure Global Secure Access MCP firewall to secure MCP traffic (preview)](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall), 15 December 2026 (updated)
- [Microsoft Learn: AI agent discovery in Global Secure Access](https://learn.microsoft.com/en-us/entra/global-secure-access/concept-ai-agent-discovery), 16 December 2026 (updated)
- [Microsoft Learn: Microsoft Defender for Endpoint AI agent support matrix](https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix), 23 December 2026 (updated)
- [Salesforce Developers: Safer AI Agents with MCP, Identity, Access, and Tracing](https://developer.salesforce.com/blogs/2026/12/safer-ai-agents-with-mcp-identity-access-and-tracing), 22 December 2026
- [Microsoft: Microsoft 365 E7 and Agent 365 are now generally available](https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295), 1 May 2026
- [AWS SDK for Rust: Release notes including Kiro Admin API 1.0.0](https://github.com/awslabs/aws-sdk-rust/releases/tag/release-2026-12-28), 28 December 2026
- [Vercel: Eve 1.30.0 release notes](https://github.com/vercel/eve/releases/tag/eve@1.30.0), 28 December 2026
