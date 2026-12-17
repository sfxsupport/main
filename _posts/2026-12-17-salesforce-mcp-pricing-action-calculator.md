---
topic_research:
  source: "research"
  new_market: true
  scores: {"demand": 3, "ai_fit": 3, "gap": 2, "timely": 3}
  evidence:
    - "https://www.salesforce.com/news/stories/agents-pricing-packaging-update/?bc=OTH"
    - "https://www.salesforce.com/en-us/wp-content/uploads/sites/4/assets/pdf/Flex-Credits-Rate-Card-12.2.2026.pdf?bc=OTH#page=1"
layout: blog-post
sfx_blog: true
featured: false
title: "Calculate Salesforce MCP Costs From Real Tool Calls"
seo_title: "Salesforce MCP Pricing: Calculate Costs From Tool Calls"
description: "Calculate Salesforce MCP pricing from real tool calls. Apply pooled seat allowances, price autonomous actions, and check Flex Credits against Digital Wallet."
date: 2026-12-17 06:17:00 +0530
last_modified_at: 2026-12-17 06:17:00 +0530
permalink: /blog/salesforce-mcp-pricing-action-calculator/
primary_category: "Salesforce Troubleshooting"
series: "MCP"
categories:
  - salesforce-ai
tags:
  - salesforce mcp pricing
  - Agent Actions
  - Flex Credits
  - Headless Toolkit
  - Digital Wallet
  - Salesforce MCP Server
reading_time: "9 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/salesforce-mcp-pricing-action-calculator.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: Teams need to turn actual MCP usage into a budget that accounts for seat allowances, overages, and autonomous agent actions."
proficiency: "Intermediate"
answer: "Salesforce MCP pricing depends on the work a registered third-party agent performs. Counting raw calls misprices discovery, automation, and seat allowances. Apply the monthly org pool to personal actions, then budget 2 Flex Credits per Standard action and 20 per Advanced action for personal overage and all metered enterprise actions."
faq:
  - q: "How much does a Salesforce MCP tool call cost?"
    a: "There is no flat price per tool call. Once metering starts, a chargeable Standard Agent Action uses 2 Flex Credits and an Advanced Agent Action uses 20. Salesforce lists equivalents of $0.01 and $0.10 respectively."
  - q: "Can one Salesforce user use another user's unused MCP allowance?"
    a: "Yes. Eligible seats contribute to an org-wide monthly pool for personal agents. One user's activity can draw on another user's unused capacity until the pool runs out."
  - q: "Does a scheduled enterprise agent use my unused seat allowance?"
    a: "A registered enterprise agent running a company process consumes Flex Credits from its first metered action. Unused personal-agent capacity does not offset that work."
  - q: "Do failed Salesforce MCP calls consume Flex Credits?"
    a: "Salesforce excludes requests that fail because of Salesforce service conditions. Other requests can be metered according to the work Salesforce processes, even when the client reports failure."
  - q: "Does the December 2 announcement mean my org is already being charged?"
    a: "Salesforce says the new rates take effect after 30 days’ written notice. Check your org’s notice for the effective date before treating a forecast as current spend."
extra_css:
  - /assets/css/blog.css
toc:
  - id: pricing
    label: "Pricing and allowances"
  - id: causes
    label: "Why estimates differ"
  - id: calculator
    label: "Calculate monthly cost"
  - id: diagnosis
    label: "Check real usage"
  - id: reproduce
    label: "Developer Edition example"
  - id: prevention
    label: "Keep the budget accurate"
  - id: related-errors
    label: "Related errors"
  - id: sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

Your MCP client shows how many tools it called, but finance needs a monthly Salesforce cost for both employee assistants and unattended agents.

Consider a sales rep who asks for an opportunity update and a nightly agent that makes the same change. Both appear in a tool log. The rep may have included capacity, the nightly job may draw Flex Credits immediately, and a record-triggered Flow can change the price of either update.

## What does Salesforce MCP pricing mean for a monthly budget?
{: #pricing}

**After metering starts, budget 2 Flex Credits per chargeable Standard Agent Action and 20 per Advanced Agent Action.** Apply those rates to personal usage above the monthly org allowance and to enterprise-agent usage from the first action. Salesforce published equivalents of **US$0.01 and US$0.10** on December 2, 2026. [Pricing announcement](https://www.salesforce.com/news/stories/agents-pricing-packaging-update/?bc=OTH)

| Salesforce edition | Included personal Agent Actions per eligible seat per month |
|---|---:|
| Starter or Pro Suite | 200 |
| Enterprise or Unlimited | 500 |
| Core or Advanced | 5,000 |
| Max or Agentforce 1 | 12,500 |

Multiply the eligible seats in each edition by its allowance and add the results for one org. Each covered action uses one unit, including an Advanced action. The pool resets at the start of each month. Unused units expire. **Enterprise Edition** identifies a seat allowance. An **enterprise agent** runs a company process independently and draws on a different budget. [Edition allowances](https://www.salesforce.com/news/stories/agents-pricing-packaging-update/?bc=OTH) · [Salesforce Help pooling rules](https://help.salesforce.com/s/articleView?id=platform.headless_toolkit_app_meter_third_party_agents.htm&language=en_US&type=5)

**Check the effective date first.** Salesforce says the initial December release was unmetered and requires 30 days’ written notice before the multipliers apply. The announcement does not establish your org’s start date. Use the calculation below as a post-activation forecast until you verify that date. For these third-party Agent Actions, Salesforce specifies active production orgs and excludes sandbox, scratch, and Developer Edition orgs. Other products have their own environment rates. [Salesforce Help on environments and notice](https://help.salesforce.com/s/articleView?id=005360285&language=en_US&type=1) · [December rate card, Salesforce Platform rows](https://www.salesforce.com/en-us/wp-content/uploads/sites/4/assets/pdf/Flex-Credits-Rate-Card-12.2.26.pdf#page=2)

## Why does a Salesforce MCP budget differ from the tool log?
{: #causes}

A tool log records what the client attempted. The budget needs the agent’s registration, the work Salesforce processed, and the remaining allowance when the work occurred.

| Cause | How to confirm | Fix |
|---|---|---|
| Every prompt, tool call, or underlying API call became a charge | Trace one prompt through discovery, dispatch, and its Salesforce operations. | Exclude discovery-only work within fair use. Count qualifying operations once. Include qualifying read-only dispatches. |
| The spreadsheet gives each user a separate ceiling | Check whether one heavy user shows overage while the org still has unused capacity. | Combine eligible seats into one monthly personal pool. |
| The nightly job draws from employee seats | Check whether the registered agent acts for a licensed individual or independently for the business. | Price the enterprise agent from its first metered action. |
| Every update has the Standard rate | Inspect the object, the operation, and the automation that actually fired. | Classify a write that triggers Flow or Apex as Advanced. |
| Sandbox traffic, failed attempts, or unrelated credits distort the total | Compare org IDs, outcomes, dates, and Digital Wallet usage types. | Filter by environment and meter. Investigate ambiguous failures before pricing retries. |

Salesforce explicitly excludes failures caused by Salesforce service conditions. A client timeout alone does not establish that exclusion. Salesforce may have processed the operation before the response was lost. [Headless use cases and failure treatment](https://help.salesforce.com/s/articleView?id=005360285&language=en_US&type=1)

## How do I calculate Salesforce MCP costs from real tool calls?
{: #calculator}

Replay the classified actions for **one org and one month** in time order. Cover personal actions until the pool runs out, then multiply the remaining Standard and Advanced counts by their respective rates.

The bad pattern below prices discovery, assumes every operation is Standard, and ignores seats.

```apex
Decimal estimatedUsd = toolLogRowCount * 0.01;
```

The fixed Apex class accepts consecutive groups of actions with the same owner type and billing class. A group can contain one action. Feed the class eligible production activity during the metered period, or a clearly labelled forecast of that activity. The class performs arithmetic in memory and makes no Salesforce calls.

```apex
public class McpMonthlyBudget {
    public enum OwnerType { PERSONAL, ENTERPRISE }
    public enum ActionType { STANDARD, ADVANCED }
    public class BudgetInputException extends Exception {}

    public Integer remaining { get; private set; }
    public Long personalCredits { get; private set; }
    public Long enterpriseCredits { get; private set; }
    private Decimal pricePerCredit;

    public McpMonthlyBudget(Integer pool, Decimal unitPrice) {
        if (pool == null || pool < 0 ||
            unitPrice == null || unitPrice < 0) {
            throw new BudgetInputException('Check pool and credit price.');
        }
        remaining = pool;
        pricePerCredit = unitPrice;
        personalCredits = 0;
        enterpriseCredits = 0;
    }

    public void add(OwnerType owner, ActionType kind, Integer quantity) {
        if (owner == null || kind == null ||
            quantity == null || quantity < 0) {
            throw new BudgetInputException('Check action classification and count.');
        }
        Integer chargeable = quantity;
        if (owner == OwnerType.PERSONAL) {
            Integer covered = Math.min(remaining, quantity);
            remaining -= covered;
            chargeable -= covered;
        }
        Long rate = kind == ActionType.STANDARD ? 2L : 20L;
        if (owner == OwnerType.PERSONAL) {
            personalCredits += rate * chargeable;
        } else {
            enterpriseCredits += rate * chargeable;
        }
    }

    public Decimal cost() {
        return pricePerCredit * (personalCredits + enterpriseCredits);
    }
}
```

For example, one Enterprise Edition seat supplies 500 actions. Suppose the personal agent performs 499 Standard actions followed by three Advanced actions. The pool covers the first Advanced action. The next two cost 40 credits. Four Standard and one Advanced enterprise actions add 28 credits. **Total consumption is 68 credits, worth US$0.34 at the published equivalent.** Use your contracted price per credit for your own budget. If you prepaid for credits, this figure values the drawdown. An incremental cash purchase depends on the balance available.

The test below exercises the allowance boundary and both enterprise rates. It also checks that enterprise work leaves the pool available. All results come from the calculator’s returned state. The calculation has no database records or trigger-dependent fields. The example arithmetic was checked independently. The Apex classes have not been run in a Salesforce org for this article.

```apex
@IsTest
private class McpMonthlyBudgetTest {
    @IsTest
    static void pricesBothAgentTypesAcrossBoundary() {
        McpMonthlyBudget b = new McpMonthlyBudget(500, 0.005);
        b.add(McpMonthlyBudget.OwnerType.ENTERPRISE,
              McpMonthlyBudget.ActionType.STANDARD, 4);
        System.assertEquals(500, b.remaining);
        b.add(McpMonthlyBudget.OwnerType.PERSONAL,
              McpMonthlyBudget.ActionType.STANDARD, 499);
        b.add(McpMonthlyBudget.OwnerType.PERSONAL,
              McpMonthlyBudget.ActionType.ADVANCED, 3);
        b.add(McpMonthlyBudget.OwnerType.ENTERPRISE,
              McpMonthlyBudget.ActionType.ADVANCED, 1);
        System.assertEquals(0, b.remaining);
        System.assertEquals(40L, b.personalCredits);
        System.assertEquals(28L, b.enterpriseCredits);
        System.assertEquals(0.34, b.cost());
    }

    @IsTest
    static void coversAdvancedAndPricesNextStandard() {
        McpMonthlyBudget b = new McpMonthlyBudget(1, 0.005);
        b.add(McpMonthlyBudget.OwnerType.PERSONAL,
              McpMonthlyBudget.ActionType.ADVANCED, 1);
        System.assertEquals(0, b.cost());
        b.add(McpMonthlyBudget.OwnerType.PERSONAL,
              McpMonthlyBudget.ActionType.STANDARD, 1);
        System.assertEquals(2L, b.personalCredits);
        System.assertEquals(0.01, b.cost());
    }
}
```

**If you only have monthly totals, report a range.** With those same 499 Standard and three Advanced personal actions, using the three Advanced actions first leaves two Standard actions outside the pool. Personal overage then costs four credits. Using the Advanced actions last gives the 40-credit upper bound. With enterprise usage included, the defensible forecast is **32–68 credits**. Grouping all rows by action class before replay can silently select one end of that range.

## How do I check the inputs against actual Salesforce activity?
{: #diagnosis}

Start with the client trace and the Salesforce event log for the same org and period. The **API Total Usage** CSV shows some agent activity and omits the Standard/Advanced billing classification. It cannot establish the invoice by itself. [Event Log File Browser instructions](https://help.salesforce.com/s/articleView?id=platform.headless_toolkit_app_meter_third_party_agents.htm&language=en_US&type=5)

1. **Identify candidate actions.** In **Setup → Quick Find → Event Log File Browser**, enter the dates, select **API Total Usage** for **Event Type**, choose **Interval**, click **Apply**, and download the CSV. Match activity to the client trace using the identifiers and timestamps available in your export. Retain the org, timestamp, agent, operation, outcome, and evidence for each classification. These are worksheet columns you create.
2. **Inspect one complete prompt.** A tool discovery followed by a description and a dispatch that reads one record can yield one qualifying Standard action. A later dispatch that runs a business process adds separate work. Inspect the operations inside a dispatch script. Avoid adding an underlying API request again when it represents the same work. Track retries separately until you know what Salesforce processed. [Salesforce MCP tool reference](https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/salesforce-mcp.html) · [Diagnosing integration retries](/blog/salesforce-integration-retries-idempotency/)
3. **Verify seats and agent ownership.** Open **Setup → Company Information** to inventory org and licence details. Check eligible seat quantities and edition allowances against your order. In the **Headless Toolkit App**, check the agent registration for the workflow. A user ID in a log does not prove that a company-wide process qualifies for a personal allowance. Include qualifying direct API work from registered agents when it shares the same pool. [Registered-agent metering](https://help.salesforce.com/s/articleView?id=005360285&language=en_US&type=1)
4. **Verify the action class.** A single-object read or simple write is a Standard candidate. For a write, inspect **Setup → Flows → Flow Trigger Explorer** for the object and event, then **Setup → Apex Triggers** for applicable triggers. Check entry conditions against the actual change. A qualifying update that fires automation counts as Advanced. Price the update once at that class. Keep unresolved rows visible and run both rate assumptions. [Salesforce billing examples](https://www.salesforce.com/news/stories/agents-pricing-packaging-update/?bc=OTH)
5. **Reconcile like with like.** Open **App Launcher → Digital Wallet → Flex Credits**. Compare the same production org and period across the four Platform usage types: personal Standard, personal Advanced, enterprise Standard, and enterprise Advanced. Compare chargeable credits after the allowance. A wallet total that also contains first-party Agentforce actions or Data 360 consumption answers a different question. [Flex Credits usage types](https://help.salesforce.com/s/articleView?id=platform.aif_flex_credits.htm&language=en_US&type=5)

## How do I reproduce the allowance boundary in Developer Edition?
{: #reproduce}

Run the two calculator tests in a Developer Edition org using the commands in the Solution kit. The tests simulate production pricing with synthetic counts and require no agent registration, customer records, or purchased credits.

For a check using your own inputs, open **Developer Console → Debug → Open Execute Anonymous Window** after deploying the classes. Paste the example below. Select **Open Log**, click **Execute**, and inspect the debug output. With a pool of one, both agents do an Advanced action, but only the enterprise action draws credits. The expected cost is `0.10` at the example unit price.

```apex
McpMonthlyBudget budget = new McpMonthlyBudget(1, 0.005);
budget.add(McpMonthlyBudget.OwnerType.ENTERPRISE,
           McpMonthlyBudget.ActionType.ADVANCED, 1);
budget.add(McpMonthlyBudget.OwnerType.PERSONAL,
           McpMonthlyBudget.ActionType.ADVANCED, 1);
System.debug(budget.cost());
```

Change the pool to zero and rerun. The expected cost becomes `0.20`. This reproduces a budget boundary without generating a billable production request. Developer Edition is outside this third-party meter. [Salesforce Help environment rules](https://help.salesforce.com/s/articleView?id=005360285&language=en_US&type=1)

## How do I keep the Salesforce MCP budget accurate?
{: #prevention}

Create a new calculation for each org and month. Keep the opening seat allowance, dated rate card, contract unit price, and metering effective date alongside the usage extract.

Review classification when automation changes. Adding a record-triggered Flow can move an existing tool operation from 2 to 20 credits after the pool is exhausted. Track the date of the change so earlier calls retain their original classification. Keep separate lines for personal overage, enterprise consumption, and unresolved usage. This lets finance see whether a higher forecast came from volume or from more expensive work.

Use Digital Wallet threshold notifications for visibility. A notification does not enforce a spending cap. Track first-party Agentforce sandbox credits separately if your team also tests first-party agents. [Digital Wallet FAQ](https://help.salesforce.com/s/articleView?id=xcloud.wallet_faq_entitlements.htm&language=en_US&type=5) · [Report Agentforce sandbox Flex Credits by user](/blog/agentforce-sandbox-flex-credit-usage-per-user/)

## Related errors
{: #related-errors}

These errors explain why an expected operation may be missing from a trace. Check the failing stage before assigning a cost.

- `INVALID_OPERATION` can occur when a script attempts DML through `dispatch_readonly`. Inspect the intended operation and use the appropriate authorized tool for a write. [Salesforce MCP reference](https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/salesforce-mcp.html)
- `redirect_uri_mismatch` occurs during OAuth authorization. Match the callback URI sent by the client to the registered URI before investigating missing agent activity. [OAuth authorization errors](https://help.salesforce.com/s/articleView?id=xcloud.remoteaccess_oauth_flow_errors.htm&language=en_US&type=5)
- `403 REQUEST_LIMIT_EXCEEDED` indicates API limit enforcement. Check org API consumption. Personal Agent Action allowance exhaustion has a separate Flex Credit treatment. [Salesforce API limits and monitoring](https://developer.salesforce.com/blogs/2024/11/api-limits-and-monitoring-your-api-usage)

## Official sources
{: #sources}

Use the dated pricing documents for rate assumptions and Salesforce Help for the scope of the meter. The following sources were checked December 17, 2026.

- The December 2, 2026 announcement lists seat allowances, enterprise pricing, and the record-triggered automation example. [How Agents Will Work with Salesforce, and What It Will Cost](https://www.salesforce.com/news/stories/agents-pricing-packaging-update/?bc=OTH)
- Page 2 lists the four Salesforce Platform multipliers and the written-notice condition. [Flex Credits Rate Card, December 2, 2026](https://www.salesforce.com/en-us/wp-content/uploads/sites/4/assets/pdf/Flex-Credits-Rate-Card-12.2.26.pdf#page=2)
- Salesforce Help documents monthly pooling, production scope, failure treatment, and the limits of the event-log export. [Understand Agent Actions in Headless Use Cases](https://help.salesforce.com/s/articleView?id=005360285&language=en_US&type=1) · [How Third-Party Agents Are Metered](https://help.salesforce.com/s/articleView?id=platform.headless_toolkit_app_meter_third_party_agents.htm&language=en_US&type=5)

## Solution kit
{: #solution-kit}

Deploy the calculator and its test to a Developer Edition org. From an empty working directory, create a Salesforce CLI project and authorize the org under the alias used below.

```bash
sf project generate --name mcp-budget
cd mcp-budget
sf org login web --alias mcp-budget-de
```

Save the two Apex blocks under their matching class names. Create the two metadata files with the identical XML shown below. These are all the files to add to the generated project.

```text
force-app/main/default/classes/McpMonthlyBudget.cls
force-app/main/default/classes/McpMonthlyBudget.cls-meta.xml
force-app/main/default/classes/McpMonthlyBudgetTest.cls
force-app/main/default/classes/McpMonthlyBudgetTest.cls-meta.xml
```

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ApexClass xmlns="http://soap.sforce.com/2006/04/metadata">
    <apiVersion>62.0</apiVersion>
    <status>Active</status>
</ApexClass>
```

Run both commands from the project root. The expected test result is two passing methods. For a real forecast, rerun the calculator with your verified opening pool, classified actions in time order, and contract price per credit.

```bash
sf project deploy start \
  --source-dir force-app/main/default/classes \
  --target-org mcp-budget-de \
  --wait 10

sf apex run test \
  --tests McpMonthlyBudgetTest \
  --target-org mcp-budget-de \
  --result-format human \
  --wait 10
```

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.
