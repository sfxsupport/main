---
topic_research:
  source: "research"
  new_market: true
  scores: {"demand": 2, "ai_fit": 3, "gap": 3, "timely": 1}
  evidence:
    - "https://salesforce.stackexchange.com/questions/439912/any-workarounds-for-packaging-or-testing-agents-in-namespaced-orgs"
    - "https://developer.salesforce.com/docs/ai/agentforce/guide/agent-dx-troubleshooting.html"
layout: blog-post
sfx_blog: true
featured: false
title: "Package and Test Agentforce in Namespaced Orgs"
seo_title: "Agentforce Agent Script Managed Package Limitation and Fix"
description: "Hit the Agentforce Agent Script managed package limitation? Package Apex actions separately, deploy the agent and test live namespace resolution."
date: 2026-12-30 06:00:00 +0530
last_modified_at: 2026-12-30 06:00:00 +0530
permalink: /blog/agentforce-namespaced-org-packaging-tests/
primary_category: "Salesforce Troubleshooting"
series: "Agentforce errors"
categories:
  - salesforce-ai
tags:
  - Agentforce Agent Script managed package
  - Salesforce managed packages
  - Agentforce DX
  - Namespaced Apex
  - Agentforce testing
  - Salesforce API 68.0
reading_time: "11 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/agentforce-namespaced-org-packaging-tests.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: Agent Script agents and namespaced actions cannot be packaged or exercised through the normal managed-package test workflow."
proficiency: "Intermediate"
answer: "Salesforce does not support managed packaging of agents built with Agent Script. Namespaced actions can also fail during publishing or execution. Package the globally accessible Apex actions separately, deploy the agent through Metadata API, and verify action resolution in a subscriber test org using live preview. API 68.0 does not remove the packaging restriction."
faq:
  - q: "Can I include an Agent Script agent in a Salesforce managed package?"
    a: "No. Salesforce excludes Agent Script blueprints from agent template packaging. You can package supported actions, topics and prompt templates separately."
  - q: "Does Salesforce API 68.0 support managed packaging of Agentforce agents?"
    a: "No. API 68.0 introduces AiAgentDefinition and AiAgentDefinitionVersion for moving agents between orgs. Salesforce explicitly excludes these types from managed packaging."
  - q: "Can Agentforce invoke Apex actions from a managed package?"
    a: "Yes. Salesforce supports managed Apex actions with global entry points, accessible input and output types, and the required serialization settings. A separate namespace resolution failure can still prevent an Agent Script agent from invoking an action."
  - q: "Can I remove source from Agent Script to fix a namespaced action?"
    a: "Removing source has allowed some developers to commit an agent that subsequently failed at runtime. Restore the action reference and verify the actual invocation before accepting a workaround."
  - q: "How do I test an Agentforce action without packaging the agent?"
    a: "Run Apex tests against the action, install the package in an Agentforce-enabled test org, and configure the agent separately. Use live preview to verify that the agent invokes the installed action and returns real record data."
extra_css:
  - /assets/css/blog.css
toc:
  - id: packaging-meaning
    label: "Packaging limitation"
  - id: packaging-causes
    label: "Common causes"
  - id: package-apex-actions
    label: "Working Apex pattern"
  - id: diagnose-namespace
    label: "Diagnose namespace failures"
  - id: reproduce-developer-edition
    label: "Reproduce safely"
  - id: prevent-packaging-failures
    label: "Prevent regressions"
  - id: related-errors
    label: "Related errors"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

An Agent Script agent cannot go into your managed package, and a namespaced action can fail when you publish or run the agent.

Your Apex tests pass. The package installs. You create an agent in a subscriber org, select the installed action and commit the changes. Then the first conversation fails. This is where Salesforce ISV developers need to separate a packaging restriction from an action execution failure.

## What does the Agentforce Agent Script managed package limitation mean?
{: #packaging-meaning}

Salesforce supports distributing several Agentforce components through managed packages. Agents that use Agent Script as their blueprint remain outside the supported agent template packaging workflow.

The distinction matters when deciding what belongs in your release.

| Component | Metadata type | Managed packaging |
|---|---|---|
| Agent action | `GenAiFunction` | 1GP and 2GP |
| Agent topic | `GenAiPlugin` | 1GP and 2GP |
| Prompt template | `GenAiPromptTemplate` | 1GP and 2GP |
| Eligible legacy agent template | `BotTemplate` and `GenAiPlannerBundle` | 1GP and 2GP |
| Agent Script blueprint | `AiAuthoringBundle` | Unsupported as a packageable agent template |
| API 68.0 agent definitions | `AiAgentDefinition` and `AiAgentDefinitionVersion` | Unsupported |

Sources include Salesforce's [Agentforce packaging matrix](https://developer.salesforce.com/docs/platform/pkg2-dev/guide/dev2gp-packageable-agentforce-md.html), [agent template restrictions](https://developer.salesforce.com/docs/platform/pkg2-dev/guide/dev2gp-package-agent-templates.html) and [Winter ’27 metadata release notes](https://help.salesforce.com/s/articleView?id=release-notes.rn_agentforce_metadata.htm&language=en_US&type=5).

**API 68.0 changes deployment between orgs.** Both orgs must support API 68.0 to use the simplified metadata types. An Agent Script deployment also needs its authoring bundle.

The [Salesforce Stack Exchange question about testing namespaced agents](https://salesforce.stackexchange.com/questions/439912/any-workarounds-for-packaging-or-testing-agents-in-namespaced-orgs) describes a second problem. Installing the actions in an org without its own namespace still produced a failure.

That makes sense diagnostically. Moving the agent to another org leaves the installed package's namespace intact.

## Why does Agentforce packaging or testing fail in namespaced orgs?
{: #packaging-causes}

Start with the operation that failed. Template generation, action discovery, publishing and live execution exercise different Salesforce capabilities.

| Cause | How to confirm | Fix |
|---|---|---|
| Unsupported Agent Script blueprint | The agent has a `.agent` file and template generation fails. | Exclude the agent from the package. Deploy it separately. |
| Namespaced action resolution failure | The installed action exists, but publishing or live invocation fails. | Recreate the reference from the destination org's action picker. Test a subscriber-local action registration. |
| Inaccessible managed Apex | The class exists but the invocable is missing from the picker or fails at runtime. | Expose a global method, wrappers and fields. Configure JSON access. |
| Agent-local assets | A topic or action exists only inside the agent. | Create reusable assets in Agentforce Assets before packaging eligible components. |
| Missing features or incorrect test workflow | Builder is unavailable, the test cannot find the agent or preview returns simulated data. | Enable Agentforce, publish the agent and use the appropriate test runner and live preview. |

Salesforce documents the template restriction in [Agentforce DX troubleshooting](https://developer.salesforce.com/docs/ai/agentforce/guide/agent-dx-troubleshooting.html).

The reported namespaced action problem has a separate [Salesforce Known Issue record](https://help.salesforce.com/s/issue?id=a02g700000AqOOfAAN). I could not independently confirm its current resolution status or a Spring ’27 delivery date from the official record.

## How do I package Apex actions for an Agent Script agent?
{: #package-apex-actions}

Expose a small global Apex entry point and package that class independently of the agent. Use an Apex test to verify the action's behaviour before investigating Agentforce metadata.

The example below reads an Account name using its Salesforce record ID. It performs no record updates.

### Bad pattern — public Apex inside a managed package

This class can work in a local development org. Its access modifiers prevent a subscriber's agent from using the managed class as required.

```apex
public with sharing class AccountLookupAction {
    @InvocableMethod(label='Find Account')
    public static List<String> findAccounts(List<Id> ids) {
        List<String> names = new List<String>();

        for (Account account : [
            SELECT Name
            FROM Account
            WHERE Id IN :ids
            WITH USER_MODE
        ]) {
            names.add(account.Name);
        }

        return names;
    }
}
```

The query also loses the relationship between each input and its corresponding output. Missing records and duplicate IDs can produce unexpected results.

### Fixed pattern — global managed Apex action

Save the following as `AccountLookupAction.cls`. Deploy only this version.

```apex
global with sharing class AccountLookupAction {
    @JsonAccess(serializable='always' deserializable='always')
    global class Request {
        @InvocableVariable(
            label='Account ID'
            description='Salesforce ID of the account to retrieve'
            required=true
        )
        global Id accountId;

        global Request() {}
    }

    @JsonAccess(serializable='always' deserializable='always')
    global class Result {
        @InvocableVariable(
            label='Account Name'
            description='Name of the accessible account'
        )
        global String accountName;

        @InvocableVariable(
            label='Account Found'
            description='Whether an accessible account was found'
        )
        global Boolean found;

        global Result() {}
    }

    @InvocableMethod(
        label='Find Account by ID'
        description='Read the name of an accessible Salesforce account'
        category='Account Services'
    )
    global static List<Result> lookup(List<Request> requests) {
        List<Result> results = new List<Result>();

        if (requests == null || requests.isEmpty()) {
            return results;
        }

        Set<Id> accountIds = new Set<Id>();

        for (Request item : requests) {
            if (item != null && item.accountId != null) {
                accountIds.add(item.accountId);
            }
        }

        Map<Id, Account> accounts = new Map<Id, Account>();

        if (!accountIds.isEmpty()) {
            accounts = new Map<Id, Account>([
                SELECT Id, Name
                FROM Account
                WHERE Id IN :accountIds
                WITH USER_MODE
            ]);
        }

        for (Request item : requests) {
            Result output = new Result();
            output.found = false;

            if (item != null &&
                item.accountId != null &&
                accounts.containsKey(item.accountId)) {
                output.accountName =
                    accounts.get(item.accountId).Name;
                output.found = true;
            }

            results.add(output);
        }

        return results;
    }
}
```

Salesforce's [managed Apex design guide](https://developer.salesforce.com/docs/platform/apex-dev/references/apex-dev/apex-manpkgs-agent.html) requires global access across the managed action boundary. It also specifies JSON serialization and deserialization access for the wrapper classes.

The query runs in user mode. The executing user needs permission to read the relevant Account data. Missing object or field access can raise a query exception. A record excluded by sharing produces no matching row.

### Apex test with database-backed assertions

Save this file as `AccountLookupActionTest.cls`.

```apex
@IsTest
private class AccountLookupActionTest {
    private static AccountLookupAction.Request makeRequest(
        Id accountId
    ) {
        AccountLookupAction.Request item =
            new AccountLookupAction.Request();
        item.accountId = accountId;
        return item;
    }

    @IsTest
    static void returnsStoredNamesInRequestOrder() {
        List<Account> records = new List<Account>{
            new Account(Name='Agent Lookup Alpha'),
            new Account(Name='Agent Lookup Beta')
        };
        insert records;

        Set<Id> ids = new Map<Id, Account>(records).keySet();

        Map<Id, Account> stored = new Map<Id, Account>([
            SELECT Id, Name
            FROM Account
            WHERE Id IN :ids
        ]);

        List<AccountLookupAction.Request> requests =
            new List<AccountLookupAction.Request>{
                makeRequest(records[1].Id),
                makeRequest(records[0].Id),
                makeRequest(records[1].Id),
                makeRequest(null),
                null
            };

        Test.startTest();
        List<AccountLookupAction.Result> results =
            AccountLookupAction.lookup(requests);
        Test.stopTest();

        System.assertEquals(requests.size(), results.size());

        System.assertEquals(
            stored.get(records[1].Id).Name,
            results[0].accountName
        );
        System.assertEquals(
            stored.get(records[0].Id).Name,
            results[1].accountName
        );
        System.assertEquals(
            stored.get(records[1].Id).Name,
            results[2].accountName
        );

        System.assertEquals(true, results[0].found);
        System.assertEquals(true, results[1].found);
        System.assertEquals(true, results[2].found);
        System.assertEquals(false, results[3].found);
        System.assertEquals(null, results[3].accountName);
        System.assertEquals(false, results[4].found);
        System.assertEquals(null, results[4].accountName);
    }

    @IsTest
    static void handlesMissingAndEmptyRequests() {
        Account removed = new Account(
            Name='Agent Lookup Removed'
        );
        insert removed;
        delete removed;

        List<Account> remaining = [
            SELECT Id
            FROM Account
            WHERE Id = :removed.Id
        ];

        Test.startTest();
        List<AccountLookupAction.Result> missing =
            AccountLookupAction.lookup(
                new List<AccountLookupAction.Request>{
                    makeRequest(removed.Id)
                }
            );

        List<AccountLookupAction.Result> empty =
            AccountLookupAction.lookup(
                new List<AccountLookupAction.Request>()
            );

        List<AccountLookupAction.Result> nullInput =
            AccountLookupAction.lookup(null);
        Test.stopTest();

        System.assertEquals(1, missing.size());
        System.assertEquals(
            !remaining.isEmpty(),
            missing[0].found
        );
        System.assertEquals(null, missing[0].accountName);
        System.assertEquals(0, empty.size());
        System.assertEquals(0, nullInput.size());
    }
}
```

The test reads stored Account names after insertion. An automation that normalises an Account name therefore changes the expected value automatically.

Adapt the test records if your org requires additional Account fields. The sample has not been executed in a Salesforce org.

A passing test demonstrates Apex behaviour. Salesforce still needs to discover, resolve and invoke the installed action through Agentforce.

## How do I diagnose Agentforce namespaced action failures?
{: #diagnose-namespace}

Check the agent metadata, installed package, action registration and execution permissions separately. Record the first stage that fails.

### 1. Confirm the agent blueprint and deployment route

Look in your Salesforce DX project for `aiAuthoringBundles` and the agent's `.agent` file.

If the agent uses Agent Script, remove its metadata from the managed package source directory. Maintain the agent in a separate deployment project or an independently selected source directory.

For API 68.0, save this example as `manifest/agent.xml`. Replace `Account_Assistant` with the actual agent and bundle API names.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Package xmlns="http://soap.sforce.com/2006/04/metadata">
    <types>
        <members>Account_Assistant</members>
        <name>AiAgentDefinition</name>
    </types>
    <types>
        <members>Account_Assistant#*</members>
        <name>AiAgentDefinitionVersion</name>
    </types>
    <types>
        <members>Account_Assistant</members>
        <name>AiAuthoringBundle</name>
    </types>
    <version>68.0</version>
</Package>
```

Retrieve the existing agent from the source org.

```bash
sf project retrieve start \
  --manifest manifest/agent.xml \
  --target-org AgentSource
```

Review the retrieved dependencies before deployment. Install the managed package in the target org first.

```bash
sf project deploy start \
  --manifest manifest/agent.xml \
  --target-org AgentSubscriber
```

Salesforce also documents the previous `Bot`, `BotVersion` and `AiAuthoringBundle` deployment model using API 67.0 in its [Winter ’27 release notes](https://help.salesforce.com/s/articleView?id=release-notes.rn_agentforce_metadata.htm&language=en_US&type=5).

A successful metadata deployment does not guarantee that every action reference resolves.

### 2. Check the installed namespaced action

In the subscriber test org:

1. Open **Setup → Installed Packages**.
2. Confirm the expected package version and namespace.
3. Open **Setup → Apex Classes**.
4. Confirm that `AccountLookupAction` belongs to the installed package.
5. Open **Setup → Agentforce Assets → Actions**.
6. Select **New Agent Action**.
7. Choose **Apex** as the reference action type.
8. Look for **Find Account by ID**.

If the invocable appears, create a subscriber-local action with a distinct API name. Configure its input and output instructions. Add that action to the agent's relevant subagent using Agentforce Builder.

This is a useful isolation test. Salesforce has not documented subscriber-local registration as a guaranteed fix for every namespace resolution failure.

If the invocable is missing, inspect the managed Apex implementation before changing Agent Script.

### 3. Check the Agent Script action reference

Open the agent in Agentforce Builder and inspect the action in Script view.

Compare the action's `source:` reference, where present, with the registered action. Check that `target:` identifies the intended executable action.

Remove and re-add the action through Builder in a test version. Compare the generated script with the failing version.

**Do not accept a successful commit as proof of a fix.** The Stack Exchange reporter removed `Source`, committed the agent and encountered a runtime failure.

Salesforce's [Agent Script guidance for Winter ’27](https://developer.salesforce.com/blogs/2026/12/whats-new-in-agent-script-for-winter-27) explains that live preview checks action targets that script validation can miss.

If a subscriber-local registration also fails, retain the failing script and publish response. Capture the namespace, installed version, agent version and runtime error ID for Salesforce Support.

There is no confirmed universal script edit that restores execution for every affected package.

### 4. Check managed Apex access and reusable assets

Open **Setup → Permission Sets → your permission set → Apex Class Access**. Confirm access to the installed class for the identity executing the action.

Then open **Object Settings → Accounts**. Check Read access and field visibility. Verify that the execution identity can access the test record.

For record-level failures, follow the [Salesforce record access troubleshooting map](/blog/why-salesforce-user-can-see-record/).

For eligible packaged topics and actions, open **Setup → Agentforce Assets**. Confirm that each asset exists in the library.

Existing eligible legacy agents can use the documented template generation workflow. Salesforce generates a packageable planner bundle that references reusable assets.

Converting an Agent Script agent through the legacy builder is not a documented packaging workaround. Salesforce [moved new agent creation to the new builder](https://developer.salesforce.com/blogs/2026/08/migrate-legacy-agents-to-the-new-agentforce-builder) starting the week of July 13, 2026.

### 5. Check Agentforce features and the test runner

Open **Setup → Einstein Setup** and enable Einstein. Then open **Setup → Agentforce Agents** and enable Agentforce.

For scratch orgs, include the settings from [Salesforce's Agentforce scratch org guide](https://developer.salesforce.com/docs/ai/agentforce/guide/scratch-org.html).

```json
{
  "orgName": "Agent Action Test",
  "edition": "Developer",
  "features": ["Einstein1AIPlatform"],
  "settings": {
    "einsteinGptSettings": {
      "enableEinsteinGptPlatform": true
    },
    "agentPlatformSettings": {
      "enableAgentPlatform": true
    }
  }
}
```

Publish the agent before creating agent tests.

For an existing new-builder test suite, use the Agentforce Studio runner.

```bash
sf agent test run \
  --api-name Account_Assistant_Test \
  --test-runner agentforce-studio \
  --target-org AgentSubscriber \
  --wait 10 \
  --result-format json
```

Replace the suite name with an existing test definition. Salesforce's [August 2026 migration guide](https://developer.salesforce.com/blogs/2026/08/migrate-legacy-agents-to-the-new-agentforce-builder) describes the Agentforce Studio runner and `AiTestingDefinition` as beta at publication.

For interactive verification against an activated, published agent, run:

```bash
sf agent preview \
  --api-name Account_Assistant \
  --target-org AgentSubscriber \
  --use-live-actions
```

Simulation can produce a plausible account name without invoking Apex. Live preview gives you the opportunity to verify the actual action call.

## How do I reproduce Agentforce namespace failures safely in Developer Edition?
{: #reproduce-developer-edition}

Use an Agentforce-enabled Developer Edition org to establish a working local action. Use a separate subscriber test org with the managed package installed to reproduce the namespace boundary.

1. Deploy the sample Apex classes to the development org.
2. Run the Apex tests.
3. Create a disposable Account with a distinctive name.
4. Copy its record ID from the Account page.
5. Register the Apex action in Agentforce Assets.
6. Configure a test agent to call the action when given an Account ID.
7. Start live preview and submit the record ID.
8. Compare the returned name with the stored Account name.
9. Install a managed package version containing the same action in the subscriber test org.
10. Repeat the test with a record created in that org.

Use a prompt that provides only the ID.

```text
Find the account with Salesforce ID <ACCOUNT_ID>.
Use the Find Account by ID action.
Return the account name from Salesforce.
```

Inspect the action trace. Rename the disposable Account and repeat the request in a fresh conversation.

| Result | Interpretation |
|---|---|
| Local and managed actions both succeed | The tested package and agent configuration resolves correctly. |
| Local succeeds, managed action is absent | Investigate global visibility and package contents. |
| Managed action appears but publishing fails | Investigate generated action references and namespace resolution. |
| Publishing succeeds but live execution fails | Inspect action binding, permissions and execution logs. |
| Simulation succeeds but live preview fails | The simulated response did not establish backend execution. |

An ordinary Developer Edition org without an installed namespaced package cannot reproduce the full managed-package boundary.

## How do I prevent Agentforce managed package test failures?
{: #prevent-packaging-failures}

Maintain separate release checks for managed Apex, agent deployment and live subscriber execution. Require evidence from each check before distributing the release.

For managed 2GP, Salesforce requires [at least 75% Apex coverage and coverage for every trigger](https://developer.salesforce.com/docs/platform/pkg2-dev/guide/sfdx-dev-dev2gp-code-coverage.html) for release and distribution.

Add these checks to your release process:

- Keep unsupported agent metadata outside the managed package directory.
- Preserve released global Apex method signatures.
- Install the actual package version in a clean subscriber test org.
- Deploy the agent after its dependencies are available.
- Publish the agent before creating its tests.
- Verify one real action execution against a known test record.
- Repeat the execution after upgrading an existing installation.

Include empty inputs and missing records in your Apex tests. These cases also prevent [List index out of bounds failures in Agentforce Apex actions](/blog/list-index-out-of-bounds-salesforce/).

Keep the last working agent metadata and package version recorded in your [Salesforce deployment and rollback runbook](/blog/salesforce-deployment-runbook/).

## Related errors
{: #related-errors}

The operation that produces an Agentforce error helps identify the failing dependency.

- **`invocable action does not exist`** — Check the installed Apex action, global access and generated target reference during publishing.
- **`Action name not found`** — Inspect the registered action API name and the script reference during live invocation.
- **`bad value for restricted picklist field`** — Inspect the complete activation response. This message alone does not establish a namespace defect.
- **`This feature is not currently enabled for this user type or org`** — Check Einstein and Agentforce enablement before troubleshooting the package.

The first three messages are reported diagnostic symptoms. Salesforce has not established each one as a unique signature of the Agent Script packaging limitation.

## Official sources
{: #official-sources}

Salesforce documents the packaging restriction, managed Apex requirements and deployment model separately. The following references distinguish those behaviours.

- [Agentforce DX troubleshooting](https://developer.salesforce.com/docs/ai/agentforce/guide/agent-dx-troubleshooting.html) — Agent Script packaging restrictions, publication requirements and live preview.
- [Package Agentforce metadata components](https://developer.salesforce.com/docs/platform/pkg2-dev/guide/dev2gp-packageable-agentforce-md.html) — Supported 1GP and 2GP components.
- [Develop and package agent templates](https://developer.salesforce.com/docs/platform/pkg2-dev/guide/dev2gp-package-agent-templates.html) — Template eligibility and reusable asset requirements.
- [Design managed Apex for Agentforce](https://developer.salesforce.com/docs/platform/apex-dev/references/apex-dev/apex-manpkgs-agent.html) — Global access, invocable methods and JSON serialization.
- [Winter ’27 simplified agent metadata](https://help.salesforce.com/s/articleView?id=release-notes.rn_agentforce_metadata.htm&language=en_US&type=5) — API 68.0 deployment and managed packaging exclusions.
- [Salesforce CLI Agent plugin](https://github.com/salesforcecli/plugin-agent) — Preview commands and live action flags.

Documentation reviewed on December 30, 2026.

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.

## Solution kit
{: #solution-kit}

Deploy the Apex action and its test independently. Use the agent manifest only when moving an existing Agent Script agent between compatible orgs.

### Files

Use this layout inside a Salesforce DX project.

```text
sfdx-project.json
config/
  project-scratch-def.json
force-app/
  main/
    default/
      classes/
        AccountLookupAction.cls
        AccountLookupAction.cls-meta.xml
        AccountLookupActionTest.cls
        AccountLookupActionTest.cls-meta.xml
manifest/
  agent.xml
```

The scratch definition is optional for an existing Developer Edition org. The agent manifest requires the existing agent metadata retrieved from your source org.

For a standalone development project, use this `sfdx-project.json`.

```json
{
  "packageDirectories": [
    {
      "path": "force-app",
      "default": true
    }
  ],
  "namespace": "",
  "sourceApiVersion": "68.0"
}
```

Preserve the existing namespace and package configuration in your actual ISV project.

Use the following metadata for both Apex `.cls-meta.xml` files.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ApexClass xmlns="http://soap.sforce.com/2006/04/metadata">
    <apiVersion>68.0</apiVersion>
    <status>Active</status>
</ApexClass>
```

### Deploy and run Apex tests

Run these commands from the project root against an authenticated development org using the alias `AgentDev`.

```bash
sf project deploy start \
  --source-dir force-app/main/default/classes \
  --target-org AgentDev \
  --wait 20
```

```bash
sf apex run test \
  --class-names AccountLookupActionTest \
  --target-org AgentDev \
  --result-format human \
  --code-coverage \
  --wait 20
```

For the managed-package test, include the action in your existing package build. Install that version in `AgentSubscriber` instead of deploying an unmanaged copy of the Apex class there.

Deploy the separately retrieved agent metadata and verify live execution.

```bash
sf project deploy start \
  --manifest manifest/agent.xml \
  --target-org AgentSubscriber \
  --wait 20
```

After publishing and activating the test agent, run:

```bash
sf agent preview \
  --api-name Account_Assistant \
  --target-org AgentSubscriber \
  --use-live-actions
```

**The release passes when the subscriber agent invokes the installed managed action and returns the current database value.** If namespace resolution still fails, keep the agent out of the release until Salesforce resolves the defect or you verify an alternative action registration in the affected org.
