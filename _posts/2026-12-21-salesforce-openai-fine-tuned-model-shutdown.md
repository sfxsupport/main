---
layout: news-post
sfx_blog: false
sfx_news: true
featured: false
title: "OpenAI Will Retire Fine-Tuned GPT-4.1 and GPT-4.1 Mini"
seo_title: "OpenAI Will Retire Fine-Tuned GPT-4.1 and GPT-4.1 Mini"
description: "OpenAI will retire fine-tuned GPT-4.1 models on 14 January 2027. Check your Salesforce Apex callouts and test a replacement before then."
date: 2026-12-21 08:01:00 +0530
last_modified_at: 2026-12-21 08:01:00 +0530
permalink: /news/salesforce-openai-fine-tuned-model-shutdown/
primary_category: "AI News"
series: "SFX AI Daily"
tags:
  - ai news
  - OpenAI
  - GPT-4.1
  - Salesforce Apex
  - fine-tuning
reading_time: "2 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/salesforce-openai-fine-tuned-model-shutdown.jpg
image_alt: "SFX AI Daily banner, 21 December 2026: What it means for teams building on Salesforce"
today:
  - "**OpenAI**: Your integration passes every test. How long can you trust that green tick?"
  - "**Anthropic**: What happens when a support tool returns a screenshot containing customer details?"
  - "**Microsoft**: Your automated Apex reviewer might skip the very file you asked it to inspect."
ai_question: "Would you let a replacement AI model route Salesforce cases without a week of human review?"
answer: "OpenAI shut down self-serve fine-tuning on 15 December 2026. Existing fine-tuned GPT-4.1 and GPT-4.1 mini models will stop accepting requests on 14 January 2027. Salesforce teams should inspect model IDs in Apex and configuration records, then test replacements against actual business outcomes."
faq:
  - q: "When will OpenAI shut down fine-tuned GPT-4.1 models?"
    a: "Fine-tuned versions of gpt-4.1-2025-04-14 and gpt-4.1-mini-2025-04-14 shut down on 14 January 2027. Their base models retire on the same date."
  - q: "How do I check whether my Salesforce org uses a fine-tuned OpenAI model?"
    a: "Inspect the model field in outgoing OpenAI requests. Fine-tuned model IDs begin with ft: and include the underlying model name."
  - q: "What does OpenAI recommend instead of GPT-4.1 and GPT-4.1 mini?"
    a: "OpenAI recommends gpt-6-luna for both models. Test your existing prompts, output formats and business rules before switching production traffic."
extra_css:
  - /assets/css/news.css
ai_takes:
  - model: "Claude (Anthropic)"
    key: claude
    stance: "Not-yet"
    verdict: "A misrouted case fails quietly, so someone has to watch real traffic before trusting the replacement."
    missed: "Your fine-tuned model may be the only record of unwritten routing rules, so this forced move is a chance to finally write them down."
  - model: "ChatGPT (OpenAI)"
    key: chatgpt
    stance: "No"
    verdict: "OpenAI\u2019s recommended replacement still has to earn the right to route live cases."
    missed: "A valid but wrong queue could quietly bypass human review and make your fallback look flawless."
---

Your Apex callout can still sort support cases while your team enjoys its chai. In 24 days, that same callout could stop working without anyone touching Salesforce.

## The story

OpenAI announced the retirement of GPT-4.1 and GPT-4.1 mini on 14 October 2026. Both models shut down on **14 January 2027**, including versions trained on your own examples.

There's a second deadline worth knowing. On 15 December 2026, OpenAI closed its self-serve fine-tuning API and dashboard. Existing models can still answer requests until their underlying models retire. You can no longer train a replacement through that service.

Imagine a Salesforce Flow that asks Apex to classify incoming cases. Your custom model learned that duplicate charges belong in the Billing queue. A replacement might return `Payments` instead. The API request succeeds, but your Flow has no matching branch.

OpenAI recommends **`gpt-6-luna`** for both retiring models. Standard pricing starts at $0.10 per million input tokens and $0.50 per million output tokens. Tokens are the small chunks of text the model processes.

<!-- ai-panel -->

## Do this

1. **Find the model ID.** Search Apex, Custom Metadata records and middleware settings for `ft:gpt-4.1`. Check the `model` field in outgoing requests. A Named Credential alone won't tell you which model you're calling.
2. **Replay closed cases in a sandbox.** Remove personal details, then compare the replacement's decisions with the queues your agents actually chose. Include ambiguous cases and unusual requests.
3. **Give Flow a fallback.** Send unknown categories and failed requests to a human review queue. Test both paths before switching production traffic.

**Our read:** A successful API response is a lousy migration test. We'd measure how many cases reach the right team on the first attempt. That's the number your support manager cares about.

## Quick hits

**Anthropic lets Claude see images returned by tools.** On 18 December 2026, Anthropic added image support in beta to its MCP connector, which connects Claude to external tools. A Salesforce support tool could now return a screenshot alongside case details. Review what those images expose before enabling `mcp-client-2026-11-21`.

**Microsoft changes how ClaudeAgent handles prompts.** On 18 December 2026, Microsoft released Agent Framework for Python 1.29.0. Its `ClaudeAgent` now treats slash commands and `@path` file references as ordinary text by default. If your code review automation references Apex files this way, verify that Claude receives their contents.

## Sources

- [OpenAI: Deprecations](https://developers.openai.com/api/docs/deprecations), 14 October 2026
- [OpenAI: Supervised fine-tuning](https://developers.openai.com/api/docs/guides/supervised-fine-tuning), 15 December 2026 shutdown
- [OpenAI: API Changelog](https://developers.openai.com/api/docs/changelog), 22 September 2026
- [Anthropic: Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview), 18 December 2026
- [Microsoft: Python 2026 Significant Changes Guide](https://learn.microsoft.com/en-us/agent-framework/support/upgrade/python-2026-significant-changes), 18 December 2026
