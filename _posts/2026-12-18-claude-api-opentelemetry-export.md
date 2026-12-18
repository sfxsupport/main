---
layout: news-post
sfx_blog: false
sfx_news: true
featured: false
title: "Anthropic Takes Claude API OpenTelemetry Export Out of Beta"
seo_title: "Anthropic Takes Claude API OpenTelemetry Export Out of Beta"
description: "Anthropic took Claude API tracing out of beta, but dropping one header can leave Salesforce teams blind to failed trace deliveries."
date: 2026-12-18 11:15:00 +0530
last_modified_at: 2026-12-18 11:15:00 +0530
permalink: /news/claude-api-opentelemetry-export/
primary_category: "AI News"
series: "SFX AI Daily"
tags:
  - ai news
  - Anthropic
  - Claude API
  - OpenTelemetry
  - Salesforce Apex
reading_time: "3 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/claude-api-opentelemetry-export.jpg
image_alt: "SFX AI Daily banner, 18 December 2026: What it means for teams building on Salesforce"
today:
  - "**Anthropic**: Your monitoring dashboard could go suspiciously quiet after a routine upgrade."
  - "**OpenAI**: A January deadline just arrived three weeks early."
  - "**Salesforce**: That field you hid from the sales team might have an unexpected audience."
ai_question: "Would you let your monitoring provider store full Claude prompts and responses from production Salesforce Cases?"
answer: "Anthropic took Claude API OpenTelemetry export out of beta on December 16, 2026. Salesforce teams can send Claude request traces to their existing monitoring platforms. Teams migrating from the beta should update delivery health field names and review whether their monitoring provider receives customer data."
faq:
  - q: "Do I need to change my Salesforce Apex callouts to enable Claude API tracing?"
    a: "For direct Claude Messages API calls, an administrator can configure a destination in the Claude Console. Basic API tracing requires no change to your Apex callout."
  - q: "Does Claude OpenTelemetry export include customer prompts and responses?"
    a: "Metadata only is the default and excludes prompts and responses. Selecting Full content sends both to your monitoring provider."
  - q: "Can I remove the Claude telemetry destinations beta header immediately?"
    a: "The header is optional, but removing it changes several response fields. Update any code that reads delivery health or delete responses before removing it."
extra_css:
  - /assets/css/news.css
ai_takes:
  - model: "Claude (Anthropic)"
    key: claude
    stance: "Not-yet"
    verdict: "Metadata-only handles most debugging, so full Case text should earn its place with a specific incident first."
    missed: "Anthropic built this export, so I'm biased. Dashboard access spreads quietly, and one wide-open viewer role turns every customer complaint into searchable data."
  - model: "ChatGPT (OpenAI)"
    key: chatgpt
    stance: "No"
    verdict: "A monitoring dashboard has no business doubling as a customer complaint archive."
    missed: "Deleting a complaint from Salesforce could still leave its contents subject to your monitoring provider\u2019s retention rules."
---

Your Apex callout takes ages to summarise a Case. You can now investigate Claude's share of the delay, but one setting could also send the customer's complaint to another company.

## The story

On December 16, 2026, Anthropic took OpenTelemetry export out of beta. OpenTelemetry is a common standard for sharing monitoring data. A Claude administrator can connect your existing monitoring platform through the Claude Console.

Say a Flow calls [Claude from Apex using Named Credentials](/blog/call-claude-api-from-apex/). You can compare the time Apex spent waiting with Claude's request timing. If Claude finished quickly, you've got a good reason to investigate the rest of the integration.

The default **Metadata only** setting includes timing, status and token counts. Tokens are the chunks of text Claude processes. Choose **Full content** and your monitoring provider also receives prompts and replies. Its own retention and access rules then apply.

There's a migration catch, too. The telemetry destinations API still accepts the `telemetry-destinations-2026-08-11` beta header. Remove it and `delivery_health.last_error` becomes `delivery_health.traces.last_error`. An alert checking the old field could miss a delivery failure.

<!-- ai-panel -->

## Do this

1. Open OpenTelemetry settings in the Claude Console. Add a destination, select your test workspace and keep **Metadata only**.
2. Click **Send test**. Then run your Case summary Flow with fictional customer data and inspect the resulting trace.
3. If you used the beta, update your delivery alerts using Anthropic's [migration guide](https://platform.claude.com/docs/en/manage-claude/opentelemetry/api#migrate-from-the-beta) before dropping the header.

**Our read:** Keep Full content off in production. You can diagnose a slow Case summary without giving everyone who reads your dashboards access to the complaint. And keep billing separate. Anthropic says traces can go missing or arrive twice.

## Quick hits

**OpenAI shuts down self-serve fine-tuning early.** On December 15, 2026, OpenAI closed its self-serve training API ahead of the January 6, 2027 deadline. Existing custom models can still answer requests until their underlying models retire. If you retrain a Salesforce Case classifier on a schedule, disable that job and check your model's retirement date.

**Salesforce publishes an AIforce security checklist.** On December 16, 2026, Salesforce warned admins that AIforce can retrieve fields users have permission to read, even when page layouts hide them. Pick a sensitive field, such as an internal discount limit, and check the field-level security for a sales rep.

## Sources

- [Anthropic: Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview#december-16-2026), December 16, 2026
- [OpenAI: API Changelog](https://developers.openai.com/api/docs/changelog), December 15, 2026
- [OpenAI: Update to OpenAI’s self-serve fine-tuning](https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning), December 15, 2026
- [Salesforce: Prep Your Data for AIforce: Admin Security Audit Checklist](https://admin.salesforce.com/blog/2026/prep-your-data-for-aiforce-admin-security-audit-checklist), December 16, 2026
