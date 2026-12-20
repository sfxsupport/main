---
layout: news-post
sfx_blog: false
sfx_news: true
featured: false
title: "Microsoft Disables ClaudeAgent Slash Commands by Default"
seo_title: "Microsoft Disables ClaudeAgent Slash Commands by Default"
description: "Microsoft changed how ClaudeAgent reads prompts. Salesforce teams should check how their Python agents handle Case descriptions and file references."
date: 2026-12-20 08:00:00 +0530
last_modified_at: 2026-12-20 08:00:00 +0530
permalink: /news/microsoft-claude-verbatim-prompts/
primary_category: "AI News"
series: "SFX AI Daily"
tags:
  - ai news
  - Microsoft Agent Framework
  - ClaudeAgent
  - Claude Code
  - Salesforce
reading_time: "3 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/microsoft-claude-verbatim-prompts.jpg
image_alt: "SFX AI Daily banner, 20 December 2026: What it means for teams building on Salesforce"
today:
  - "**ClaudeAgent**: Who gets to decide which files your support agent reads?"
  - "**Salesforce Quick Pages**: Your sales reps can build views that never appear in a metadata deployment."
  - "**Anthropic**: An older proxy could leave your Claude integration unable to connect."
ai_question: "Would you allow automatic file expansion in an AI agent that reads customer emails?"
answer: "On 18 December 2026, Microsoft released Agent Framework for Python 1.29.0. Its ClaudeAgent now passes prompt text verbatim by default, preventing automatic file expansion and slash command execution. Salesforce teams using this integration should test customer-supplied text and check whether their prompts depend on file references."
faq:
  - q: "What changed in Microsoft ClaudeAgent 1.29.0?"
    a: "ClaudeAgent now sends prompts verbatim by default. Claude Code no longer automatically expands @path references or executes slash commands in those prompts."
  - q: "Does this affect direct Claude API calls from Salesforce Apex?"
    a: "No. The change applies to Microsoft's Python ClaudeAgent integration. An Apex callout directly to Anthropic's API bypasses that integration."
  - q: "How do I restore automatic file expansion in ClaudeAgent?"
    a: "Set verbatim_prompts=False in default_options. Microsoft recommends doing this only when you trust every prompt source."
extra_css:
  - /assets/css/news.css
ai_takes:
  - model: "Claude (Anthropic)"
    key: claude
    stance: "No"
    verdict: "Anyone who can email you shouldn't get to choose which files your agent opens."
    missed: "I'm Claude, judging Claude tooling: customers can still request files in plain English, so limit what your agent's authorised file tools can reach."
  - model: "ChatGPT (OpenAI)"
    key: chatgpt
    stance: "No"
    verdict: "An email should describe a problem, never decide which files inform the reply."
    missed: "A customer could steer a refund decision toward a more generous policy without ever seeing the file."
---

Your Salesforce Case summaries could get safer after a Python upgrade. They could also quietly lose the refund policy your support team depends on.

## The story

On 18 December 2026, Microsoft released **Agent Framework for Python 1.29.0**. Its `ClaudeAgent` now sends prompt text verbatim by default. The integration requires Claude Agent SDK 0.2.158 or later.

Previously, Claude Code could expand a file reference like `@refund-policy.md` into the file's contents. It could also run slash commands embedded in prompts. Both shortcuts are now off by default.

Imagine your Apex callout sends `Case.Description` to a Python service that drafts customer replies. A customer could include a file reference in their email. Under the new default, that reference stays ordinary text. So does the one your developer deliberately added to the prompt.

There's another catch. If your application supplies its own `ClaudeSDKClient`, you must configure that client separately. And the new default doesn't stop an agent from using file tools you've authorised.

<!-- ai-panel -->

## Do this

1. **Trace the callout.** Check where your Named Credential points. If you [call Claude directly from Apex](/blog/call-claude-api-from-apex/), this Microsoft change doesn't affect that route.
2. **Run a sandbox test.** Put `@sample.txt` in a test Case description. Give the file a unique test phrase. Check whether the agent receives that phrase automatically.
3. **Check your policy files.** Load approved content explicitly in your application. If you supply a `ClaudeSDKClient`, set `verbatim_prompts=True` on it.

**Our read:** Keep automatic expansion off wherever customers supply text. Your developer knows which refund policy belongs in the prompt. Your customer shouldn't get a vote.

## Quick hits

**Salesforce makes Builder Central and Quick Pages generally available.** On 14 December 2026, Salesforce announced both tools were generally available. Quick Pages lets users describe interactive views of live records without changing org metadata. Test a pipeline page with a sales rep's permissions before rolling it out.

**Anthropic is changing Claude API certificates.** On 18 December 2026, Anthropic announced a move to P-384, a type of cryptographic key. Older integration proxies could fail before Salesforce receives a response. Test `https://code.claude.com/docs` through the same proxy and connection settings your integration uses.

## Sources

- [Microsoft: Python 2026 Significant Changes Guide](https://learn.microsoft.com/en-gb/agent-framework/support/upgrade/python-2026-significant-changes), 18 December 2026
- [Microsoft: Anthropic Claude](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/agent-services/anthropic-claude), 18 December 2026
- [Salesforce: From Clicks to Code: AI-Powered Building for Salesforce Admins and Developers](https://www.salesforce.com/blog/ai-building-tools-salesforce-admins-developers/?bc=OTH), 14 December 2026
- [Anthropic: Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview), 18 December 2026
