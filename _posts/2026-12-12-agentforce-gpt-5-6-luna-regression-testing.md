---
topic_research:
  source: "research"
  new_market: true
  scores: {"demand": 2, "ai_fit": 3, "gap": 3, "timely": 3}
  evidence:
    - "https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5"
    - "https://trailhead.salesforce.com/trailblazer-community/feed/0D5KX00000jAVZw0AO"
layout: blog-post
sfx_blog: true
featured: false
title: "Stop Agentforce Regressions After the GPT-5.6 Luna Switch"
seo_title: "Agentforce GPT-5.6 Luna Regressions and Fixes"
description: "Agentforce picks different actions or gives wrong answers after GPT-5.6 Luna. Compare traces, fix routing and grounding, and retest before activating."
date: 2026-12-12 10:50:00 +0530
last_modified_at: 2026-12-12 10:50:00 +0530
permalink: /blog/agentforce-gpt-5-6-luna-regression-testing/
primary_category: "Salesforce Troubleshooting"
series: "Agentforce errors"
categories:
  - salesforce-ai
tags:
  - salesforce agentforce not working
  - gpt-5-6-luna
  - agentforce-builder
  - regression-testing
  - agent-script
  - salesforce-apex
reading_time: "10 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/agentforce-gpt-5-6-luna-regression-testing.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: An existing agent selects different actions or produces different answers after its reasoning engine changes to GPT-5.6 Luna."
proficiency: "Intermediate"
answer: "GPT-5.6 Luna can change which subagent or action Agentforce selects and how Agentforce uses action results. Replay the same prompts and context in Agentforce Builder, then fix the first mismatch in routing, action inputs, or grounding. Put required checks in Flow or Apex and verify the outcome in a sandbox before activation."
faq:
  - q: "Why is Salesforce Agentforce not working after the GPT-5.6 Luna switch?"
    a: "The reasoning model can interpret the same instructions differently. Compare traces for the same inputs and agent configuration to see where the subagent, action, input, or answer first changed."
  - q: "How do I switch a legacy Agentforce agent from GPT-4o to GPT-5.6 Luna?"
    a: "In App Launcher, open Agentforce Agents, select the agent, and edit its Description. Put #agent_new_gpt_model:on# at the end, save, and retest in Preview and a sandbox before switching production."
  - q: "How do I compare GPT-4.1 and GPT-5.6 Luna in the new Agentforce Builder?"
    a: "Use two otherwise identical versions in a sandbox if both models are available. Run the same prompts and context in Preview and compare the selected subagent, action inputs and outputs, and final answer."
  - q: "Why does Agentforce skip an action even when the subagent is correct?"
    a: "Check whether the action was available, whether its filters passed, and whether its required inputs were set. If the action was available but skipped, clarify when to call it or run it through deterministic logic when it is mandatory."
  - q: "Can changing temperature restore the old Agentforce answers?"
    a: "Agent Script documents a temperature setting, but Salesforce does not document a setting that reproduces GPT-4o or GPT-4.1 behavior on Luna. Test record values, actions, and side effects across repeated runs."
extra_css:
  - /assets/css/blog.css
toc:
  - id: what-changed
    label: "What changed"
  - id: causes
    label: "Common causes"
  - id: fix
    label: "Fix the regression"
  - id: diagnosis
    label: "Trace and diagnose"
  - id: reproduce
    label: "Reproduce safely"
  - id: prevent
    label: "Prevent regressions"
  - id: related-errors
    label: "Related errors"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

An existing Agentforce agent starts choosing a different action or giving a different answer after its reasoning engine changes to GPT-5.6 Luna.

You might see this in Builder Preview or hear about it from a user in Lightning or Messaging. A case-status request that passed yesterday now gets a generic answer, even though the agent is active and the case is still there.

## What changes when Agentforce switches to GPT-5.6 Luna?
{: #what-changed}

A reasoning model change can affect action planning, input selection, and how Agentforce turns action results into an answer. Treat a different Case Status, skipped approval, or unexpected record update as a regression. Equivalent wording can pass when the facts and outcome match. [Salesforce troubleshooting guide](https://help.salesforce.com/s/articleView?id=005391239&language=en_US&type=1)

- **New Agentforce Builder:** Salesforce’s GPT-4.1 to GPT-5.6 Luna release note was added the week of October 26, 2026, and updated the week of November 16, 2026. The rollout notes name **Upgrade Now** as the model upgrade control. [Winter ’27 release notes](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5), [Agentforce rollout details](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein_copilot.htm&language=en_US&type=5)
- **Legacy Agentforce Builder:** Salesforce added the GPT-4o to Luna note the week of October 5, 2026. The switch rolled out from the week of October 12. The October 16 Trailblazer notice asked customers to test and adjust their agents before switching production. [Legacy Builder release note](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein_models_legacy_builder_model_change.htm&language=en_US&type=5), [October 16 action notice](https://trailhead.salesforce.com/trailblazer-community/feed/0D5KX00000jAVZw0AO)

## Why does Agentforce behave differently after the Luna switch?
{: #causes}

The fastest diagnosis is the first difference in the trace. Start with the selected subagent, then check action availability and selection, the action’s inputs and outputs, and the final answer. [Salesforce diagnostic sequence](https://help.salesforce.com/s/articleView?id=005391239&language=en_US&type=1)

| Cause | How to confirm | Fix |
| --- | --- | --- |
| Reasoning model change | The same scenario fails repeatedly on Luna with the same configuration, user, and data. | Repair the first failing step and replay the scenario on Luna. |
| Vague or overlapping subagents | The trace selects the wrong subagent before any action runs. | Give the subagents distinct names and classification descriptions with clear boundaries. |
| Ambiguous action choices | The right subagent sees the intended action but selects a similar action or skips the lookup. | Give each action a clear purpose and specify the input it needs and when to call it. |
| Missing or changed grounding | The right action returns different data, or the final answer changes after valid action output. | Fix retrieval, input or output mappings, and instructions that conflict with the returned facts. |
| Filters, variables, or permissions | The action is absent or fails for a specific user or channel. | Populate context before evaluating filters and grant the executing identity the required access. |
| Business rules left to the model | Required validation or sequencing fails intermittently, or the agent pauses partway. | Put the validation and sequence into one Flow, Apex action, or deterministic Agent Script path. |

## How do I fix Agentforce regressions after switching to GPT-5.6 Luna?
{: #fix}

Fix routing and availability in Agentforce Builder. If Luna is inferring a value that Salesforce already stores, give the agent a dedicated action that reads the value. The example below uses Case Status in an internal employee agent.

### Bad pattern

```text
For questions about a case, use a record lookup or a summary.
If the status is unclear, infer it from recent activity.
```

### Fixed pattern

Use **Get Case Status by Record ID** when the user asks for the status of a specific Case. Ask for the Case record ID if it is missing. Report the returned status only when `found` is true. If the lookup fails, say that the status could not be retrieved.

The Apex action reads Case Status in user mode. It gives the same unavailable result for bad IDs and records the executing user cannot read. For an external service agent that runs as a shared agent user, verify the customer's access to the specific case before exposing a lookup like this. [Salesforce Apex user-mode operations](https://developer.salesforce.com/docs/atlas.en-us.apexcode.meta/apexref/apex_classes_enforce_usermode.htm)

`SfxCaseStatusAction.cls`

```apex
public with sharing class SfxCaseStatusAction {
    public class Request {
        @InvocableVariable(required=true
            description='The Salesforce Case record ID, not the case number.')
        public String caseRecordId;
    }

    public class Result {
        @InvocableVariable(description='Whether the case status was retrieved.')
        public Boolean found;

        @InvocableVariable(description='Current Case Status when found is true.')
        public String status;
    }

    @InvocableMethod(label='Get Case Status by Record ID'
        description='Read the current status of a specific Salesforce Case.')
    public static List<Result> lookup(List<Request> requests) {
        List<Id> orderedIds = new List<Id>();
        Set<Id> caseIds = new Set<Id>();

        for (Request item : requests) {
            Id caseId = item == null ? null : parseCaseId(item.caseRecordId);
            orderedIds.add(caseId);
            if (caseId != null) {
                caseIds.add(caseId);
            }
        }

        Map<Id, Case> casesById = new Map<Id, Case>();
        if (!caseIds.isEmpty()) {
            try {
                casesById = new Map<Id, Case>([
                    SELECT Id, Status FROM Case
                    WHERE Id IN :caseIds
                    WITH USER_MODE
                ]);
            } catch (QueryException accessError) {
                // Return unavailable if the query cannot read Case or Status.
                casesById.clear();
            }
        }

        List<Result> results = new List<Result>();
        for (Id caseId : orderedIds) {
            Case matchedCase = caseId == null ? null : casesById.get(caseId);
            Result output = new Result();
            output.found = matchedCase != null;
            output.status = matchedCase == null ? null : matchedCase.Status;
            results.add(output);
        }
        return results;
    }

    private static Id parseCaseId(String rawId) {
        if (String.isBlank(rawId)) {
            return null;
        }
        try {
            Id recordId = Id.valueOf(rawId.trim());
            return recordId.getSObjectType() == Case.SObjectType
                ? recordId : null;
        } catch (Exception invalidId) {
            return null;
        }
    }
}
```

`SfxCaseStatusActionTest.cls`

```apex
@IsTest
private class SfxCaseStatusActionTest {
    @IsTest
    static void returnsStoredStatusInRequestOrder() {
        Case fixture = new Case(Subject='Luna regression fixture', Origin='Phone');
        insert fixture;
        Case stored = [SELECT Status FROM Case WHERE Id = :fixture.Id];

        Test.startTest();
        List<SfxCaseStatusAction.Result> actual = SfxCaseStatusAction.lookup(
            new List<SfxCaseStatusAction.Request>{
                request('  ' + String.valueOf(fixture.Id) + '  '),
                request('invalid-id'),
                request(String.valueOf(UserInfo.getUserId())),
                request(null),
                request(String.valueOf(fixture.Id))
            }
        );
        Test.stopTest();

        System.assertEquals(5, actual.size());
        System.assertEquals(true, actual[0].found);
        System.assertEquals(stored.Status, actual[0].status);
        for (Integer index : new List<Integer>{1, 2, 3}) {
            System.assertEquals(false, actual[index].found);
            System.assertEquals(null, actual[index].status);
        }
        System.assertEquals(true, actual[4].found);
        System.assertEquals(stored.Status, actual[4].status);
    }

    private static SfxCaseStatusAction.Request request(String recordId) {
        SfxCaseStatusAction.Request input = new SfxCaseStatusAction.Request();
        input.caseRecordId = recordId;
        return input;
    }
}
```

Use this content for both `.cls-meta.xml` files.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ApexClass xmlns="http://soap.sforce.com/2006/04/metadata">
    <apiVersion>65.0</apiVersion>
    <status>Active</status>
</ApexClass>
```

Deploy the classes into a test org first. In the **new Builder**, open **Agentforce Studio → Agents → your agent**. In **Explorer**, open the case-status subagent, hover over **Actions**, click **+ → Create New Action**, then name and open the action. Choose **Apex → Invocable Method → Get Case Status by Record ID**. Keep the input required and include `found` and `status` in agent context. Add the fixed instructions to the subagent and save. [Create a custom action](https://help.salesforce.com/s/articleView?id=ai.agent_actions_custom.htm&language=en_US&type=5)

In the **legacy Builder**, create the action from **Setup → Agentforce Assets → Actions → New Agent Action**. In a sandbox, open the agent from **Setup → Agentforce Agents**. Deactivate the sandbox agent if active, then go to **Subagents → your subagent → This Subagent’s Actions → New** and add the action. Restart Preview. [Add a legacy action](https://help.salesforce.com/s/articleView?id=copilot_actions_add.htm&language=en_US&type=5)

## How do I diagnose wrong Agentforce actions and answers?
{: #diagnosis}

Replay a failing request with the same agent configuration, conversation history, user, channel, context variables, and fixture record. Compare the baseline and Luna traces through the first failed step before editing instructions.

1. **Verify the version and model.** Record the active production version before opening a draft. In the new Builder, use **Agentforce Studio → Agents → your agent → Preview** and open the **Trace** panel. Test the same configuration with each model where available. If changing the model requires a separate draft, compare the drafts and keep the model as the only change. Check for an Agent Script `model_config` override on the subagent. In legacy, use **Setup → Agentforce Agents → your agent → Open in Builder**, then **Conversation Preview** and the plan canvas. [New Builder testing](https://help.salesforce.com/s/articleView?id=ai.agent_preview_and_test.htm&language=en_US&type=5), [Legacy Builder workspace](https://help.salesforce.com/s/articleView?id=ai.agent_builder_explore.htm&language=en_US&type=5), [Agent Script model overrides](https://developer.salesforce.com/docs/ai/agentforce/guide/ascript-model.html)
2. **Check routing.** In new Builder Canvas, inspect the **Agent Router** and the selected subagent under **Explorer**. In legacy, open **Subagents → your subagent → Subagent Configuration**. Give Case Status a description that covers progress on existing cases. Give Troubleshooting a description that covers steps to resolve a product problem. Change the name and classification description when the router picks the wrong subagent. Salesforce says the scope and instructions are read after selection. [Salesforce routing diagnosis](https://help.salesforce.com/s/articleView?id=005391239&language=en_US&type=1)
3. **Check action selection.** Open the subagent’s **Actions** in the new Builder or **This Subagent’s Actions** in legacy. Compare the actions offered to the model. Remove a redundant action or specify when each action applies. For a required call with inputs already set, use a logic instruction such as `run @actions.<action_name>` in the new Builder. Use the existing action’s API name and bind its input and output variables. The logic runs when the selected subagent reaches that instruction. [Agent Script actions](https://developer.salesforce.com/docs/ai/agentforce/guide/ascript-ref-actions.html)
4. **Check data before rewriting the answer.** Compare the actual action inputs and outputs with the final reply. For a Flow action, open **Setup → Flows → your flow → Debug** and replay the traced inputs in a sandbox. For a Knowledge action, check **Setup → Agentforce Data Library**, then the agent’s **Data** tab. Verify the assigned library is **Ready** and inspect the retrieved content. If the correct action data reached the model but the reply was rewritten, review the subagent’s scope and conflicting instructions. Agentforce can revise a reply during its grounding check. [Knowledge action setup](https://help.salesforce.com/s/articleView?id=ai.agent_setup_data_sources.htm&language=en_US&type=5), [Grounding and response validation](https://help.salesforce.com/s/articleView?id=005391239&language=en_US&type=1)
5. **Check filters and access.** In new Builder **Preview → Context Variables**, set the values the real channel supplies and restart Preview after changing them. Check where each variable gets its value before a filter uses it. Compare a blank value with a populated one. In **Setup → Permission Sets → the assigned permission set**, check **Object Settings**, **Apex Class Access**, and **Enabled Agent Access** where applicable. Verify record sharing with the actual running identity. For affected live sessions, use **Agentforce Studio → Sessions & Intents** where tracing is available. [Agentforce behavior issues](https://help.salesforce.com/s/articleView?id=005305511&language=en_US&type=1), [Session tracing](https://help.salesforce.com/s/articleView?id=ai.generative_ai_optimize_use.htm&language=en_US&type=5)
6. **Check skipped steps and pauses.** If Agentforce stops and asks the user to proceed, check for repeated calls, failed actions, or validation loops. Salesforce documents a limit of **8 LLM calls per user utterance**. Put required ordered steps into one autolaunched Flow or invocable Apex action so each intermediate decision can run in code. [Salesforce LLM call limit](https://help.salesforce.com/s/articleView?id=005232513&language=en_US&type=1)

## How do I reproduce an Agentforce regression safely in Developer Edition?
{: #reproduce}

Use an Agentforce-enabled Developer Edition org with a test-only employee agent and a synthetic Case. A model comparison requires both models to be available in the org. If Developer Edition offers only one, use it to rehearse the trace and use an eligible sandbox for the before-and-after comparison.

1. Use the special Developer Edition org linked from Trailhead. In **Setup → Salesforce Go**, find **Agentforce Studio** and turn it on if needed. Open **App Launcher → Agentforce Studio → Agents → New Agent** and choose the **Agentforce Employee Agent** template. Keep the agent unpublished for Preview. [Developer Edition setup](https://trailhead.salesforce.com/content/learn/projects/quick-start-create-employee-agents-in-agentforce/enable-agentforce-and-review-default-topics-and-actions), [Employee agent creation](https://trailhead.salesforce.com/content/learn/projects/quick-start-create-employee-agents-in-agentforce/create-two-employee-agents)
2. Create a synthetic Case and record its ID and current Status. Add the case-status action. To reproduce the weak setup, also offer a generic record summary for case progress in the same subagent. Keep the test actions read-only.
3. In **Preview → Simulate**, try “What is the status of case record `<id>`?” and “Has case record `<id>` been closed?” Use fresh conversations. Compare which action gets picked. Then use **Live Test** in the test org to verify the real action input, returned status, and final answer. Run a missing-ID case and a case with a user who lacks access. [Simulate and Live Test modes](https://help.salesforce.com/s/articleView?id=ai.agent_simulate_and_live_modes.htm&language=en_US&type=5)
4. Apply the fixed configuration and replay the same cases. A pass requires the expected lookup when the ID is available, the persisted status for an accessible Case, and no status disclosure for an inaccessible Case. The overlapping actions can cause intermittent failures, so repeat the same prompts on each model.

## How do I prevent Agentforce regressions on the next model change?
{: #prevent}

Keep regression cases that check business outcomes across model versions. Require the intended action, correct record values, and expected side effects before activation. Allow wording to vary when those checks pass.

Include real phrasings, ambiguous requests, wrong or missing IDs, restricted users, and multi-turn context. For write actions, check the record after the turn and check for duplicate writes after retries. [Salesforce integration retries and idempotency](/blog/salesforce-integration-retries-idempotency/)

In **Agentforce Studio → Tests → New Suite**, select the committed version explicitly. Download the CSV template under test data and reuse the same cases for both versions. Review failed cases against their traces. For an employee agent, replay multi-turn cases manually in Builder Preview because Testing Center conversation-level testing excludes employee agents. Salesforce recommends **10–15 subagents** and **no more than 15 actions per subagent** for performance and consistency. [Create a test suite](https://help.salesforce.com/s/articleView?id=ai.agent_studio_testing_center_create_suite.htm&language=en_US&type=5), [CSV test data](https://help.salesforce.com/s/articleView?id=ai.agent_studio_testing_center_add_data.htm&language=en_US&type=5), [Salesforce sizing guidance](https://help.salesforce.com/s/articleView?id=005316445&language=en_US&type=1)

After sandbox sign-off, commit and activate the verified new Builder version. Keep the prior version and record which reasoning model is still available to it. Activation can restore prior configuration while model availability depends on Salesforce’s rollout and retirement schedule. [Salesforce agent version behavior](https://help.salesforce.com/s/articleView?id=ai.agent_setup_create_upgrade.htm&language=en_US&type=5)

## Related errors
{: #related-errors}

Use the exact error or symptom to tell an access failure, a planner limit, and a configuration error apart.

- **“Something went wrong. Refresh conversation and try again.”** For an Employee Agent whose chat fails to start, check **Enabled Agent Access**. Salesforce documents this as one cause of the generic error. [Salesforce Help](https://help.salesforce.com/s/articleView?id=005104787&language=en_US&type=1)
- **Agent Instructions Do Not Execute Completely in One Go.** If Agentforce pauses and asks for “Proceed,” check the 8-call limit and simplify the sequence. [Salesforce Help](https://help.salesforce.com/s/articleView?id=005232513&language=en_US&type=1)
- **`STATIC_PLAN_RETRIEVAL_UNPROCESSABLE`.** Check that the plan’s referenced resources exist and that the request targets the correct org. [Salesforce developer error reference](https://developer.salesforce.com/docs/ai/agentforce/guide/error-ref-agent-enablement-core.html)
- **`List index out of bounds: 0`.** If the trace shows that Apex ran and threw this exception, check for an empty result before accessing the first item. [Fix an empty list in an Agentforce Apex action](/blog/list-index-out-of-bounds-salesforce/)

## Official sources
{: #official-sources}

Salesforce documents the two model transitions separately. Use the note for the Builder that owns the affected version.

- Winter ’27 release chronology, October and November 2026. [Agentforce and Generative AI release notes](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5)
- Legacy switch and retesting instructions, October 2026. [Salesforce Help](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein_models_legacy_builder_model_change.htm&language=en_US&type=5), [October 16 Trailblazer notice](https://trailhead.salesforce.com/trailblazer-community/feed/0D5KX00000jAVZw0AO)
- Routing, grounding, and trace diagnosis, published August 20, 2026. [Salesforce troubleshooting guide](https://help.salesforce.com/s/articleView?id=005391239&language=en_US&type=1)
- Agent Script model settings and supported model IDs, checked December 12, 2026. [Configure reasoning models](https://developer.salesforce.com/docs/ai/agentforce/guide/ascript-model.html), [Supported models](https://developer.salesforce.com/docs/ai/agentforce/guide/supported-models.html)

## Solution kit
{: #solution-kit}

Routing, filters, and grounding fixes can be saved in Builder without an Apex deployment. Deploy the four files below only if you are adding the example Case Status action. Org execution was unavailable for this article. Run the included test in your own test org before connecting the action.

For a configuration-only legacy model switch, use **App Launcher → Agentforce Agents → agent name → Description → Edit**. Replace `#agent_new_gpt_model:off#` if present, or append `#agent_new_gpt_model:on#` if no marker is present. Save and verify in Preview and a sandbox. For the new Builder, open the affected agent from **Agentforce Studio → Agents** and use **Upgrade Now** when available. Verify the resulting model and run the same regression cases before activation. [Legacy model switch](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein_models_legacy_builder_model_change.htm&language=en_US&type=5), [New Builder rollout details](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein_copilot.htm&language=en_US&type=5)

Add these files to a Salesforce DX project.

```text
force-app/main/default/classes/SfxCaseStatusAction.cls
force-app/main/default/classes/SfxCaseStatusAction.cls-meta.xml
force-app/main/default/classes/SfxCaseStatusActionTest.cls
force-app/main/default/classes/SfxCaseStatusActionTest.cls-meta.xml
```

From the project root, run the commands with `luna-lab` set to your authorised Developer Edition or sandbox alias. If your org requires extra Case fields, add valid fixture values before running the test. [Deploy command](https://developer.salesforce.com/docs/platform/salesforce-cli-reference/guide/cli_reference_project_deploy_start.html), [Apex test command](https://developer.salesforce.com/docs/platform/salesforce-cli-reference/guide/cli_reference_apex_run_test.html)

```bash
sf project deploy start \
  --metadata ApexClass:SfxCaseStatusAction \
  --metadata ApexClass:SfxCaseStatusActionTest \
  --target-org luna-lab \
  --test-level RunSpecifiedTests \
  --tests SfxCaseStatusActionTest \
  --wait 20

sf apex run test \
  --class-names SfxCaseStatusActionTest \
  --target-org luna-lab \
  --result-format human \
  --code-coverage \
  --wait 20
```

After the tests pass, register the Apex action in the case-status subagent, verify the executing user’s access, and run the Preview cases. Apex tests verify the lookup. Preview verifies whether Agentforce selects it and reports its result.

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.
