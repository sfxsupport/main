---
topic_research:
  source: "research"
  new_market: true
  scores: {"demand": 2, "ai_fit": 3, "gap": 3, "timely": 1}
  evidence:
    - "https://salesforce.stackexchange.com/questions/439905/how-can-i-report-on-billable-flex-credit-consumption-per-user-for-agentforce-in"
    - "https://www.salesforce.com/en-us/wp-content/uploads/sites/4/assets/pdf/agentforce/Flex-Credits-Rate-Card-11.3.2026.pdf?bc=OTH"
layout: blog-post
sfx_blog: true
featured: false
title: "Report Agentforce Sandbox Flex Credits by User"
seo_title: "Agentforce Sandbox Flex Credits by User: Fix"
description: "Cannot report Agentforce sandbox Flex Credits by user? Build the report in production from TenantEnrichedUsageEvent and filter sandbox usage."
date: 2026-12-05 09:45:00 +0530
last_modified_at: 2026-12-05 09:45:00 +0530
permalink: /blog/agentforce-sandbox-flex-credit-usage-per-user/
primary_category: "Salesforce Troubleshooting"
series: "AI cost"
categories:
  - salesforce-ai
tags:
  - "agentforce flex credit usage per user sandbox"
  - agentforce
  - flex-credits
  - digital-wallet
  - data-cloud
  - salesforce-sandbox
reading_time: "10 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/agentforce-sandbox-flex-credit-usage-per-user.jpg
image_alt: "SFX Salesforce Troubleshooting banner for the problem: an administrator cannot see billable Agentforce Flex Credit consumption by user in a sandbox."
proficiency: "Intermediate"
answer: "Sandbox Agentforce Flex Credit usage is not reported from the sandbox itself. Open Data Cloud in the production entitlement org, report on TenantEnrichedUsageEvent, filter Usage Business Env Type to Sandbox and the reporting org ID, then group by User ID. User attribution works only for authenticated Employee Agent standard and custom action events."
faq:
  - q: "Can Digital Wallet report Agentforce Flex Credits by user?"
    a: "Yes, for authenticated internal employees using an Agentforce Employee Agent. Group TenantEnrichedUsageEvent by User ID; the field is not populated for external customers, guests, automation users, or public-facing Service Agent participants."
  - q: "Where can I see Agentforce sandbox Flex Credit usage?"
    a: "Open Digital Wallet or Data Cloud in the production entitlement org, where Salesforce records sandbox consumption."
  - q: "Why is User ID blank in my Agentforce consumption report?"
    a: "User ID is populated only for Employee Agent standard and custom action events created by authenticated internal employees. Other agent types and identities require resource, feature, action, or environment-level analysis instead."
  - q: "Are Agentforce actions cheaper in a sandbox?"
    a: "The Flex Credits Rate Card updated November 30, 2026 lists a multiplier of 16 for standard and custom actions in sandbox environments, compared with 20 in production. Confirm the rate card and contract that apply to your org."
  - q: "Does Agentforce Testing API consume Flex Credits?"
    a: "As of Summer ’26, the Testing API does not consume Flex Credits or Einstein Requests. Data 360 queries performed during testing can still consume Data 360 credits."
extra_css:
  - /assets/css/blog.css
toc:
  - id: what-it-means
    label: "What the problem means"
  - id: causes
    label: "Common causes"
  - id: working-report
    label: "Working report"
  - id: fix
    label: "Fix it step by step"
  - id: reproduce
    label: "Reproduce safely"
  - id: prevent
    label: "Prevent reporting gaps"
  - id: related-errors
    label: "Related errors"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

There is no Salesforce error message here. The problem is that an administrator cannot see billable Agentforce Flex Credit consumption by user in a sandbox.

This problem appears while an administrator evaluates an Employee Agent in a sandbox and tries to estimate what each user's agent actions cost before a wider rollout. This report covers the two Agentforce action usage types only. Other usage, such as Data 360 querying, is billed on separate rate-card lines.

## What does being unable to report Agentforce sandbox Flex Credits by user mean?
{: #what-it-means}

Metered sandbox usage is recorded in the production org, not in the sandbox. When the report shows nothing, the administrator is usually looking in the wrong org or data source, the events have no user identifier, or the test ran on a path where agent actions are unmetered.

Digital Wallet is not available inside a sandbox. Salesforce tracks sandbox consumption in the production environment that owns the entitlement. Open Digital Wallet or Data Cloud in that production org.

For supported Employee Agent usage, the authoritative reporting source is the `TenantEnrichedUsageEvent` Data Lake Object, or DLO. Its `User ID` field contains the 18-character, `005`-prefix ID of the person who performed an action.

Salesforce documents an important boundary. `User ID` is populated only when an authenticated internal employee uses an Agentforce Employee Agent. It currently applies to these usage types:

- `Agentforce_StandardAction`
- `Agentforce_CustomAction`

The field does not identify external customers, guest users, automation or agentic users, or people using public-facing Service Agents. A blank `User ID` for those events is expected. It is not a permissions error.

`GenAIGatewayRequest` is useful for request, session, model, and token analysis. It is not the billing record. Token totals do not reliably reproduce Flex Credit charges because Agentforce actions are metered by actions, not by prompt or total token count.

The official [Flex Credits Rate Card updated November 30, 2026](https://www.salesforce.com/en-us/wp-content/uploads/sites/4/assets/pdf/agentforce/Flex-Credits-Rate-Card-11.3.2026.pdf?bc=OTH) lists these Agentforce action multipliers:

| Usage type | Production multiplier | Sandbox multiplier |
|---|---:|---:|
| Standard Action | 20 | 16 |
| Custom Action | 20 | 16 |

The sandbox multiplier applies to pre-production environments, including sandboxes and scratch orgs. Other usage types have different rules. Always use the rate card and contract applicable to the reporting period.

## Why does Agentforce Flex Credit usage per user fail in a sandbox?
{: #causes}

Most failures come from reporting inside the sandbox or assuming every billable event has a user dimension. Confirm the environment and event type before changing permissions.

| Cause | How to confirm | Fix |
|---|---|---|
| You are looking inside the sandbox | `TenantEnrichedUsageEvent` in the sandbox has no records; Salesforce says to check the DLO in production | Open the production entitlement org and report on `TenantEnrichedUsageEvent` |
| You used `GenAIGatewayRequest` | The report shows tokens and sessions but not rated credits | Use `Units Consumed`, `Usage Type Developer Name`, and billing fields from `TenantEnrichedUsageEvent` |
| The report lacks sandbox filters | Production, sandbox, and scratch-org events appear together | Filter `Usage Business Env Type` to `Sandbox` and `Usage Reporting Org ID` to the target sandbox |
| The event is outside supported user attribution | `User ID` is blank for guests, automation, Service Agents, or external users | Report by agent, action, feature, resource, or environment; do not present an inferred user as billed attribution |
| Access or provisioning is missing | Digital Wallet, the DLO, or Data Cloud reports cannot be opened | Assign `View Consumption`, report permissions, tab access, and Data Cloud data-space access in production |
| Usage has not finished processing | The test occurred after the card’s last processed time | Wait for the next processing cycle and check again |
| The test path is unmetered | Testing API or Testing Center in Agentforce Studio produced no Flex Credit event | Use the lack of Flex Credit consumption as expected behaviour; Data 360 queries may still consume Data 360 credits |
| Licensing changes the billing result | An eligible user has an unmetered entitlement, or a sandbox permission set is missing | Verify the user’s licence and permission-set assignment; run sandbox licence sync when required |

Salesforce updates Digital Wallet consumption multiple times per day, but processing can take longer. If the Monthly Account Summary and the invoice disagree, Salesforce says the invoice prevails.

## What is the working Agentforce sandbox Flex Credit report?
{: #working-report}

Build one Data Cloud report in the production entitlement org. Group it by `User ID`, then restrict it to the target sandbox and the two Employee Agent action usage types.

### Bad pattern: estimate billing from gateway tokens

A report based on `GenAIGatewayRequest` commonly uses:

```text
Group: Session ID
Measures: Prompt Tokens, Total Tokens, Record Count
```

That report answers how much model traffic occurred. It does not answer how many rated Agentforce action credits Salesforce recorded.

Do not divide tokens into 2,000-token blocks or map model names to a guessed usage type. Salesforce documents that every standard action in a text conversation is currently metered as one standard action regardless of the number of tokens processed.

### Fixed pattern: report rated consumption events

Use this report definition as the configuration checklist:

```text
Org:
  Production org that owns the Digital Wallet entitlement

Report source:
  Data Cloud > TenantEnrichedUsageEvent

Filters:
  Usage Business Env Type = Sandbox
  Usage Reporting Org ID = <18-character sandbox org ID>
  Usage Type Developer Name =
    Agentforce_StandardAction
    OR Agentforce_CustomAction
  User ID != blank
  Is Billable != False
  Event Time = your reporting period

Group rows:
  User ID

Columns:
  Event Time
  User ID
  Usage Type Developer Name
  Resource ID or API Name
  Raw Usage
  Multiplier
  Units Consumed
  Is Billable
  Billing Status Code

Measure:
  Sum of Units Consumed
```

`Units Consumed` is the rated entitlement consumption. `Raw Usage` is the quantity before the multiplier. `Multiplier` shows the multiplier applied to that usage event.

Salesforce defines `Is Billable` unusually: `false` means non-billable, while `true` or `null` can represent billable usage. Use `Billing Status Code` to understand a non-billable event. Do not filter only for `Is Billable = true` unless you have confirmed that doing so does not discard billable `null` records.

To display names, departments, or cost centres, ingest the standard `User` object through the Salesforce CRM connector and join it to the DLO on `User ID`. Salesforce warns that this enrichment can incur Data Cloud costs. The base DLO report itself does not incur report-building consumption.

There is no Apex class, Flow, trigger, or metadata API component that should calculate these credits. Reimplementing the rate card in Apex would create an estimate that can drift from the billed event data.

## How do I fix Agentforce sandbox Flex Credit reporting by user?
{: #fix}

Open the production entitlement org, grant the required access, and create a filtered Data Cloud report on `TenantEnrichedUsageEvent`. Use the following sequence to isolate each failure.

### 1. Confirm the production home org

Log in to the production org associated with the Agentforce entitlement.

Go to:

```text
App Launcher > Digital Wallet
```

Salesforce documents Digital Wallet as available in Lightning Experience for Enterprise, Performance, and Unlimited Editions.

Open the relevant consumption card. Confirm that the card includes activity from the test period. Check its last processed time before concluding that usage is missing.

### 2. Confirm the sandbox org ID

In the sandbox, open the Developer Console Query Editor, or use the Salesforce CLI, and run:

```sql
SELECT Id FROM Organization
```

The query returns the 18-character Organization ID. The Company Information page in Setup shows only the 15-character ID. Use the 18-character value for the production report’s `Usage Reporting Org ID` filter.

Do not filter with the production entitlement org ID. `Entitlement Org ID` identifies the org holding the credits. `Usage Reporting Org ID` identifies the org that triggered the billed usage.

### 3. Grant Digital Wallet access

In production, go to:

```text
Setup > Users > Permission Sets
```

Open the permission set assigned to the administrator. Under System Permissions, grant `View Consumption`.

The administrator also needs `Create and Customize Reports`. For Data Cloud reports, Salesforce also lists `Allow Access to View Reports in Data Cloud Reporting` and `Allows User Access Data Cloud` in production, and the org setting **Allow users to enable Data 360 Reporting (Lightning Experience Only)** must be on. If access is through the Your Account app, Salesforce requires `Manage Billing` or the Your Account App admin user permission set.

Confirm that the Digital Wallet and Data Cloud tabs are visible. Digital Wallet reporting needs a Data 360 license in the production org. Confirm that the administrator can access the data space containing `TenantEnrichedUsageEvent`.

### 4. Add the DLO to a data space

Before creating the report, ensure that `TenantEnrichedUsageEvent` is assigned to a data space available to the administrator. Data governance is on by default in new orgs. If it is on, create a data access policy that grants the administrator access to this DLO, or the report returns no rows.

In a sandbox the DLO has no records, even when it was copied at sandbox creation. Build the report in production.

### 5. Create the report

In the production org, go to:

```text
App Launcher > Data Cloud > Reports > New Report
```

Select the `Data Cloud` category. Choose `TenantEnrichedUsageEvent`, then select **Start Report**.

Add these filters:

1. `Usage Business Env Type` equals `Sandbox`.
2. `Usage Reporting Org ID` equals the target sandbox ID.
3. `Usage Type Developer Name` equals `Agentforce_StandardAction` or `Agentforce_CustomAction`.
4. `User ID` is not blank.
5. `Is Billable` not equal to `False`. This keeps `true` and blank rows, which Salesforce counts as billable. Check that blank rows still appear before you rely on the total.
6. `Event Time` within your test period.

Group rows by `User ID`. Add `Usage Type Developer Name`, `Resource ID or API Name`, and `Units Consumed`. Summarise `Units Consumed` by sum.

Run and save the report.

### 6. Investigate blank users separately

Remove only the `User ID is not blank` filter and keep the others. Compare the attributed total with this total for the same sandbox, period, and action types.

If the difference contains Service Agent, guest, external-user, or automation activity, Salesforce does not provide supported user attribution for those events. Report the unattributed amount separately.

Do not join gateway sessions to people and describe the result as authoritative billing attribution. Such a join can be an operational estimate, but Salesforce’s billed DLO does not confirm that relationship for unsupported identities.

### 7. Check the test path and licence

Agentforce Builder previews, Agentforce Grid, sandboxes, and Testing Center in Setup are metered.

Testing created and run from Testing Center in Agentforce Studio is unmetered for Flex Credits and Einstein Requests. As of Summer ’26, the Testing API is also unmetered for both. Data 360 queries run during those tests can still consume Data 360 credits.

Check whether the user has an eligible unmetered-user licence and the required permission-set assignment. If the entitlement exists in production but not in the sandbox, Salesforce’s Agentforce FAQ says to run a licence sync with production.

For rollout governance beyond billing, use the guardrail approach in [Salesforce + AI for lead qualification](/blog/salesforce-ai-lead-qualification-guardrails/) and the human-review pattern in [A production-safe Salesforce AI case summary](/blog/salesforce-ai-case-summary-human-review/).

## How do I reproduce Agentforce sandbox consumption safely?
{: #reproduce}

Use a licensed Agentforce sandbox connected to the production entitlement org. A standalone Developer Edition org cannot reproduce the complete production Digital Wallet reporting path without the required entitlement, Data Cloud setup, and supported Agentforce features.

1. Record the sandbox organization ID.
2. Choose one authenticated internal test user.
3. Confirm that the user is interacting with an Employee Agent.
4. Record the start time.
5. Run one prompt that invokes one known standard or custom action.
6. Record the agent and action API names.
7. Wait until Digital Wallet processes the event.
8. Run the production DLO report with the sandbox, time, usage-type, and user filters.
9. Confirm the event’s `Raw Usage`, `Multiplier`, and `Units Consumed`.
10. Repeat with a second internal user and confirm that the groups remain separate.

Do not create repeated billable actions solely to make the number larger. One controlled event per user is enough to validate attribution.

Use Testing API or Testing Center in Agentforce Studio when the goal is agent-quality testing without Flex Credits for agent actions. Data 360 queries those tests run can still consume credits. Use a metered sandbox interaction only when the goal is to validate the billing telemetry itself.

## How do I prevent Agentforce Flex Credit attribution gaps?
{: #prevent}

Standardise the report and test process before expanding Employee Agents, and estimate other usage types, such as Data 360 querying, separately. Separate supported user attribution from activity that Salesforce records without a user ID.

- Save one production report per sandbox or use a required sandbox-org filter.
- Include environment, reporting org ID, usage type, resource, billable status, and processed time in exports.
- Keep blank-user events visible in a separate report instead of discarding them.
- Compare consumption over equal test windows.
- Record which tests used Builder, Grid, Setup Testing Center, Studio Testing Center, or Testing API.
- Verify licence and permission-set assignments after every sandbox refresh.
- Recheck the current rate card before forecasting production.
- Reconcile forecasts with the monthly statement.
- Ask Salesforce Support to investigate unexplained billed events before using an estimate for internal chargeback.

For a broader view of Agentforce architecture and operations, read [Agentforce interview questions and answers](/blog/agentforce-interview-questions-answers/).

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.

## What errors are related to Agentforce Flex Credit reporting?
{: #related-errors}

Five nearby symptoms look like missing Flex Credit data but have other causes. None of them proves that consumption was not recorded:

- **Consumption cards are missing:** the user may lack `View Consumption`, tab visibility, Data Cloud access, or a supported entitlement.
- **User ID is blank:** the event may not come from an authenticated internal employee using an Employee Agent.
- **Data failed to load. Try again later.:** Salesforce documents this message for missing access in Digital Wallet License Utilization. It is not a confirmed per-user Flex Credit attribution error.
- **Agent Analytics ingest fails:** observability ingestion and Digital Wallet billing reporting are separate paths.
- **No credits appear after a test:** processing may be incomplete, or the test may have used an unmetered Testing API or Studio Testing Center path.

## What are the official sources for Agentforce Flex Credit reporting?
{: #official-sources}

Salesforce documents per-user Flex Credit reporting across nine pages: the DLO report, its fields, access, rates, and testing exceptions.

- [Create a Report on Usage by User ID](https://help.salesforce.com/s/articleView?id=xcloud.wallet_custom_report_userid.htm&language=en_US&type=5), accessed December 5, 2026.
- [TenantEnrichedUsageEvent Data Lake Object](https://help.salesforce.com/s/articleView?id=xcloud.wallet_teue_reference.htm&language=en_US&type=5), accessed December 5, 2026.
- [Access Digital Wallet](https://help.salesforce.com/s/articleView?id=xcloud.wallet_access.htm&language=en_US&type=5), accessed December 5, 2026.
- [Monitor Usage for Consumption-Based Products](https://help.salesforce.com/s/articleView?id=sf.wallet_monitor_usage.htm&language=en_US&type=5), accessed December 5, 2026.
- [Agentforce and Generative AI Usage and Billing](https://help.salesforce.com/s/articleView?id=ai.generative_ai_usage.htm&language=en_US&type=5), accessed December 5, 2026.
- [Flex Credits Billable Usage Types](https://help.salesforce.com/s/articleView?id=ai.usage_flex_credits.htm&language=en_US&type=5), accessed December 5, 2026.
- [Testing API considerations](https://developer.salesforce.com/docs/ai/agentforce/guide/testing-api-considerations.html), accessed December 5, 2026.
- [Flex Credits Rate Card 11.3.2026](https://www.salesforce.com/en-us/wp-content/uploads/sites/4/assets/pdf/agentforce/Flex-Credits-Rate-Card-11.3.2026.pdf?bc=OTH), updated November 30, 2026.
- [Agentforce FAQ](https://help.salesforce.com/s/articleView?id=005313925&language=en_US&type=1), published February 25, 2026 and accessed December 5, 2026.

## What is included in the solution kit?
{: #solution-kit}

No Apex, Flow, custom object, or deployable metadata is required. The supported fix is a production Data Cloud report, so there are no SFDX files and no deployment or Apex test commands.

Apply the configuration in this order, all in the production org that owns the entitlement:

1. Permissions: `View Consumption`, `Create and Customize Reports`, `Allow Access to View Reports in Data Cloud Reporting`, and `Allows User Access Data Cloud`, plus the org setting **Allow users to enable Data 360 Reporting (Lightning Experience Only)**.
2. Data: `TenantEnrichedUsageEvent` in a data space the administrator can use, plus a data access policy when data governance is on.
3. Report: a Data Cloud report on `TenantEnrichedUsageEvent` filtered to the sandbox's 18-character org ID, the two Agentforce action usage types, billable rows and your period, grouped by `User ID` with the sum of `Units Consumed`.
4. Check: compare the total with Digital Wallet filtered to the same sandbox, the two Agentforce action usage types and the same period. Rows with a blank `User ID` are left out of the report, so its total can be lower than Digital Wallet's.

No `sf project deploy start` command is needed. No `sf apex run test` command is needed.
