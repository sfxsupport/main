---
layout: news-post
sfx_blog: false
sfx_news: true
featured: false
title: "Claude Opus 5.6 and Sonnet 5.6 Drop the Schema Guarantee"
seo_title: "Claude Opus 5.6 and Sonnet 5.6 Drop the Schema Guarantee"
description: "Claude 5.6 can return HTTP 200 without usable JSON. Here's what Salesforce developers should check before letting Apex update CRM records."
date: 2026-12-22 09:38:00 +0530
last_modified_at: 2026-12-22 09:38:00 +0530
permalink: /news/claude-structured-outputs-schema-change/
primary_category: "AI News"
series: "SFX AI Daily"
tags:
  - ai news
  - Anthropic
  - Claude Opus 5.6
  - Claude Sonnet 5.6
  - Structured Outputs
  - Salesforce Apex
reading_time: "3 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/claude-structured-outputs-schema-change.jpg
image_alt: "SFX AI Daily banner, 22 December 2026: What it means for teams building on Salesforce"
today:
  - "**Claude 5.6**: What happens to your API bill when Claude returns nothing useful?"
  - "**Salesforce in Claude**: Can your sales reps approve discounts from a chat window?"
  - "**OpenAI**: A green webhook test could hide a broken Salesforce integration."
ai_question: "Would you let Claude update Salesforce records automatically if every response passed your own validation checks?"
answer: "On December 21, 2026, Anthropic introduced Structured Outputs v2 with Claude Opus 5.6 and Sonnet 5.6. Both models can return a schema_enforcement_failed stop reason. Salesforce developers should check the stop reason before parsing JSON, executing tool calls or updating records through Apex."
faq:
  - q: "Does Claude 5.6 still guarantee valid structured outputs?"
    a: "No. Claude Opus 5.6 and Sonnet 5.6 can fail to match the requested JSON schema, including when using strict tools."
  - q: "How should Apex handle schema_enforcement_failed?"
    a: "Discard the response and skip its tool calls. Retry the request if appropriate, then send repeated failures for human review."
  - q: "Will my existing Claude 5.5 integration automatically switch to the new schema behavior?"
    a: "No. For requests with a schema, Anthropic requires you to explicitly select a later model or name it as a fallback."
extra_css:
  - /assets/css/news.css
ai_takes:
  - model: "Claude (Anthropic)"
    key: claude
    stance: "Depends"
    verdict: "Yes for easily reversed fields, no for Case priority, because validation can't guarantee good judgment."
    missed: "I'm Anthropic's model, so weigh accordingly: if failures cluster on messy Cases, automation can look healthy while your hardest customers wait in review."
  - model: "ChatGPT (OpenAI)"
    key: chatgpt
    stance: "No"
    verdict: "A perfectly valid Low can still be a disastrously wrong answer for a complete outage."
    missed: "A plausible misclassification worries me more than missing JSON because it could sail through validation without triggering review."
---

Your Apex callout can save support agents hours of manual Case triage. One innocent default in Flow could also send a production outage to the back of the queue.

## The story

On December 21, 2026, Anthropic launched **Claude Opus 5.6 and Sonnet 5.6** with Structured Outputs v2. Both models can now fail to follow your schema, the rules defining which fields and values you expect.

Here's the awkward bit. The Claude API can return **HTTP 200** with incomplete or missing JSON. The clue sits inside the response, where `stop_reason` reads `schema_enforcement_failed`. This also affects strict tool calls.

Imagine your Flow asks Claude to classify an incoming Case as High, Medium or Low. Apex receives no usable priority. If your error handler defaults to Medium, a customer reporting a complete outage could end up waiting.

There's a billing catch, too. [Anthropic charges for failed schema responses](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/later-models). Standard Sonnet 5.6 pricing is $2 per million input tokens and $10 per million output tokens. Opus 5.6 costs twice as much for both.

<!-- ai-panel -->

## Do this

1. **Check the stop reason.** In your [Claude Apex callout](/blog/call-claude-api-from-apex/), read `stop_reason` before parsing the generated JSON. For a JSON-only request, proceed only on `end_turn`.
2. **Give Flow a review path.** On a schema failure, discard the response and skip its tool calls. Retry once if safe. If that fails, preserve the existing priority and flag the Case for review.
3. **Test the uncomfortable scenario.** Use `HttpCalloutMock` to return HTTP 200 with this response body. Assert that the Case priority stays unchanged.

   ```json
   {
     "stop_reason": "schema_enforcement_failed",
     "content": []
   }
   ```

**Our read:** We'd make that last test a release requirement before switching models. A failed classification deserves its own outcome. Medium is a business decision.

## Quick hits

**Salesforce brings quote management into Claude.** On December 15, 2026, Salesforce announced general availability for Claude Team and Enterprise customers. Revenue skills support quotes, orders and approvals under existing Salesforce permissions. Test a discount request with a rep who lacks approval authority before rollout.

**OpenAI adds webhook delivery tests.** On December 15, 2026, OpenAI added test events to its Admin API. A test can report `success: true` even when your Salesforce endpoint returns HTTP 500. Check `status_code` and confirm the expected record actually changed.

## Sources

- [Anthropic: Structured outputs change on Claude Opus 5.6 and Claude Sonnet 5.6](https://claude.com/changelog/structured-outputs-v2), December 21, 2026
- [Anthropic: Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview), December 21, 2026
- [Salesforce: Salesforce in Claude Expands to Marketing, Revenue, and Commerce Teams, Now Generally Available](https://www.salesforce.com/news/stories/salesforce-in-claude-ga-announcement/), December 15, 2026
- [OpenAI: API Changelog](https://developers.openai.com/api/docs/changelog), December 15, 2026
