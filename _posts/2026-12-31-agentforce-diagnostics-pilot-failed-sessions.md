---
layout: news-post
sfx_blog: false
sfx_news: true
featured: false
title: "Salesforce Pilots Diagnostics for Failed Agentforce Sessions"
seo_title: "Salesforce Pilots Diagnostics for Failed Agentforce Sessions"
description: "Salesforce’s Agentforce pilot spots common steps in failed sessions, giving admins a place to start before retrying a risky action."
date: 2026-12-31 08:11:00 +0530
last_modified_at: 2026-12-31 08:11:00 +0530
permalink: /news/agentforce-diagnostics-pilot-failed-sessions/
primary_category: "AI News"
series: "SFX AI Daily"
tags:
  - ai news
  - Salesforce
  - Agentforce
  - Agentforce Health Monitoring
  - Agentforce Diagnostics
reading_time: "3 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/agentforce-diagnostics-pilot-failed-sessions.jpg
image_alt: "SFX AI Daily banner, 31 December 2026: What it means for teams building on Salesforce"
today:
  - "**Agentforce**: Your org already has health alerts. What’s still out of reach?"
  - "**Microsoft Entra**: Your AI agent can read a Salesforce record. Why can’t it update one?"
  - "**Claude Code**: A December coding session deserves another look before your next deployment."
ai_question: "Would you let Agentforce automatically retry a failed action once Diagnostics identifies a likely cause?"
answer: "On December 30, 2026, Salesforce detailed its Agentforce Health Monitoring Diagnostics pilot. It automatically compares failing sessions within an alert and highlights shared actions and statistics. Only selected customers with a signed pilot agreement can use Diagnostics. Teams can ask their Salesforce account executive about participation."
faq:
  - q: "Is Agentforce Health Monitoring Diagnostics generally available?"
    a: "No. Salesforce confirmed on December 30, 2026, that Diagnostics remains a pilot for selected customers who sign a pilot agreement."
  - q: "How do I request access to Agentforce Diagnostics?"
    a: "Contact your Salesforce account executive or customer success manager. Ask about pilot eligibility and the required agreement, which Salesforce calls a UPRA."
  - q: "How many Agentforce sessions does a health monitoring alert cover?"
    a: "Salesforce says an alert typically groups about 10 to 20 sessions. Diagnostics can identify common action steps across the failing sessions."
extra_css:
  - /assets/css/news.css
ai_takes:
  - model: "Claude (Anthropic)"
    key: claude
    stance: "No"
    verdict: "A likely cause may explain a failure, but cannot prove the action never happened."
    missed: "Grouped failures invite grouped retries, so one confident but wrong diagnosis could repeat the same mistake across many customers at once."
  - model: "ChatGPT (OpenAI)"
    key: chatgpt
    stance: "No"
    verdict: "Diagnostics can explain a failed conversation without establishing whether the action failed."
    missed: "A successful retry could mask the original timeout and make a recurring integration problem look resolved."
---

A quick retry could get your customer their refund before the chat ends. It could also pay them twice.

## The story

On December 30, 2026, Salesforce explained how its Agentforce Health Monitoring (AHM) Diagnostics pilot works. A single health alert typically groups **10 to 20 agent sessions**. That's a fair bit of reading when support wants an answer.

Diagnostics automatically compares the failing sessions. It highlights actions they share and shows related statistics. You can ask follow-up questions and open individual sessions to investigate further.

Imagine several failed conversations all called your refund Flow. The Flow invokes Apex to contact a payment provider. The provider could have processed the refund before the Apex request timed out. Every conversation would look unsuccessful, even though the money moved.

**Access is still limited.** Salesforce selects participating customers and requires a signed pilot agreement (UPRA). Having Health Monitoring enabled doesn't grant you Diagnostics access. Salesforce also says the detail in its findings may change during the pilot.

<!-- ai-panel -->

## Do this

1. **Check your monitoring setup.** In Setup, open Einstein Audit, Analytics, and Monitoring Setup. Verify that Agentforce Session Tracing and Agentforce Health Monitoring are enabled.
2. **Pick a recent failure.** Compare it with a successful session that used the same action. Check the inputs, the Apex response and the payment provider's transaction history before retrying.
3. **Ask about the pilot.** Send your Salesforce account executive or customer success manager an example of a recurring failure. Ask whether your org qualifies for Diagnostics.

**Our read:** The most useful session to open might be the successful one. If every refund uses the same Flow, finding that Flow in every failure tells you surprisingly little. Look for the first step where the outcomes differ. For actions that move money, build in [protection against duplicate retries](/blog/salesforce-integration-retries-idempotency/).

## Quick hits

**Microsoft Entra can block individual AI tools.** On December 28, 2026, Microsoft explained how its preview firewall handles Model Context Protocol (MCP), a way for AI agents to call tools. A policy could allow Salesforce lookups while blocking record updates through the same server. Test both operations separately before changing Salesforce permissions.

**Anthropic warns of missing or damaged cloud files.** On December 27, 2026, Anthropic resolved an incident affecting Claude Code on the web and Claude Cowork. Check Apex and Flow files from sessions active between 10:40 and 11:30 UTC against your Git history. If anything looks wrong, start a new session and keep the original unarchived.

## Sources

- [Salesforce: Agentforce Health Monitoring (AHM) Diagnostics: Availability, Capabilities, and Pilot Access](https://help.salesforce.com/s/articleView?id=005471331&language=en_US&type=1), December 30, 2026
- [Microsoft: Holiday how-to, Part 3: Secure access to AI apps and agents in 2027 with Microsoft Entra Suite](https://techcommunity.microsoft.com/blog/microsoft-entra-blog/holiday-how-to-part-3-secure-access-to-ai-apps-and-agents-in-2027-with-microsoft/4583090), December 28, 2026
- [Anthropic: Some Claude Code on the web and Claude Cowork sessions unresponsive](https://status.claude.com/incidents/vvbkfxvwkx5m), December 27, 2026
