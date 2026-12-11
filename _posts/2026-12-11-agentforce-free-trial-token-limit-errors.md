---
topic_research:
  source: "research"
  new_market: true
  scores: {"demand": 3, "ai_fit": 3, "gap": 3, "timely": 3}
  evidence:
    - "https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5"
    - "https://trailhead.salesforce.com/pt-BR/content/learn/modules/agentforce-model-switching-and-monetization/learn-about-agentforce-vibes-licensing"
layout: blog-post
sfx_blog: true
featured: false
title: "Fix Agentforce Token Limits in Free and Trial Orgs"
seo_title: "Agentforce Token Limit Errors: Free and Trial Org Fixes"
description: "Fix Agentforce token limit errors in Vibes and Builder. Check the trial allowance, wait for the right reset, or enable metered access with Flex Credits."
date: 2026-12-11 06:30:00 +0530
last_modified_at: 2026-12-11 06:30:00 +0530
permalink: /blog/agentforce-free-trial-token-limit-errors/
primary_category: "Salesforce Troubleshooting"
series: "Agentforce errors"
categories:
  - salesforce-ai
tags:
  - agentforce token limit errors
  - Agentforce Vibes
  - Agentforce Builder
  - Salesforce Developer Edition
  - Flex Credits
  - Models API
reading_time: "9 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/agentforce-free-trial-token-limit-errors.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: Agentforce Vibes or Builder stops accepting requests after the org reaches its request or token allowance."
proficiency: "Intermediate"
answer: "Agentforce token limit errors can mean the Vibes trial ran out or Builder hit a temporary rate limit. The Vibes trial ends at 110 requests or 1.5 million tokens per org, whichever comes first, and never refreshes. Set up eligible paid access to continue Vibes. For Builder throttling, wait for the rate window to clear."
faq:
  - q: "Does the Agentforce Vibes free trial reset every month?"
    a: "No. The one-month trial starts with the first request. It ends when the month expires or the org reaches 110 requests or 1.5 million tokens, whichever comes first."
  - q: "What are the Agentforce Builder limits for free and trial orgs?"
    a: "The updated Winter ’27 release note lists org-level limits of 1,000 requests per hour, 5 million tokens per hour, and 1 million tokens per minute. Agentforce Vibes and direct Models API calls have separate rules."
  - q: "Can I switch models when Agentforce Vibes hits a limit?"
    a: "If you have unmetered access and exhaust the premium allocation, choose an Included model available to you. Switching models leaves the Vibes trial allowance and its expiry date unchanged."
  - q: "Does Agentforce Vibes automatically switch to Flex Credits?"
    a: "No. Salesforce requires Flex setup for paid Vibes users, but exhausting the unmetered premium allocation does not automatically switch the user to Flex Credit billing."
  - q: "Does a Models API HTTP 429 mean my Vibes trial expired?"
    a: "HTTP 429 from the Models API indicates rate limiting on the API request. Check the API response and the allowance for the specific request path to find the applicable rate window."
extra_css:
  - /assets/css/blog.css
toc:
  - id: identify-limit
    label: "Which limit did you hit?"
  - id: causes
    label: "Common causes"
  - id: fix
    label: "Fix the limit"
  - id: reproduce
    label: "Reproduce safely"
  - id: prevent
    label: "Prevent recurrence"
  - id: related-errors
    label: "Related errors"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

Agentforce Vibes chat or Agentforce Builder Preview was working in your Developer Edition org, Trailhead Playground, or trial, and now even a short request fails.

## Which Agentforce limit did I hit?
{: #identify-limit}

If Agentforce Vibes used up its trial, restore access through an eligible Flex Credits or unmetered entitlement. A Builder rate limit clears when the applicable window resets. Start by identifying which screen or API returned the failure. [Vibes FAQ](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-faqs.html) · [Winter ’27 release note](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein_models_new_limits_free_trial.htm&language=en_US&type=5)

- **Agentforce Vibes trial.** Salesforce documents **110 requests or 1.5 million tokens per org**, whichever comes first. The one-month trial starts with the first request and never refreshes. A teammate can consume the shared allowance before you use Vibes yourself. [Vibes FAQ](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-faqs.html) · [Trailhead licensing unit](https://trailhead.salesforce.com/pt-BR/content/learn/modules/agentforce-model-switching-and-monetization/learn-about-agentforce-vibes-licensing)
- **Agentforce Builder and embedded model usage.** The updated Winter ’27 note lists org-level limits of **1,000 requests per hour, 5 million tokens per hour, and 1 million tokens per minute**. The rollout began the week of **October 5, 2026**. Free and trial orgs lose access to models classed as Advanced Prompts. Features with dedicated rules, including Vibes and its allowlisted Opus models, keep their own limits. [Winter ’27 release note](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein_models_new_limits_free_trial.htm&language=en_US&type=5) · [Large language model limits](https://help.salesforce.com/s/articleView?id=ai.generative_ai_llm_limits.htm&language=en_US&type=5)
- **Direct Models API calls.** The same release note separately lists **5 requests per minute and 100 tokens per minute**. The Models API developer guide still lists **150 generation requests per hour, 750,000 tokens per hour, and 100,000 tokens per minute** as free and trial defaults. The two sources give different figures. Use the updated release note for Builder. For an API incident that persists, capture the calling method and response so Salesforce can confirm which limit applies. [Winter ’27 release note](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein_models_new_limits_free_trial.htm&language=en_US&type=5) · [Models API rate limits](https://developer.salesforce.com/docs/ai/agentforce/guide/models-api-rate-limits.html)

Salesforce documents **“Something went wrong. Try again”** for usage-limit pauses in Salesforce Suites. The generic message alone cannot tell you which counter tripped. Salesforce’s current Vibes docs confirm the limits and recovery options. They do not confirm **“Usage limit reached”** as a standard banner or the older **50 Pro requests per day** instructions and automatic Core fallback. [Salesforce Suites usage limits](https://help.salesforce.com/s/articleView?id=xcloud.suites_agentforce_considerations.htm&language=en_US&type=5) · [Vibes usage and billing](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-admin-billing.html)

## Why does Agentforce stop accepting requests?
{: #causes}

Agentforce can pause requests when the org exhausts a trial allowance or exceeds a rate window. A missing entitlement, an unavailable model, or a conversation that exceeds its context limit can look similar.

| Cause | How to confirm | Fix |
| --- | --- | --- |
| Vibes trial exhausted or expired | Confirm the org’s first use date and whether even a fresh, short request fails across trial users. Check any usage notice shown. | Set up a qualifying Flex Credits entitlement or an unmetered add-on in an eligible org. |
| Vibes premium allocation exhausted | A premium model stops responding while an Included model still works for the same unmetered user. Check the plan and any reset time shown. | Use an Included model, wait for the premium reset, or deliberately move the user to metered Flex access. |
| Builder rate window exceeded or model unavailable | Several short previews fail after a burst, or the affected action uses an Advanced Prompt model that the org can no longer select. | Pause traffic and retry after the applicable window. Select a supported model for the failing action. |
| Vibes entitlement incomplete | The model selector is empty, one user lacks access, or a required permission set license is missing. | Enable Einstein and Vibes, verify the license, and assign the permission set. Verify Flex Credits where available. |
| Temporary Agentforce service throttle | API calls return `RATE_LIMIT_EXCEEDED` during a burst, especially when clients share credentials. | Pause, increase the delay between retries, and reduce concurrency. |
| Conversation context or per-turn limit | A fresh chat works, or a multi-action turn stops midway while simple turns still run. | Start a fresh conversation, trim action output, or split the workflow into smaller turns. |

## How do I get Agentforce Vibes or Builder working again?
{: #fix}

Restore an exhausted Vibes trial through licensing and give a temporary Builder throttle time to clear. Use the exact failing surface and a single short test to verify recovery. The allowance fix is configuration only.

### Replace repeat submissions with one controlled test

A bad diagnostic pattern is to keep resubmitting a full chat history or a prompt grounded in every record and attachment. Each attempt adds load, and a failure tells you little about the cause.

For Vibes, record the selected model, open a fresh chat, and submit one request without attachments. For Builder, open **Agentforce Studio → Agents → your agent → Preview → Simulate**. Use a short, known read-only request appropriate for that agent. A basic Vibes prompt you can paste is:

```text
Explain what a Salesforce permission set does in one sentence.
```

If the fresh chat works, reproduce the original failure once with the smallest relevant input. If short tests still fail after the expected reset, capture the time and time zone, org ID, model, and failure text. In Builder, open **Trace** to identify the failing action or model step. For an API request, preserve its status, error code, and trace ID if present. [Test your agent in Builder](https://help.salesforce.com/s/articleView?id=ai.agent_test_in_builder.htm&language=en_US&type=5) · [Agentforce service errors](https://developer.salesforce.com/docs/ai/agentforce/guide/error-ref-common.html)

### 1. Confirm that the Vibes trial ended and restore access

Open **Setup → Company Information** to confirm the org and edition. Check the first use date with the team and save any Vibes usage notice. Salesforce does not document a universal Setup counter for the Developer Edition trial. If you cannot tell whether requests, tokens, or expiry ended the trial, ask Salesforce to confirm the account state using the org ID and failure time. Waiting another month will not restart the promotion. Have your Salesforce account team confirm an eligible org and entitlement if the current org cannot be provisioned. [Vibes FAQ](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-faqs.html) · [Vibes license setup](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-entitlement-setup.html)

### 2. Recover from a Vibes premium model cap

Click the model name at the bottom left of Vibes chat and choose a model available under your Included access. For metered usage, get billing approval, confirm the user’s Flex entitlement, and remove the custom unmetered permission set to move the user to Flex billing. Keep **Agentforce Developer and Admin Tools** assigned. Vibes does not automatically fall back to Flex billing. [Vibes model selection](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-model-selection.html) · [Vibes license setup](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-entitlement-setup.html)

The billing guide lists **3,600 requests or 50 million tokens per user per org**, resetting every **30 days after first use**. The FAQ still lists **2,500 requests or 36 million tokens per org** for older premium models. Confirm the allowance that applies to your plan with Salesforce if the org’s usage notice and the published figures disagree. [Vibes usage and billing](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-admin-billing.html) · [Vibes FAQ](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-faqs.html)

### 3. Clear a Builder rate window or fix an unavailable model

Pause scheduled tests and other generation traffic. If the evidence points to the minute window, wait a minute and run one small preview. If the hourly limit is plausible, allow an hour from the last burst before testing again. If normal traffic repeatedly hits the ceiling, give your Salesforce account executive the org ID, affected surface, and measured volume when requesting a limit review. [Winter ’27 release note](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein_models_new_limits_free_trial.htm&language=en_US&type=5) · [Models API rate limits](https://developer.salesforce.com/docs/ai/agentforce/guide/models-api-rate-limits.html)

If only one action fails, use **Preview → Trace** to identify the action. If it calls a prompt template, open **Setup → Prompt Builder**, open the template, and save a new version. Under the model settings, choose an available model supported for that org and prompt type. Preview with representative inputs, activate the corrected version, and rerun the agent preview. If the reasoning engine itself is affected, review **Setup → Einstein Audit, Analytics, and Monitoring Setup → Select the Model for Agentforce**. The default selection on that page applies across agents, so test the affected agents after a change. [Troubleshoot Prompt Builder](https://help.salesforce.com/s/articleView?id=ai.prompt_builder_troubleshoot.htm&language=en_US&type=5) · [Select Agentforce model option](https://help.salesforce.com/s/articleView?id=ai.agent_setup_select_model_provider.htm&language=en_US&type=5)

### 4. Repair the Vibes entitlement chain

In **Setup → Einstein Setup**, turn on Einstein if needed. Search Setup for **Agentforce Vibes Extension** and verify that it is enabled. Open **Setup → Company Information → Permission Set Licenses** and look for **Agentforce Platform Developer and Admin**. If the license is missing, verify provisioning with Salesforce. Then assign **Agentforce Developer and Admin Tools** from **Setup → Permission Sets → Manage Assignments → Add Assignments** on that permission set. Where Digital Wallet is available, open **App Launcher → Digital Wallet → Consumption Cards** and check the **Flex Credits** card and its last processed time. [Vibes admin setup](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-admin-settings.html) · [Vibes license setup](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-entitlement-setup.html) · [Digital Wallet usage](https://help.salesforce.com/s/articleView?id=sf.wallet_monitor_usage.htm&language=en_US&type=5)

### 5. Slow down a temporary service throttle

For the Agentforce service code `RATE_LIMIT_EXCEEDED`, Salesforce says to wait at least **10 seconds** before the first retry and increase the delay if the error recurs. Reduce the number of parallel workers if bursts keep triggering the error. If the failure persists, take the error code, trace ID, and estimated request rate to Salesforce Support. [Agentforce service errors](https://developer.salesforce.com/docs/ai/agentforce/guide/error-ref-common.html)

### 6. Reduce context or split a long turn

Reset the Builder Preview session and rerun the same short request. If the failure returns only after history grows or a large action runs, reduce the history and return only the fields the agent needs. Salesforce separately documents **eight LLM calls per user utterance**. If the agent pauses midway through a long chain of actions, divide the work between turns or consolidate deterministic steps into a single Flow action. [Long-conversation troubleshooting](https://help.salesforce.com/s/articleView?id=005232510&language=en_US&type=1) · [Per-turn LLM call limit](https://help.salesforce.com/s/articleView?id=005232513&language=en_US&type=1)

## How do I reproduce the problem safely in Developer Edition?
{: #reproduce}

Use a Developer Edition org provisioned for the feature you want to test. Reproduce the first failed request with a controlled input. Use an already affected test org for an allowance failure so you preserve the trial allowance in other orgs.

1. For Vibes, verify **Setup → Einstein Setup** and **Setup → Agentforce Vibes Extension**. Open Vibes chat in the affected org and send the single short prompt above. Record the result, selected model, and any usage or expiry notice.
2. For Builder, verify **Setup → Agentforce Agents** is enabled. Open the draft agent from the **Agents** page in **Agentforce Studio**. Choose **Preview → Simulate** and send a known read-only request once while the issue is occurring. Record the result and inspect **Trace**.
3. For a suspected rate limit, repeat the same request once after the applicable window. Recovery after the pause supports the throttle diagnosis. If the org has fresh capacity, the same procedure establishes a baseline for a later incident without burning through the allowance. [Vibes admin setup](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-admin-settings.html) · [Enable Agentforce](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-agentdev-overview.html) · [Builder testing modes](https://help.salesforce.com/s/articleView?id=ai.agent_preview_and_test.htm&language=en_US&type=5)

## How do I prevent Agentforce token limit errors?
{: #prevent}

Keep a record of the shared Vibes trial start date, and stagger Builder test runs that use the same org. For metered Vibes, monitor the Flex Credits balance in Digital Wallet after confirming that its usage data has synced. [Vibes FAQ](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-faqs.html) · [Digital Wallet usage](https://help.salesforce.com/s/articleView?id=sf.wallet_monitor_usage.htm&language=en_US&type=5)

Use small test fixtures and filter action outputs before returning them to the model. If a client retries a request that can change records, make that operation safe to repeat first. [Salesforce integration retries and idempotency](/blog/salesforce-integration-retries-idempotency/)

## Related errors
{: #related-errors}

Match the full message and the surface that returned it before changing an Agentforce entitlement.

- `RATE_LIMIT_EXCEEDED` means the Agentforce service rejected traffic in a current rate window. Reduce concurrency and retry with increasing delays. [Salesforce service error reference](https://developer.salesforce.com/docs/ai/agentforce/guide/error-ref-common.html)
- `REQUEST_LIMIT_EXCEEDED` with HTTP 403 on a Salesforce Platform API call can signal the org’s daily API protection limit. Check Platform API consumption over the preceding 24 hours. [Salesforce API usage monitoring](https://developer.salesforce.com/blogs/2024/11/api-limits-and-monitoring-your-api-usage)
- **“Prompt size exceeds the token limit for when PII is enabled. Please reduce prompt size”** means the Prompt Builder input is too large for that Trust Layer path. Reduce the grounded input and preview again. [Salesforce Help](https://help.salesforce.com/s/articleView?id=002723590&language=en_US&type=1)
- **“Something went wrong. Refresh conversation and try again.”** in Lightning Employee Agent chat can indicate missing agent access. Check **Setup → Permission Sets or Profiles → the assigned permission set or profile → Enabled Agent Access**. Add the intended agent if required. [Salesforce Help](https://help.salesforce.com/s/articleView?id=005104787&language=en_US&type=1)

## Official sources
{: #official-sources}

Salesforce’s Winter ’27 release note gives the updated org-level Builder figures. The Vibes developer guide documents the separate trial and paid entitlements. Sources checked December 11, 2026.

- Changes effective the week of October 5, 2026, with the limits updated the following week. [Winter ’27 release note](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein_models_new_limits_free_trial.htm&language=en_US&type=5) · [Release note changes](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5)
- Trial scope, paid licensing, and Flex billing. [Vibes FAQ](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-faqs.html) · [Vibes usage and billing](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-admin-billing.html) · [Vibes license assignments](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-entitlement-setup.html)
- Rate-limited API responses and Builder testing. [Models API limits](https://developer.salesforce.com/docs/ai/agentforce/guide/models-api-rate-limits.html) · [Builder Preview and Trace](https://help.salesforce.com/s/articleView?id=ai.agent_test_in_builder.htm&language=en_US&type=5)

## Solution kit
{: #solution-kit}

No deployment is needed. Restore Vibes access in Setup or validate Builder recovery in Preview.

1. For metered Vibes, enable **Setup → Einstein Setup → Turn on Einstein** and **Setup → Agentforce Vibes Extension**. Under **Setup → Company Information → Permission Set Licenses**, verify **Agentforce Platform Developer and Admin**. Open **Setup → Permission Sets → Agentforce Developer and Admin Tools → Manage Assignments → Add Assignments**. Select the affected user and confirm.
2. For unmetered Vibes, keep the metered prerequisite and verify **Unmetered Platform Developer and Admin AI User** under **Permission Set Licenses**. In **Setup → Permission Sets → New**, create a permission set with that license. Under **System Permissions → Edit**, enable **Provides access to unmetered Agentforce Vibes and AI-powered developer and admin tools**, save, and assign it to the user.
3. For Builder throttling, pause traffic, wait for the affected window, then open **Agentforce Studio → Agents → your agent → Preview → Simulate** and verify one short request. If an action’s model became unavailable, correct the model in **Setup → Prompt Builder** and retest the activated template through the agent. [Vibes license assignments](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-entitlement-setup.html) · [Test your agent in Builder](https://help.salesforce.com/s/articleView?id=ai.agent_test_in_builder.htm&language=en_US&type=5)

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.
