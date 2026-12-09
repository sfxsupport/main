---
topic_research:
  source: "research"
  new_market: true
  scores: {"demand": 3, "ai_fit": 3, "gap": 3, "timely": 3}
  evidence:
    - "https://salesforce.stackexchange.com/questions/439905/how-can-i-report-on-billable-flex-credit-consumption-per-user-for-agentforce-in"
    - "https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5"
    - "https://help.salesforce.com/s/articleView?id=generative_ai_usage.htm&language=en_US&type=5"
layout: blog-post
sfx_blog: true
featured: false
title: "GenAIGatewayRequest: Sandbox Flex Credits by User"
seo_title: "GenAIGatewayRequest: Sandbox Flex Credits by User"
description: "GenAIGatewayRequest shows tokens. Use Data 360 for metering and the production Digital Wallet to report sandbox Agentforce Flex Credits by user."
date: 2026-12-09 06:15:00 +0530
last_modified_at: 2026-12-09 06:15:00 +0530
permalink: /blog/agentforce-flex-credits-per-user-sandbox-report/
primary_category: "Salesforce Troubleshooting"
series: "AI cost"
categories:
  - salesforce-ai
tags:
  - how to check flex credits salesforce
  - agentforce
  - flex credits
  - digital wallet
  - data 360
  - salesforce sandbox
reading_time: "10 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/agentforce-flex-credits-per-user-sandbox-report.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: GenAIGatewayRequest reports show tokens but not the billable usage type, units, Flex Credits, or responsible user."
proficiency: "Intermediate"
answer: "GenAIGatewayRequest records LLM requests and token counts. Use the AI Agent Generative AI Usage data model to find usage type, units, and the metering decision. For rated sandbox Flex Credits, report on TenantEnrichedUsageEvent in the production org. User ID is available only for supported standard and custom actions by authenticated Employee Agent users."
faq:
  - q: "How do I check Agentforce Flex Credits for one Salesforce sandbox?"
    a: "Open Digital Wallet in the production org. For a sandbox-specific report, use TenantEnrichedUsageEvent and filter Usage Business Env Type to Sandbox and Usage Reporting Org Id to the sandbox ID."
  - q: "Can I report Agentforce Coworker Flex Credits by user?"
    a: "Digital Wallet User ID covers authenticated Employee Agent standard and custom actions. For Coworker prompt usage, report actual credits at the available usage type or resource level. Use any available audit user ID for analysis and label per-user projections as estimates."
  - q: "Does Salesforce round prompt tokens per request or per session?"
    a: "For Flex Credit prompt types that use token blocks, Salesforce rounds up in 2,000-token blocks per gateway request using input plus output tokens. Salesforce excludes cached tokens for Agentforce Coworker and Agentforce Vibes from Flex Credit consumption."
  - q: "Why does a billable Agentforce usage row show Is Metered as false?"
    a: "Is Billable indicates that the feature intended the event to be billable. Is Metered records the final decision. Check Metering Skip Reason Code, the user’s entitlement and permissions, and the execution context."
  - q: "Does Agentforce Testing Center consume Flex Credits in a sandbox?"
    a: "Tests created and run in Agentforce Studio Testing Center are unmetered. Legacy Testing Center in Setup, Agentforce Builder chat and voice previews, and runs in Agentforce Grid are metered, subject to the applicable usage rules."
extra_css:
  - /assets/css/blog.css
toc:
  - id: what-is-missing
    label: "What the report shows"
  - id: why-credits-are-missing
    label: "Common causes"
  - id: report-flex-credits-by-user
    label: "Build the report"
  - id: diagnose-missing-usage
    label: "Diagnose missing usage"
  - id: reproduce-in-developer-edition
    label: "Safe reproduction"
  - id: prevent-forecast-errors
    label: "Forecast usage"
  - id: related-errors
    label: "Related errors"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

`GenAIGatewayRequest` reports show tokens but omit the billable usage type, units, Flex Credits, and the user responsible for the charge.

You ran an Agentforce Coworker pilot in a sandbox, grouped the Salesforce report by month and session, and now need a per-user forecast before inviting more employees. That is the reporting gap an admin raised on [Salesforce Stack Exchange](https://salesforce.stackexchange.com/questions/439905/how-can-i-report-on-billable-flex-credit-consumption-per-user-for-agentforce-in).

## What does a GenAIGatewayRequest report show?
{: #what-is-missing}

`GenAIGatewayRequest` is the LLM Gateway audit record. A Lightning report built on it can show requests, sessions, models, and tokens. Use the AI Agent Generative AI Usage data model for the metering decision and Digital Wallet for credits consumed. [Gateway audit data model](https://help.salesforce.com/s/articleView?id=sf.generative_ai_feedback_data_model.htm&language=en_US&type=5), [AI usage data model](https://help.salesforce.com/s/articleView?id=ai.generative_ai_usage_data_model.htm&language=en_US&type=5).

Salesforce began rolling out **Total LLM Tokens** in Agent Analytics and Sessions and Intents the week of November 2, 2026. The value sums usage-event tokens for a session. For credit reporting, use the rated usage events and the active Flex Credits card. [Winter ’27 release notes](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5), [Digital Wallet consumption cards](https://help.salesforce.com/s/articleView?id=sf.wallet_monitor_usage.htm&language=en_US&type=5).

## Why does GenAIGatewayRequest show tokens without Flex Credits?
{: #why-credits-are-missing}

The most common cause is a report built on gateway audit data. Missing rows in the usage data model or Digital Wallet can also come from provisioning, unmetered execution, limited user attribution, or Wallet processing.

| Cause | How to confirm | Fix |
|---|---|---|
| Gateway audit report | The report has tokens and model names. It lacks `UsageTypeCode__c` and `UsageQuantity__c`. | Query the AI Agent Generative AI Usage DMO for the metering decision. Use the Wallet DLO for rated credits. |
| Usage DMO missing or empty | The object is unavailable in the selected Query Editor workspace, or it returns zero rows after a new interaction. | Verify Data 360 provisioning, Audit and Feedback, and access to the selected data space. |
| User attribution unavailable | The Wallet row has a blank **User ID**, or the usage type falls outside the supported Employee Agent action types. | Keep the row in the sandbox total. Use the resource or session to investigate and keep unattributed credits visible. |
| Usage was skipped or unmetered | `IsBillableIndicator__c` can be true while `IsMeteredIndicator__c` is false. | Read the skip reason and verify the license, permission, runtime identity, and test surface. |
| Wrong org, card, or reporting window | The sandbox lacks the Wallet DLO, the report uses an old sandbox ID, or **Last Processed** predates the run. | Use the production org’s Wallet, check the current sandbox ID and active card, and allow time for processing. |

## How do I report Agentforce Flex Credits by user in a sandbox?
{: #report-flex-credits-by-user}

Build the credit report on `TenantEnrichedUsageEvent` in the sandbox’s home production org. Group by **User ID** and **Usage Type Developer Name**. Use Data 360 Query Editor in the org where the audit data is stored to inspect why an individual event was or was not metered. [Report usage by user ID](https://help.salesforce.com/s/articleView?id=xcloud.wallet_custom_report_userid.htm&language=en_US&type=5), [Sandbox usage routing](https://help.salesforce.com/s/articleView?id=ai.generative_ai_agent_analytics_troubleshoot.htm&language=en_US&type=5).

### Bad pattern — divide a session token total by 2,000

This query reproduces the calculation that causes the forecast to drift. `assumed_credits` divides a session total. It ignores per-request rounding, usage type, cached-token rules, and the rate-card multiplier.

```sql
SELECT
    "sessionId__c",
    SUM("totalTokens__c") / 2000.0 AS assumed_credits
FROM "GenAIGatewayRequest__dlm"
GROUP BY "sessionId__c"
LIMIT 100;
```

### Fixed pattern — read the metering decision

Open **App Launcher → Data Cloud → Query Editor**. Select or create a workspace that can access the audit data space. Paste the query and select **Run Query**. The sample returns the latest 100 usage events, including unmetered rows and rows with no user ID. [Create queries in Query Editor](https://help.salesforce.com/s/articleView?id=data.c360_a_create_queries_a_query_editor.htm&language=en_US&type=5).

```sql
SELECT
    "Id__c",
    "Timestamp__c",
    "RequestIdentifier__c",
    "AiAgentSessionId__c",
    "UserId__c",
    "GenAiGatewayFeatureName__c",
    "UsageTypeCode__c",
    "UnitTypeCode__c",
    "UsageQuantity__c",
    "PromptTotalTokenCount__c",
    "IsBillableIndicator__c",
    "IsMeteredIndicator__c",
    "MeteringSkipReasonCode__c",
    "UserContext__c"
FROM "AiAgentGenerativeAiUsage_std__dlm"
ORDER BY "Timestamp__c" DESC, "Id__c"
LIMIT 100;
```

Both SQL examples ran against local sample tables with assertions for the token calculation and returned metering fields. Run them in your Data 360 workspace to verify object access and live data.

For a gateway-backed event, look for its `RequestIdentifier__c` in the gateway table’s `gatewayRequestId__c`. Verify an exact match in your data before turning the lookup into a join. Retain unmatched usage rows because the usage DMO also records runtime events such as agent actions. For a session-level investigation, use `AiAgentSessionId__c`. Keep `UsageQuantity__c` grouped by usage type and unit type so prompt units and actions do not end up in the same total. [AI usage field definitions](https://help.salesforce.com/s/articleView?id=ai.generative_ai_usage_data_model.htm&language=en_US&type=5), [Gateway query examples](https://help.salesforce.com/s/articleView?id=005389127&language=en_US&type=1).

### Build the production report for actual sandbox credits

1. In the **sandbox**, open **Setup → Company Information** and note **Salesforce.com Organization Id**. Match it to the 18-character **Usage Reporting Org Id** stored in Wallet. A sandbox refresh changes the org ID. [Find the Salesforce org ID](https://help.salesforce.com/s/articleView?id=000006019&language=en_US&type=1), [Sandbox IDs](https://help.salesforce.com/s/articleView?id=sf.data_sandbox_servers_and_ids.htm&language=en_US&type=5).
2. In **production**, open **App Launcher → Digital Wallet → Consumption Cards**. Identify the active Flex Credits card and check **Last Processed**. The card requires **View Consumption**. [Access Digital Wallet](https://help.salesforce.com/s/articleView?id=sf.wallet_access.htm&language=en_US&type=5).
3. In production **Data Cloud → Data Spaces**, select the reporting data space. If the DLO is missing from the space, choose **Add Data → TenantEnrichedUsageEvent → Next**, set the data space filters as needed, and save. The report builder needs access to that data space and **Create and Customize Reports**. [Add a DLO to a data space](https://help.salesforce.com/s/articleView?id=data.c360_a_add_data_lake_objects_to_a_data_space.htm&language=en_US&type=5), [Report permissions](https://help.salesforce.com/s/articleView?id=xcloud.wallet_custom_report_userid.htm&language=en_US&type=5).
4. Open **Data Cloud → Reports → New Report → Data Cloud → TenantEnrichedUsageEvent → Start Report**. Set **Usage Business Env Type** to `Sandbox`, **Usage Reporting Org Id** to the sandbox ID, and **Event Time** to your pilot window. Filter **Card Name** to the matching Flex Credits card. [Sandbox filters](https://help.salesforce.com/s/articleView?id=ai.generative_ai_agent_analytics_troubleshoot.htm&language=en_US&type=5).
5. Group rows by **User ID**, then **Usage Type Developer Name**. Add **Resource ID or API Name**, **Raw Usage**, **Units Consumed**, **Is Billable**, and **Billing Status Code**. Summarize **Units Consumed** by **Sum**. **Raw Usage** is the quantity before rating. **Units Consumed** on the Flex Credits card is already in credits. Keep an all-user view with blank IDs. To report only billable consumption, exclude explicit `false` values and retain blanks. Salesforce documents both `true` and `null` as billable on this DLO. [Wallet field definitions](https://help.salesforce.com/s/articleView?id=xcloud.wallet_teue_reference.htm&language=en_US&type=5), [Summarize report data](https://help.salesforce.com/s/articleView?id=reports_builder_fields_summaries.htm&language=en_US&type=5).

## How do I diagnose missing sandbox metering or User ID?
{: #diagnose-missing-usage}

Start with one interaction and record the sandbox org ID, event time, test surface, and session or request ID. Check the usage DMO first, then look for the corresponding usage type and time window in production Digital Wallet.

1. **Tokens appear but the usage type is missing.** Run the usage DMO query and inspect `UsageTypeCode__c`. For rated rows, use **Usage Type Developer Name** from Wallet. Salesforce’s model catalog helps classify supported prompt tiers. Use the recorded event type to account for the actual feature, usage type, and entitlement. [Usage and billing](https://help.salesforce.com/s/articleView?id=generative_ai_usage.htm&language=en_US&type=5).
2. **The usage DMO is absent or empty.** In the sandbox, verify provisioning in **Setup → Data Cloud Setup Home** and check **Setup → Einstein Setup → Turn on Einstein**. Search Setup for **Einstein Audit**, open **Einstein Audit, Analytics, and Monitoring Setup**, turn on **Audit and Feedback**, and verify **Dataspace**. Generate a fresh interaction and query the same data space. Salesforce’s August 18, 2026 product post describes a roughly five-minute refresh for the usage DMO and says activity before audit collection began is not backfilled. Salesforce Help confirms the enablement requirement. [Audit and Feedback setup](https://help.salesforce.com/s/articleView?id=sf.generative_ai_feedback_enable.htm&language=en_US), [Salesforce usage DMO announcement](https://www.salesforce.com/blog/agentforce-usage-data-model/).
3. **Wallet User ID is blank.** Verify the test used an authenticated internal employee on an Employee Agent and generated `Agentforce_StandardAction` or `Agentforce_CustomAction`. Wallet documents user attribution for those two event types. For Coworker prompt rows, public Service Agents, guests, and automation, use the Wallet resource or feature for actual credits and use session or request IDs for audit investigation. An audit `UserId__c` identifies an associated user when available. It does not establish who incurred a Wallet charge. [User ID coverage](https://help.salesforce.com/s/articleView?id=xcloud.wallet_custom_report_userid.htm&language=en_US&type=5).
4. **The event is billable but unmetered.** Read `MeteringSkipReasonCode__c` and `UserContext__c`. In **Setup → Users → Users → affected user**, check **Permission Set License Assignments** and **Permission Set Assignments**. Verify **Unmetered User-Based AI** under **Setup → Permission Sets → assigned permission set → System Permissions**. Confirm the base user type and whether the action ran as the current user or under an automated identity. Tests created and run in **Agentforce Studio → Testing Center** are unmetered. Builder chat and voice previews, legacy Testing Center in Setup, and Agentforce Grid are metered test surfaces. Grid still meters a Studio test suite run from Grid. [User permission setup](https://help.salesforce.com/s/articleView?id=ai.generative_ai_usage_unmetered_considerations.htm&language=en_US&type=5), [Metering rules](https://help.salesforce.com/s/articleView?id=ai.generative_ai_usage_metering_logic.htm&language=en_US&type=5), [Test surface rules](https://help.salesforce.com/s/articleView?id=generative_ai_usage.htm&language=en_US&type=5).
5. **The Wallet total has not moved.** Check the active production card, event time, and current sandbox ID. Wallet generally refreshes every few hours. Initial provisioning, contract changes, or newly enabled products can take 24–48 hours to show fully. The card homepage displays whole credits, so usage below one credit may be recorded before the total moves. Contact Salesforce Support if **Last Processed** is over 48 hours old despite confirmed active usage. Use the monthly statement or invoice to resolve billing discrepancies. [Wallet processing and billing](https://help.salesforce.com/s/articleView?id=xcloud.wallet_faq_fundamentals.htm&language=en_US&type=5), [Wallet rounding](https://help.salesforce.com/s/articleView?id=xcloud.wallet_faq_entitlements.htm&language=en_US&type=5).

## How do I reproduce the reporting gap in Developer Edition?
{: #reproduce-in-developer-edition}

Use an Agentforce-enabled Developer Edition org to reproduce the request and metering views where available. Verify the rated-credit report with a real sandbox and its home production org.

1. Use the special Developer Edition org from Salesforce’s Employee Agent quick start. Create the sample agent using the project’s sample data. [Trailhead Employee Agent setup](https://trailhead.salesforce.com/content/learn/projects/quick-start-create-employee-agents-in-agentforce/enable-agentforce-and-review-default-topics-and-actions).
2. If Audit and Feedback is available, enable it before the test. Run one read-only lookup with sample data in Builder preview and note the time.
3. Run the gateway query to see the session token total. Run the usage DMO query to inspect the new event’s usage type and metering decision, if the org provisions that DMO.
4. For end-to-end validation, run one read-only Employee Agent action as an authenticated employee in the sandbox. Pick an action and user you expect to be metered under your contract. Verify the usage event and then look for the sandbox row in the home production Wallet after processing. Confirm that the row’s **User ID** matches the acting employee and that **Units Consumed** appears on the Flex Credits card. [Digital Wallet availability](https://help.salesforce.com/s/articleView?id=005465419&language=en_US&type=1), [User ID report](https://help.salesforce.com/s/articleView?id=xcloud.wallet_custom_report_userid.htm&language=en_US&type=5).

## How do I prevent errors in a sandbox Flex Credit forecast?
{: #prevent-forecast-errors}

Forecast from observed usage by type and apply the rate card and entitlements that will govern production. Keep measured sandbox credits and estimated production credits in separately labeled report columns.

- **Round prompts per request.** For prompt types billed in blocks, add input and output tokens, apply the feature’s caching rule, then round up in 2,000-token blocks for each gateway request. Two eligible requests at 1,001 tokens each use two prompt units. For Coworker and Agentforce Vibes, Salesforce excludes cached tokens from Flex Credit consumption. When the gateway report lacks the cache breakdown, use observed metering or Wallet data for the pilot. [Flex Credits usage rules](https://help.salesforce.com/s/articleView?id=ai.usage_flex_credits.htm&language=en_US&type=5).
- **Count actions as actions.** Standard and custom text actions use one action unit per call when metered, regardless of token count. Apply the multiplier for the recorded usage type to raw units when forecasting. For actuals, sum Wallet **Units Consumed** on the Flex Credits card directly. [Flex Credits usage rules](https://help.salesforce.com/s/articleView?id=ai.usage_flex_credits.htm&language=en_US&type=5), [Agentforce rate cards](https://www.salesforce.com/agentforce/rates/).
- **Measure the production path.** Match the pilot’s channel, runtime identity, and action mix to the expected rollout. Review the production contract and entitlements before projecting charges. Keep unattributed usage in the overall forecast and show how much of the pilot total has a Wallet user ID. [Metering and execution context](https://help.salesforce.com/s/articleView?id=ai.generative_ai_usage_metering_logic.htm&language=en_US&type=5).

For a concrete pilot workload, see [A Production-Safe Salesforce AI Case Summary Pattern](/blog/salesforce-ai-case-summary-human-review/).

## Related errors
{: #related-errors}

Missing Wallet objects in a sandbox usually point to org routing. A flat balance can also result from processing delay or rounding.

- **No Consumption Cards Available.** Open Digital Wallet in the production org and verify **View Consumption**. [Digital Wallet access issue](https://help.salesforce.com/s/articleView?id=005465419&language=en_US&type=1).
- **Sandbox usage is missing from the dashboard.** Query the home org’s `TenantEnrichedUsageEvent` and filter by the sandbox’s current org ID. [Sandbox observability troubleshooting](https://help.salesforce.com/s/articleView?id=ai.generative_ai_agent_analytics_troubleshoot.htm&language=en_US&type=5).
- **Credits Consumed stays at zero after a small run.** Inspect **Units Consumed** on the event rows and check **Last Processed** before using the card total. [Wallet credits and entitlements](https://help.salesforce.com/s/articleView?id=xcloud.wallet_faq_entitlements.htm&language=en_US&type=5).

## Official sources
{: #official-sources}

Salesforce Help documents the usage DMO, the Wallet report, and the sandbox routing rules. References checked December 9, 2026.

- November 2026 session-level token rollout. [Winter ’27 Agentforce release notes](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5).
- Usage types, measurements, and testing surfaces. [Agentforce and generative AI usage and billing](https://help.salesforce.com/s/articleView?id=generative_ai_usage.htm&language=en_US&type=5).
- Usage event fields and example queries. [AI Agent Generative AI Usage Data Model](https://help.salesforce.com/s/articleView?id=ai.generative_ai_usage_data_model.htm&language=en_US&type=5).
- Rated credits and the employee attribution limit. [Wallet DLO reference](https://help.salesforce.com/s/articleView?id=xcloud.wallet_teue_reference.htm&language=en_US&type=5), [Report on usage by User ID](https://help.salesforce.com/s/articleView?id=xcloud.wallet_custom_report_userid.htm&language=en_US&type=5).

## Solution kit
{: #solution-kit}

The fix uses Salesforce configuration, a saved Data 360 SQL query, and a production report. No deployment is needed.

1. **Sandbox Setup → Einstein Setup**. Verify Einstein and Data 360 provisioning.
2. **Sandbox Setup → Einstein Audit, Analytics, and Monitoring Setup**. Enable **Audit and Feedback** and select the audit data space.
3. **Data Cloud → Query Editor**. Save the metering query in a workspace with access to the audit data space.
4. **Production Data Cloud → Data Spaces → Add Data**. Add `TenantEnrichedUsageEvent` to the reporting data space.
5. **Production Data Cloud → Reports → New Report**. Save the Wallet report with the sandbox ID, event window, and Flex Credits card filters. Group by **User ID** and **Usage Type Developer Name**. Sum **Units Consumed**.

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.
