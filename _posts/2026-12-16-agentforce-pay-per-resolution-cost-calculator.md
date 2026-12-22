---
topic_research:
  source: "research"
  new_market: true
  scores: {"demand": 2, "ai_fit": 3, "gap": 3, "timely": 3}
  evidence:
    - "https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5"
    - "https://help.salesforce.com/s/articleView?id=generative_ai_usage.htm&language=en_US&type=5"
layout: blog-post
sfx_blog: true
featured: false
title: "Calculate Agentforce Pay-Per-Resolution Cost"
seo_title: "Agentforce Pay-Per-Resolution Cost Calculator"
description: "Compare Agentforce pay-per-resolution cost with Flex Credits and per-user pricing. Enter your monthly actions, billable resolutions, and seats."
date: 2026-12-16 18:14:00 +0530
last_modified_at: 2026-12-22 22:08:00 +0530
permalink: /blog/agentforce-pay-per-resolution-cost-calculator/
primary_category: "Salesforce Troubleshooting"
series: "AI cost"
categories:
  - salesforce-ai
tags:
  - flex credit calculator salesforce
  - agentforce pricing
  - pay-per-resolution
  - flex credits
  - digital wallet
  - agentforce service agent
reading_time: "10 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/agentforce-pay-per-resolution-cost-calculator.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: Buyers cannot compare the new pay-per-resolution option with Flex Credits or per-user Agentforce licensing using their own volumes."
proficiency: "Intermediate"
answer: "Compare Agentforce billing options using the same month of workload. Count billable actions across all sessions, count qualifying resolution windows, and price seats only for eligible users. At Salesforce’s USD list rates, a standard production action costs $0.10 and a production Help Agent resolution costs $2. Apply your order-form rates and credit allowance."
faq:
  - q: "How much does Agentforce pay-per-resolution cost?"
    a: "One production Help Agent resolution consumes 400 Flex Credits on Salesforce’s December 2, 2026 rate card. At the public rate of US$500 per 100,000 Flex Credits, that equals US$2 per billable resolution."
  - q: "When is pay-per-resolution cheaper than Agentforce action billing?"
    a: "At list rates, resolution billing costs less when standard or custom actions per session exceed 20 times the billable resolutions per session. At 0.60 billable resolutions per session, the two meters tie at 12 actions per session. Contract allowances and separate charges can move the break-even point."
  - q: "Does the $5 Agentforce User License include unlimited usage?"
    a: "The $5 per user per month Agentforce User License requires Flex Credits for metered employee usage. Some employee add-ons include unmetered usage for covered features."
  - q: "Can an escalated chat count as a billable Agentforce resolution?"
    a: "Yes. Salesforce documents a qualifying chat where a customer gives positive feedback before escalating and the chat still counts as one resolution. Final negative feedback makes the session unresolved."
  - q: "Why is Resolutions missing from Agentforce Builder?"
    a: "Check the org entitlement and the user's Manage AI Agents and Manage Agentforce Service Agents permissions. Help Agents created through Salesforce Go have a fixed billing mode."
extra_css:
  - /assets/css/blog.css
toc:
  - id: what-pay-per-resolution-means
    label: "What resolution billing means"
  - id: why-costs-are-hard-to-compare
    label: "Common comparison mistakes"
  - id: calculate-agentforce-cost
    label: "Calculate monthly cost"
  - id: diagnose-the-estimate
    label: "Check the inputs and settings"
  - id: reproduce-in-developer-edition
    label: "Reproduce in Developer Edition"
  - id: prevent-pricing-surprises
    label: "Keep the estimate current"
  - id: related-errors
    label: "Related errors"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

Buyers comparing Agentforce pay-per-resolution, Flex Credit action billing, and per-user licensing need a monthly estimate based on their own support volumes.

You have a month of support traffic, an estimate from the Salesforce calculator, and a quote that includes seats. The budget is due, but those numbers describe different things.

## What does Agentforce pay-per-resolution mean?
{: #what-pay-per-resolution-means}

Agentforce pay-per-resolution draws Flex Credits for qualifying outcomes. The payment unit is still a Flex Credit. The event that consumes credits changes from an action to a billable resolution.

Salesforce began rolling out the option for eligible Winter ’27 Service Agent orgs the week of November 9, 2026. The December 2 rate card lists 400 credits per production Help Agent resolution and 0 in sandbox. Standard and custom actions are 20 credits in production and 16 in sandbox. At US$500 per 100,000 credits, the production equivalents are US$2 per resolution and US$0.10 per standard or custom action. Salesforce also lists a US$2 **Conversations** SKU, which meters a different event. [Winter ’27 release notes][release] · [December 2 rate card][rate-card] · [Agentforce pricing](https://www.salesforce.com/agentforce/pricing/) · [Salesforce Help metering][usage]

Use the same audience, channel, time period, and workload in every eligible scenario. An employee seat quote and a public customer chat quote can both belong in one budget. Each covers a different workload. [Salesforce usage and billing][models] · [Agentforce Self-Service billing models][self-service]

## Why are Agentforce billing costs hard to compare?
{: #why-costs-are-hard-to-compare}

Action billing counts executions, resolution billing counts qualifying windows, and seat licensing counts eligible users. A defensible comparison starts with a separate quantity for each meter and the costs each quote covers.

| Cause | How to confirm | Fix |
| --- | --- | --- |
| Calculator template lacks a resolution input | Open **Configure** for your Agentforce use case and check whether the template accepts billable resolutions. | Copy the action estimate and add a resolution scenario for the same traffic. |
| Session volume used for both meters | Check whether actions from unresolved sessions were dropped or every chat was counted as a resolution. | Count actions across all sessions. Count billable resolutions by channel and window. |
| Seat SKU covers a different audience | Check the order form for employee, authenticated portal, or guest access. | Mark ineligible scenarios N/A. Include metered usage for hybrid seats. |
| Entitlement is missing or the draft is inactive | Check the order form, Builder permissions, and the active agent version. | Confirm entitlement, configure feedback, and activate the committed draft after sessions end. |
| List price used as the contract cost | Compare the order form with Digital Wallet and check the credit pool, expiry, and overage terms. | Apply the usable allowance and contract rates. Add applicable separate costs. |

The public Flex Credit Pricing Calculator exposes action and seat inputs. A live three-way comparison with billable resolutions could not be confirmed from the published calculator page. [Salesforce Flex Credit Pricing Calculator][calculator]

## How do I calculate Agentforce pay-per-resolution cost?
{: #calculate-agentforce-cost}

Multiply billable resolutions by the credits per resolution and the price per credit. Compare that total with billed action volume and any eligible seat quote. Apply the credit allowance and fixed charges separately to each scenario.

### Bad pattern

```apex
Decimal monthlyCost = monthlySessions * 2;
```

For 10,000 chats, that gives US$20,000 even if only 6,000 resolution windows qualify. Counting actions only on resolved chats makes the opposite mistake under action billing.

### Fixed pattern

Paste this tab-separated block into cell A1 of a spreadsheet. Replace the sample values with one month of your own usage. The seat row is an illustration for a separate, eligible employee workload with the same action volume. Use N/A for that SKU in a customer chat comparison.

```text
Plan	Metered units	Credits per unit	Usable allowance	USD per extra credit	Fixed monthly USD	Other monthly USD	Drawn credits	Monthly USD
Standard actions	20000	20	0	0.005	0	0	=B2*C2	=F2+G2+MAX(0,H2-D2)*E2
Billable resolutions	6000	400	0	0.005	0	0	=B3*C3	=F3+G3+MAX(0,H3-D3)*E3
Employee hybrid seats	20000	20	0	0.005	=200*5	0	=B4*C4	=F4+G4+MAX(0,H4-D4)*E4
```

Enter total monthly action executions in B2. If your quote has multiple action types, multiply each type by its own credit rate and sum the credits. Enter that sum in B2 and set C2 to `1`. Use the same approach for metered employee usage. For a seat SKU with unmetered coverage, enter only usage that falls outside that coverage and is actually charged in Flex Credits. Enter seat count times seat price in the fixed column. [Agentforce pricing][pricing] · [Salesforce Help metering][usage]

The sample customer workload has 10,000 chats and averages two standard actions per chat. Action billing draws 400,000 credits and costs **US$2,000**. The 6,000 billable resolution windows draw 2.4 million credits and cost **US$12,000**. In the separate employee example, 200 seats add US$1,000 to US$2,000 in metered actions, for **US$3,000**. The examples use USD list pricing and no prepaid commitments.

At these rates, one resolution costs the same as 20 standard production actions. With 0.60 billable resolutions per incoming session, the two meters tie at 12 actions per incoming session. Resolution billing costs less above that action average if allowances, fixed charges, and other costs are equal. Use billable windows per session in this calculation, including additional windows from long interactions. [December 2 rate card][rate-card] · [Agentforce pricing][pricing]

For an Apex estimate, save the next two classes and their metadata using the paths in the solution kit. The calculator accepts total credits and returns a monthly scenario total. Include the monthly share of committed or prepaid spend in `fixedCost` when comparing total cost. For an incremental estimate, use the spend and allowance still available for the workload.

`AgentforceCost.cls`

```apex
public class AgentforceCost {
    public class InvalidInputException extends Exception {}

    public static Decimal estimate(
        Decimal drawnCredits,
        Decimal availableCredits,
        Decimal pricePerExtraCredit,
        Decimal fixedCost,
        Decimal otherCost
    ) {
        for (Decimal input : new List<Decimal>{
            drawnCredits, availableCredits, pricePerExtraCredit,
            fixedCost, otherCost
        }) {
            if (input == null || input < 0) {
                throw new InvalidInputException(
                    'Enter a nonnegative value for every cost input.'
                );
            }
        }

        Decimal extraCredits = drawnCredits > availableCredits
            ? drawnCredits - availableCredits
            : 0;
        return fixedCost + otherCost + extraCredits * pricePerExtraCredit;
    }
}
```

`AgentforceCostTest.cls`

```apex
@IsTest
private class AgentforceCostTest {
    @IsTest
    static void pricesActionsAndResolutionsAtListRate() {
        Decimal actionCredits = 10000 * 2 * 20;
        Decimal resolutionCredits = 6000 * 400;
        System.assertEquals(2000.00,
            AgentforceCost.estimate(actionCredits, 0, 0.005, 0, 0));
        System.assertEquals(12000.00,
            AgentforceCost.estimate(resolutionCredits, 0, 0.005, 0, 0));
    }

    @IsTest
    static void appliesAllowanceAndOtherCharges() {
        System.assertEquals(3050.00,
            AgentforceCost.estimate(500000, 100000, 0.005, 1000, 50));
        System.assertEquals(200.00,
            AgentforceCost.estimate(1500, 1600, 0.005, 200, 0));
    }

    @IsTest
    static void rejectsNegativeUsage() {
        try {
            AgentforceCost.estimate(-1, 0, 0.005, 0, 0);
            System.assert(false, 'Expected an invalid input exception.');
        } catch (AgentforceCost.InvalidInputException error) {
            System.assert(String.isNotBlank(error.getMessage()));
        }
    }
}
```

The unit tests assert numeric return values. The calculator uses no records or DML, so org automation cannot change the test inputs. The sample arithmetic was checked locally. Apex compilation and test execution in a Salesforce org remain unverified.

## How do I check the Agentforce cost inputs and billing settings?
{: #diagnose-the-estimate}

Check the calculator template, reconcile the usage counts, then verify that the quote and active version support the meter you plan to use. Use Digital Wallet to check what the org actually consumes.

1. **Capture the action estimate.** In the public calculator, choose **Agentforce → Add Use Case → Configure**. Copy the action total and the period it covers. Normalize it to a month before entering it in the spreadsheet. The public estimate excludes Salesforce licenses, Data 360 credit costs, and implementation. [Salesforce Flex Credit Pricing Calculator][calculator]
2. **Count billable windows.** For Self-Service, the engagement minimum is two user messages and two agent replies after the welcome message. The configurable text window defaults to two hours. Final negative feedback makes the session unresolved. With no feedback, escalation determines the result for a qualifying session. Positive final feedback can still yield a resolution when the customer later escalates. Salesforce also shows a qualifying 12-minute Voice call counting as two resolutions under its 10-minute Voice windows. [Self-Service billing models][self-service] · [Help Agent billing examples][help-billing] · [Salesforce Help metering][usage]
3. **Check seat eligibility.** Match the order form to the people who open the agent. The US$5 employee User License requires metered Flex Credits. An employee add-on can cover eligible employee usage. For an authenticated Agentforce Service Portal, quote Self-Service Login using eligible login events or Self-Service Member using named members. Use the portal contract rate for that quantity. [Agentforce pricing][pricing] · [Salesforce Self-Service billing models][self-service]
4. **Verify the live billing mode.** In Lightning, open **App Launcher → Agentforce Studio → Agents** and select your Service Agent. In Agentforce Builder, use **Canvas → Explorer → Agent Settings → Billing → Resolutions**. You need **Manage AI Agents** and **Manage Agentforce Service Agents** plus a qualifying entitlement. Without the entitlement, the Billing settings are unavailable and adding `RESOLUTION_BASED` in Script view leaves action metering in place. Help Agents created through Salesforce Go have a fixed billing mode. For a changeable agent, deactivate it, wait for active sessions to finish, and edit a draft. Save the setting, configure the **Feedback Manager** to capture feedback after task completion and before transfer, then commit and activate the version. [Access Agentforce Studio][studio] · [Select a billing mode][billing-mode] · [Configure feedback prompts][feedback] · [Activate or deactivate an agent][activation]
5. **Reconcile usage and contract charges.** Open **Setup → Digital Wallet → Flex Credits** and inspect usage by type, org, and period. Use the order form for contracted credit rates, allowance expiry, and overage or top-up terms. Allocate a shared allowance once within each scenario. Salesforce includes actions and Data 360 queries run within a successfully resolved interaction in the resolution charge. Help Agent knowledge storage, indexing, and retrieval can also draw Data 360 credits where separately metered. [Digital Wallet usage][wallet] · [Salesforce Help metering][usage] · [Help Agent billing][help-billing]

## How do I reproduce the Agentforce cost mismatch in Developer Edition?
{: #reproduce-in-developer-edition}

Use synthetic volumes in Developer Edition to reproduce the difference between session-based arithmetic and resolution billing. The Apex calculator runs without an agent, a customer channel, or a billing entitlement.

Deploy the classes from the solution kit. Open **Developer Console → Debug → Open Execute Anonymous Window**, select **Open Log**, and run the following:

```apex
System.debug(10000 * 2);
System.debug(AgentforceCost.estimate(10000 * 2 * 20, 0, 0.005, 0, 0));
System.debug(AgentforceCost.estimate(6000 * 400, 0, 0.005, 0, 0));
```

The expected values are `20000`, `2000`, and `12000`. The first result treats every chat as billable. The other two price the action and resolution scenarios separately. For a feedback check, use Builder preview on a draft and test a positive response followed by a transfer request. Preview can show the configured feedback path. Salesforce excludes Builder preview from live resolution metering. [Help Agent billing][help-billing]

## How do I keep the Agentforce estimate current?
{: #prevent-pricing-surprises}

Save the source and date for every monthly quantity and contract rate. Review low, expected, and high volumes, then compare the first live month against Digital Wallet.

Track action counts on abandoned and escalated sessions as well as successful ones. Track final feedback and window duration by channel so a change in chat length or escalation behavior shows up in the estimate. Salesforce recommends checking consumption daily for the first week after a billing mode change. For pre-production action usage, see [Report Agentforce Sandbox Flex Credits by User](/blog/agentforce-sandbox-flex-credit-usage-per-user/). [Select a billing mode][billing-mode]

For a separate comparison of action and conversation billing, try the [Agentforce pricing calculator](/agentforce-pricing-calculator/). For a review of your own usage, [request a written scope and fixed quote](/services/#ai-usage-review).

## Related errors
{: #related-errors}

These Agentforce errors can interrupt a test of the workload used in your estimate. Resolve the action or template issue before using the test run to infer production usage.

- `INVOCABLE_ACTION_RESULT_LICENSE_REQUIRED` means the action requires a missing or expired license.
- `GEN_AI_COPILOT_TEMPLATES_PERMISSION_DENIED` means the caller lacks access to the agent template.
- `INVOCABLE_ACTION_RESULT_LIMIT_EXCEEDED` means the action exceeded a request size or frequency limit. [Salesforce Developer error reference][errors]

## Official sources
{: #official-sources}

Salesforce’s release notes establish the rollout date. Salesforce Help and the rate card define the billed events and multipliers. Pages checked December 16, 2026.

- [Winter ’27 Agentforce release notes][release]. The billing entry was added the week of November 9 and updated the week of November 23, 2026.
- [Flex Credits Rate Card, December 2, 2026][rate-card], [Agentforce pricing][pricing], and [Flex Credit Pricing Calculator][calculator].
- [Agentforce and Generative AI Usage and Billing][models] and [Flex Credits Billable Usage Types][usage].
- [Help Agent billing examples][help-billing], [Self-Service billing models][self-service], and [Digital Wallet usage][wallet].

## Solution kit
{: #solution-kit}

Paste the spreadsheet block to calculate costs without a Salesforce deployment. For Apex, use a Salesforce DX project and save these four files.

```text
force-app/main/default/classes/AgentforceCost.cls
force-app/main/default/classes/AgentforceCost.cls-meta.xml
force-app/main/default/classes/AgentforceCostTest.cls
force-app/main/default/classes/AgentforceCostTest.cls-meta.xml
```

Use the same XML in both `.cls-meta.xml` files.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ApexClass xmlns="http://soap.sforce.com/2006/04/metadata">
    <apiVersion>65.0</apiVersion>
    <status>Active</status>
</ApexClass>
```

From the project root, run these commands with `cost-dev` as your authenticated Developer Edition alias. [Salesforce CLI deploy reference][deploy] · [Salesforce CLI test reference][tests]

```bash
sf project deploy start --target-org cost-dev \
  --metadata ApexClass:AgentforceCost \
  --metadata ApexClass:AgentforceCostTest

sf apex run test --target-org cost-dev --class-names AgentforceCostTest \
  --result-format human --wait 10
```

[release]: https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5
[rate-card]: https://www.salesforce.com/en-us/wp-content/uploads/sites/4/assets/pdf/Flex-Credits-Rate-Card-12.2.2026.pdf
[pricing]: https://www.salesforce.com/agentforce/pricing/
[calculator]: https://www.salesforce.com/agentforce/pricing/calculator/
[models]: https://help.salesforce.com/s/articleView?id=generative_ai_usage.htm&language=en_US&type=5
[usage]: https://help.salesforce.com/s/articleView?id=ai.usage_flex_credits.htm&language=en_US&type=5
[help-billing]: https://help.salesforce.com/s/articleView?id=service.help_agent_billing.htm&language=en_US&type=5
[self-service]: https://help.salesforce.com/s/articleView?id=experience.agentforce_self_service_billing_models.htm&language=en_US&type=5
[billing-mode]: https://help.salesforce.com/s/articleView?id=ai.service_agent_resolutions_select.htm&language=en_US&type=5
[feedback]: https://help.salesforce.com/s/articleView?id=service.help_agent_configure_feedback_prompts.htm&language=en_US&type=5
[studio]: https://help.salesforce.com/s/articleView?id=ai.agent_builder_studio.htm&language=en_US&type=5
[activation]: https://help.salesforce.com/s/articleView?id=ai.agent_versions_commit.htm&language=en_US&type=5
[wallet]: https://help.salesforce.com/s/articleView?id=xcloud.wallet_monitor_usage.htm&language=en_US&type=5
[errors]: https://developer.salesforce.com/docs/ai/agentforce/guide/error-ref-agent-enablement-core.html
[deploy]: https://developer.salesforce.com/docs/platform/salesforce-cli-reference/guide/cli_reference_project_deploy_start.html
[tests]: https://developer.salesforce.com/docs/platform/salesforce-cli-reference/guide/cli_reference_apex_run_test.html
