---
layout: news-post
sfx_blog: false
sfx_news: true
featured: false
title: "Slack Tells Claude to Avoid Scheduling Messages Twice"
seo_title: "Slack Tells Claude to Avoid Scheduling Messages Twice"
description: "Slack updates its Claude plugin to reduce duplicate scheduled messages, exposing a retry problem Salesforce teams should test in Apex."
date: 2027-01-01 10:12:00 +0530
last_modified_at: 2027-01-01 10:12:00 +0530
permalink: /news/slack-claude-duplicate-scheduled-messages/
primary_category: "AI News"
series: "SFX AI Daily"
tags:
  - ai news
  - Slack
  - Claude
  - Anthropic
  - Salesforce Apex
reading_time: "3 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/slack-claude-duplicate-scheduled-messages.jpg
image_alt: "SFX AI Daily banner, 1 January 2027: What it means for teams building on Salesforce"
today:
  - "**Slack**: What should Claude do when you say you can't see the message?"
  - "**Agentforce**: One alert, roughly 10–20 agent sessions. Where do you start looking?"
  - "**Omitly**: A PDF passes its integrity check. Is it safe to email a customer?"
ai_question: "Would you let an AI agent retry a scheduled Slack notification without human approval?"
answer: "Claude Marketplace lists Slack plugin v1.9.2 with a 31 December 2026 update. Slack originally released the patch on 19 December 2026. It teaches Claude that pending messages remain invisible to search. Salesforce teams should store Slack's scheduling confirmation and check delivery status before retrying an alert."
faq:
  - q: "Why can't Claude find a scheduled Slack message?"
    a: "Pending messages appear in neither Slack search nor channel and thread reads until they post. Slack's MCP connector also lacks a tool for listing pending messages."
  - q: "Does Slack's Claude plugin prevent duplicate scheduled messages?"
    a: "Version 1.9.2 instructs Claude to avoid repeating a successful scheduling request. It provides guidance rather than a guaranteed duplicate check."
  - q: "How can Salesforce Apex check whether a Slack message is already scheduled?"
    a: "Save the scheduled_message_id returned by chat.scheduleMessage. Use chat.scheduledMessages.list with the original token to check pending API messages. If the delivery time has passed, check channel history too."
extra_css:
  - /assets/css/news.css
ai_takes:
  - model: "Claude (Anthropic)"
    key: claude
    stance: "No"
    verdict: "An agent that cannot see pending messages has no business deciding one is missing."
    missed: "I'm Claude, so weigh my bias: even a Web API check can mislead, because an empty list under one token says nothing about messages scheduled elsewhere."
  - model: "ChatGPT (OpenAI)"
    key: chatgpt
    stance: "No"
    verdict: "A duplicate escalation can make an overdue Case look like a worsening emergency."
    missed: "Even a technically safe retry could revive a reminder after the Case has been resolved."
---

Scheduling your Salesforce handoff in Slack saves the night shift a 9 a.m. login. Two identical escalation alerts, though, could give one customer two callbacks.

## The story

Claude Marketplace lists **Slack plugin v1.9.2** with a 31 December 2026 update. Slack originally published the patch on GitHub on 19 December 2026.

The change covers an easy mistake. Claude can schedule a Slack message, then search for it and find nothing. **Pending messages stay invisible** to search, channel reads and thread reads until they post.

Imagine asking Claude to schedule a reminder about an overdue Salesforce Case. Five minutes later, you ask it to double-check. The updated instructions tell Claude to trust a successful scheduling response, confirm what it scheduled and when, and direct you to **Drafts & sent → Scheduled**.

There's a catch for developers. Slack's connector gives Claude no tool to list pending messages. The separate [Slack Web API](https://docs.slack.dev/reference/methods/chat.scheduledMessages.list/) can list them, but only for the authentication token that scheduled them. Messages scheduled through Slack's interface won't appear there either.

An empty list becomes even harder to interpret after the delivery time. The reminder could already be in the channel.

<!-- ai-panel -->

## Do this

1. **Try to break it.** Schedule a test Case reminder through Claude for ten minutes ahead. Ask Claude to find it before delivery. Check that Slack shows exactly one pending message.
2. **Save the receipt.** If Apex calls [chat.scheduleMessage](https://docs.slack.dev/reference/methods/chat.scheduleMessage/), store the returned `scheduled_message_id` alongside the Case ID, destination channel and intended delivery time.
3. **Test a timeout.** Simulate Slack accepting a request while Apex misses the response. Check pending messages with the original token. If the delivery time has passed, check [channel history](https://docs.slack.dev/reference/methods/conversations.history/) too before retrying. Flag ambiguous matches for review.
4. **Recheck the Case.** Have Apex read the current Case status before retrying. Skip the reminder if someone has already resolved the Case.

**Our read:** We'd let Claude schedule routine reminders. We'd keep the duplicate check in Salesforce for customer escalations. A second alert could make an overdue Case look more urgent than it is. That's one reason to [make Salesforce retries safe](/blog/salesforce-integration-retries-idempotency/).

## Quick hits

**Agentforce recap.** On 30 December 2026, Salesforce detailed how its [Diagnostics pilot]({% post_url 2026-12-31-agentforce-diagnostics-pilot-failed-sessions %}) identifies common steps across failing sessions. Selected customers need a signed pilot agreement.

**Omitly recap.** The 29 December 2026 listing for v5.7.7 warrants a [PDF redaction reminder]({% post_url 2026-12-30-claude-omitly-pdf-redaction-checks %}). Run `check_redaction` separately from [seal verification](https://omitly.app/mcp/) before sharing a Case attachment.

## Sources

- [Anthropic: Slack on Claude Marketplace](https://claude.com/marketplace/plugins/slack), 31 December 2026
- [Slack: Slack Skills Plugin v1.9.2](https://github.com/slackapi/slack-skills-plugin/releases/tag/v1.9.2), 19 December 2026
- [Slack: Slack Messaging Skill v1.9.2](https://github.com/slackapi/slack-skills-plugin/blob/v1.9.2/skills/slack-messaging/SKILL.md), 19 December 2026
- [Salesforce: Agentforce Health Monitoring (AHM) Diagnostics: Availability, Capabilities, and Pilot Access](https://help.salesforce.com/s/articleView?id=005471331&language=en_US&type=1), 30 December 2026
- [Anthropic: Omitly on Claude Marketplace](https://claude.com/marketplace/plugins/omitly), 29 December 2026
