---
topic_research:
  source: "research"
  new_market: true
  scores: {"demand": 2, "ai_fit": 3, "gap": 3, "timely": 3}
  evidence:
    - "https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5"
    - "https://help.salesforce.com/s/articleView?id=sf.copilot_considerations.htm&language=en_US&type=5"
layout: blog-post
sfx_blog: true
featured: false
title: "Ground Agentforce with Retriever Actions"
seo_title: "Retriever Actions in Salesforce Agentforce"
description: "Ground Salesforce Agentforce in Data 360 with Retriever Actions. Add an Individual retriever to a subagent and verify retrieval without a prompt template."
date: 2026-12-13 10:23:00 +0530
last_modified_at: 2026-12-13 10:23:00 +0530
permalink: /blog/agentforce-retriever-actions-data-grounding/
primary_category: "Salesforce Troubleshooting"
series: "Data Cloud RAG"
categories:
  - salesforce-ai
tags:
  - salesforce agentforce retrievers
  - retriever actions
  - data 360
  - agentforce builder
  - retrieval augmented generation
  - salesforce troubleshooting
reading_time: "9 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/agentforce-retriever-actions-data-grounding.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: Builders must ground an agent on Data 360 retrieval without routing every request through a separate prompt-template action."
proficiency: "Intermediate"
answer: "Salesforce Agentforce can ground a subagent directly in Data 360 using Retriever Actions (Beta). If retrieval currently runs through a prompt template, create a Retriever action in Agentforce Assets, select an Individual or express-library retriever, and add the action to the subagent. Fill every required input and verify the action in Live Test."
faq:
  - q: "Can Agentforce use a Data 360 retriever without a prompt template?"
    a: "Yes. In an eligible org, create a Retriever Action (Beta), add it to a subagent, and configure the action’s required inputs and instructions."
  - q: "Why is Retriever missing from Reference Action Type in Agentforce?"
    a: "Open Setup → Agentforce Assets → Actions → New Agent Action and check the dropdown there. If Retriever is absent, verify the org’s Winter ’27 beta availability, edition, and entitlement."
  - q: "Can I use an ensemble retriever as an Agentforce Retriever Action?"
    a: "Salesforce lists Individual and express-library retrievers as eligible. If different questions need different indexes, add an Individual retriever action for each source and tell the subagent when to use each one."
  - q: "Why does the retriever work in testing but return nothing in my service agent?"
    a: "Check the action’s actual inputs in Agentforce Builder’s Live Test trace. If an admin test returns the expected chunks with the same inputs, verify that the runtime Agent User can access the correct data space and, for Knowledge, the relevant object, fields, and categories."
  - q: "Do Agentforce actions pick up changes from the Asset Library?"
    a: "An action added to a subagent is a local copy for that agent version. Apply the changes to the local action or replace it with a fresh copy, then test, commit, and activate the new version."
extra_css:
  - /assets/css/blog.css
toc:
  - id: what-retriever-actions-do
    label: "What Retriever Actions do"
  - id: causes
    label: "Why direct grounding fails"
  - id: configure
    label: "Configure direct retrieval"
  - id: diagnose
    label: "Diagnose retrieval failures"
  - id: reproduce
    label: "Reproduce in Developer Edition"
  - id: prevent
    label: "Prevent regressions"
  - id: related-errors
    label: "Related errors"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

Your Agentforce support agent already retrieves policy documents through a Prompt Builder action, and you need the subagent to search the same Data 360 content directly.

## What do Retriever Actions do in Salesforce Agentforce?
{: #what-retriever-actions-do}

A Retriever Action makes a Data 360 retriever available to an Agentforce subagent. The retriever returns relevant content from an index, and the subagent uses that content to answer the question.

Salesforce added Retriever Actions (Beta) to the Winter ’27 release notes the week of **November 2, 2026**. Availability rolls out by org. In Agentforce Builder, you can attach several retriever actions to a subagent and give each action a distinct purpose. For example, the subagent can search a returns policy for refund questions and a product guide for installation questions. [Winter ’27 release notes](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5) · [Use a Retriever Action](https://help.salesforce.com/s/articleView?id=ai.data_library_retriever_action.htm&language=en_US&type=5)

Replace the prompt-template action if its only job is to fetch material for the subagent’s answer. If the template also classifies requests or produces structured output used elsewhere, preserve that behavior when you switch the retrieval path.

## Why does direct Data 360 grounding fail in Agentforce?
{: #causes}

First check whether **Retriever** appears as an action type and whether the intended retriever appears as a reference. If both are available, use the Live Test trace to find out whether the action was skipped, failed, returned no relevant content, or returned content the agent had trouble using.

The table follows the checks you can make in order. Salesforce does not publish failure-frequency data for Retriever Actions.

| Cause | How to confirm | Fix |
| --- | --- | --- |
| Retriever Actions beta is unavailable in the org | **Retriever** is missing under **Reference Action Type**. | Check Winter ’27 rollout, edition, and entitlement. Keep the existing prompt-template action until the beta is available. |
| Unsupported type or inactive Individual retriever | **Retriever** is present, but the intended retriever is missing from **Reference Action**. | Verify the type. Activate the intended Individual retriever version in AI Models, or select an eligible express-library retriever. |
| Action configuration or routing is incomplete | The trace shows the wrong subagent, a skipped action, a missing input, or retrieved content that isn’t available for reasoning. | Set clear action instructions, populate required inputs, and include the retrieval output in agent context where the setting is shown. |
| Content isn’t indexed or is filtered out | The library is still processing, or the same query fails to return the expected chunk in Retriever Playground. | Finish indexing or correct the data space, index, mappings, or filters. Rerun the query before changing agent instructions. |
| Runtime user lacks access | The expected content appears in an admin test with the same inputs but is absent when the service agent runs. | Check the Agent User’s data-space and source permissions. For Knowledge, check article visibility, object and field access, and data categories. |
| The active agent uses an old action copy | The Asset Library action or a draft has the fix, but the active version still uses older settings. | Update the local action in a new draft. Live test, commit, and activate that version. |

## How do I ground Agentforce with a Retriever Action?
{: #configure}

Create a custom action with **Retriever** as its reference type, then add it to the subagent that answers questions about the source. An existing Data 360 Individual retriever can supply the content directly.

**Existing pattern** for a template used only for grounding

```text
Subagent → Prompt Template action → Data 360 retriever
         → Generated response from the template → Agent reply
```

**Direct pattern** with a Retriever Action

```text
Subagent → Retriever action → Data 360 retriever
         → Retrieved content in agent context → Agent reply
```

1. Open **Setup → Agentforce Assets → Actions → New Agent Action**. Select **Retriever** for **Reference Action Type**. Under **Reference Action**, choose your Individual retriever. Name the action `Search Returns Policy`, set its API name to `Search_Returns_Policy`, and click **Finish**. If you need to build a retriever first, open **Data 360 → AI Models → Retrievers → New Retriever**. Choose **Individual Retriever**, then select the data space, data model object, and search index. Select the return fields that contain the answer text, save, and activate the intended version. [Create a Custom Action](https://help.salesforce.com/s/articleView?id=ai.agent_actions_custom.htm&language=en_US&type=5) · [Create an Individual Retriever](https://help.salesforce.com/s/articleView?id=data.c360_a_ai_retriever_create.htm&language=en_US&type=5) · [Activate a Retriever Version](https://help.salesforce.com/s/articleView?id=data.c360_a_ai_retriever_version_activate.htm&language=en_US&type=5)
2. Open **App Launcher → Agentforce Studio → Agents** and select your agent. In Builder’s **Explorer**, click **+** for the support subagent and select **Add from Asset Library**. Find **Search Returns Policy** and click **Add to Agent**. Open the action on the subagent to edit the local copy. [Use a Retriever Action](https://help.salesforce.com/s/articleView?id=ai.data_library_retriever_action.htm&language=en_US&type=5)
3. Review the fields on the action detail page. For the query input, describe how to use the customer’s question and preserve details such as product names. Supply values or mappings for any other required fields your retriever exposes. Where **Include in agent context** is available, enable it for the output that contains the retrieved content. [Create a Custom Action](https://help.salesforce.com/s/articleView?id=ai.agent_actions_custom.htm&language=en_US&type=5)
4. In the subagent’s reasoning instructions, paste the text below. If your action has a different label, replace **Search Returns Policy** with that label. Remove the old retrieval-only prompt-template action and its references from the draft so the same questions lead to one retrieval path.

   ```text
   Before answering a question about returns, refund windows, or
   returns eligibility, use Search Returns Policy. Search using
   the customer's question and include any product or order details
   relevant to the policy. Base the answer on the retrieved policy.
   If a detail needed to choose the policy is missing, ask for it.
   If the retrieved content does not answer the question, say you
   could not verify the policy.
   ```

5. Save the draft and open **Preview → Live Test**. Ask a question whose answer appears in the index. Open **Trace** and verify the selected subagent, the **Search Returns Policy** call, the query input, and the returned passage. Then ask a question outside the subagent’s retrieval scope and confirm the action stays idle. When both checks pass, click **Commit Version** and activate the tested version when you’re ready to serve traffic. [Test Your Agent in Agentforce Builder](https://help.salesforce.com/s/articleView?id=ai.agent_test_in_builder.htm&language=en_US&type=5) · [Versioning and Editing Agents](https://help.salesforce.com/s/articleView?id=ai.agent_versions_lifecycle.htm&language=en_US&type=5)

## How do I diagnose a missing or failing Retriever Action?
{: #diagnose}

Check availability in **Agentforce Assets**, then use **Live Test → Trace** to isolate the first step that fails. If the action runs with the expected query but returns nothing, run the same query against the retriever itself before changing the agent.

1. **No Retriever option.** Go to **Setup → Agentforce Assets → Actions → New Agent Action**. If **Retriever** is absent, confirm Data 360 setup in **Setup → Data Cloud Setup Home** and check the org’s entitlement. Salesforce Help lists Lightning Experience in Enterprise, Performance, and Unlimited with the applicable Einstein or Agentforce add-on, or Agentforce Foundations. Check beta availability in the target org before scheduling a cutover. [Use a Retriever Action](https://help.salesforce.com/s/articleView?id=ai.data_library_retriever_action.htm&language=en_US&type=5) · [Salesforce developer environment setup](https://developer.salesforce.com/docs/ai/agentforce/guide/agent-dx-set-up-env.html)
2. **Retriever option exists, but your retriever is missing.** In **Data 360 → AI Models → Retrievers**, open the record and inspect its type and version. Salesforce lists Individual and express-library retrievers for direct actions. If the Individual retriever has an inactive version you intend to use, select it and click **Activate**. If an ensemble combines several sources, separate actions can route different questions to different sources. Keep your existing implementation if a single request depends on combined ensemble results until you validate equivalent behavior. [Agentforce Considerations](https://help.salesforce.com/s/articleView?id=sf.copilot_considerations.htm&language=en_US&type=5) · [Activate a Retriever Version](https://help.salesforce.com/s/articleView?id=data.c360_a_ai_retriever_version_activate.htm&language=en_US&type=5)
3. **The trace shows no call or an incomplete call.** In **Agentforce Studio → Agents → your agent → Explorer**, expand the intended subagent and open the action. If the trace selected another subagent, fix routing first. If the right subagent skipped the action, check its reasoning instructions and the action description. If the action ran with missing values, populate the required inputs and start a new preview session. Salesforce documents that missing required inputs cause the action to fail. Salesforce’s Retriever Action docs do not confirm `412 Precondition Failed` or `Invalid Config` as retriever-specific diagnostics. [Use a Retriever Action](https://help.salesforce.com/s/articleView?id=ai.data_library_retriever_action.htm&language=en_US&type=5) · [Test Your Agent in Agentforce Builder](https://help.salesforce.com/s/articleView?id=ai.agent_test_in_builder.htm&language=en_US&type=5)
4. **The action runs but retrieval is empty.** For library-backed content, open **Setup → Agentforce Data Library** and check the status card. Wait for indexing to finish or open the link for the stalled stage. For custom ingestion, use **Data 360 → Data Streams**, **Data Explorer**, and **Search Index** to check the source run, the mapped records, and the index. Then open **AI Models** and select **Test Retriever** from the Individual retriever’s action menu. Search for a phrase from a known document and inspect the returned chunks. If the document exists in Data Explorer but the expected chunk is missing, verify the selected index, indexed fields, and retriever filters. Salesforce excludes automatically created default retrievers from this Playground test. [Agentforce Data Library Troubleshooting](https://help.salesforce.com/s/articleView?id=ai.data_library_troubleshooting.htm&language=en_US&type=5) · [Test an Individual Retriever](https://help.salesforce.com/s/articleView?id=data.c360_a_ai_retriever_test_create.htm&language=en_US&type=5)
5. **An admin finds the content but the service agent doesn’t.** Identify the service agent’s assigned **Agent User**. In **Setup → Users**, open that user and review permission set assignments. In **Setup → Permission Sets → the assigned set → Data Cloud Data Space Management**, check access to the retriever’s data space. For Knowledge, check **Object Settings → Knowledge** for read access to the object and indexed fields, **App Permissions** for **Allow View Knowledge**, and the user’s effective data-category visibility. Give the Agent User the access needed for the intended source, then rerun the same question in the service agent. [Associate a Permission Set with a Data Space](https://help.salesforce.com/s/articleView?id=data.c360_a_data_spaces_associate_perm_sets.htm&language=en_US&type=5) · [Salesforce Knowledge retrieval access](https://help.salesforce.com/s/articleView?id=005228931&language=en_US&type=1)
6. **The draft works but the active agent still behaves the old way.** Compare the active and draft versions using the Builder header’s version dropdown. Asset Library edits don’t sync to the local copy. Update the draft’s local action, or save its instructions and mappings before removing and re-adding the action from the Asset Library. Restore those settings and any action references, then test, commit, and activate. [Use a Retriever Action](https://help.salesforce.com/s/articleView?id=ai.data_library_retriever_action.htm&language=en_US&type=5) · [Versioning and Editing Agents](https://help.salesforce.com/s/articleView?id=ai.agent_versions_lifecycle.htm&language=en_US&type=5)

## How do I reproduce direct Agentforce retrieval in Developer Edition?
{: #reproduce}

Use a Developer Edition org provisioned with Agentforce and Data 360, and verify that **Retriever** is in the action type picker. Salesforce documents Developer Edition for Agentforce development, but its Retriever Action help page does not list Developer Edition in the required editions. If the picker is missing, use an eligible sandbox with Data 360 access. [Salesforce developer environment setup](https://developer.salesforce.com/docs/ai/agentforce/guide/agent-dx-set-up-env.html) · [Use a Retriever Action](https://help.salesforce.com/s/articleView?id=ai.data_library_retriever_action.htm&language=en_US&type=5)

1. Save the following text locally as `returns-policy.txt`.

   ```text
   Demo returns policy
   Unopened Blue Kite accessories can be returned within
   17 calendar days of delivery.
   ```

2. In the test org, go to **Setup → Agentforce Data Library → New Library**. Name it `Demo Returns`, add a description, and save. Open **Add Data → Upload Files**, upload `returns-policy.txt`, and save. Wait until the file is indexed and the library is ready. Use the status card to identify the generated search index. [Create a Data Library](https://help.salesforce.com/s/articleView?id=ai.data_library_create.htm&language=en_US&type=5) · [Use Uploaded Files](https://help.salesforce.com/s/articleView?id=ai.data_library_file_upload.htm&language=en_US&type=5)
3. In **Data 360 → AI Models → Retrievers**, create and activate an **Individual Retriever** over that index. Include the text field in the retriever output. Use it as the reference for **Search Returns Policy** and attach the action to a draft support subagent.
4. Before attaching the action, ask the draft agent, “How long do I have to return an unopened Blue Kite accessory?” Keep the demo library out of other actions so the trace shows the baseline without a retrieval call. After attaching and configuring the action, start a fresh **Live Test** session and ask the same question. The test passes when the trace shows the action returning the demo passage and the reply states **17 calendar days from delivery**. Ask about opened accessories in a fresh session and verify the agent does not extend the policy to an unsupported case.

These are documentation-based reproduction steps. The example was not run in a Salesforce org.

## How do I prevent Retriever Action regressions?
{: #prevent}

Keep a known-answer test, an out-of-scope test, and an access test for each subagent that uses Data 360. Rerun them whenever you change the retriever version, the local action, or the runtime user’s permissions.

Record the action API name, retriever name, data space, and active agent version so another admin can trace a failing request. A Data 360 retriever has **one active version** at a time. An Individual retriever supports **up to 10 filter conditions**. Before activating a retriever change, test the same questions against the candidate configuration and check for expected chunks, especially where filters overlap. [Activate a Retriever Version](https://help.salesforce.com/s/articleView?id=data.c360_a_ai_retriever_version_activate.htm&language=en_US&type=5) · [Retriever Filters Reference](https://help.salesforce.com/s/articleView?id=data.c360_a_retriever_filter_reference.htm&language=en_US&type=5)

For Salesforce record visibility checks, see [Why Can This Salesforce User See the Record?](/blog/why-salesforce-user-can-see-record/)

## Related errors
{: #related-errors}

Prompt Builder resource errors and legacy Knowledge bindings can look like direct retrieval failures. Start with the Salesforce screen or trace where the message appeared.

- **“Error occurred while resolving data providers; cannot describe data provider”** in Prompt Builder. Open **Resources** and confirm that the referenced retriever, flow, or Apex class still exists and is accessible. [Troubleshoot Prompt Builder](https://help.salesforce.com/s/articleView?id=ai.prompt_builder_troubleshoot.htm&language=en_US&type=5)
- **`ragFeatureConfigId` is empty** in the legacy **Answer Questions with Knowledge** path. Open the agent’s Knowledge configuration, remove the library association, save, reopen the agent, and add the library again. [Salesforce Data Library setup and troubleshooting](https://help.salesforce.com/s/articleView?id=004333412&language=sv&type=1)
- **“We couldn’t fetch the data space / data libraries”** in Agentforce Data Library setup. Verify that the setup user can access Data 360 and that **Data Spaces** is available in the Data 360 app. [Salesforce Data Library setup and troubleshooting](https://help.salesforce.com/s/articleView?id=004333412&language=sv&type=1)

## Official sources
{: #official-sources}

Salesforce’s Winter ’27 release notes establish the beta, and Salesforce Help documents the action setup, supported retrievers, and test steps. References checked December 13, 2026.

- Winter ’27 announcement added the week of November 2, 2026. [Agentforce and Generative AI release notes](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5)
- Action eligibility, required inputs, and version-specific copies. [Use a Retriever Action](https://help.salesforce.com/s/articleView?id=ai.data_library_retriever_action.htm&language=en_US&type=5) · [Agentforce Considerations](https://help.salesforce.com/s/articleView?id=sf.copilot_considerations.htm&language=en_US&type=5)
- Independent retrieval tests and Agentforce execution traces. [Test an Individual Retriever](https://help.salesforce.com/s/articleView?id=data.c360_a_ai_retriever_test_create.htm&language=en_US&type=5) · [Test Your Agent in Agentforce Builder](https://help.salesforce.com/s/articleView?id=ai.agent_test_in_builder.htm&language=en_US&type=5)
- Runtime Knowledge access, published November 19, 2025. [Agent Not Returning Expected Knowledge Articles](https://help.salesforce.com/s/articleView?id=005228931&language=en_US&type=1)

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.

## Solution kit
{: #solution-kit}

This is a configuration-only fix. No SFDX files or CLI deployment are needed when you configure it in the target org. `returns-policy.txt` is optional test data.

1. **Data 360 → AI Models → Retrievers** → open the Individual retriever, select the intended version, and click **Activate** if needed.
2. **Setup → Agentforce Assets → Actions → New Agent Action** → select **Retriever** and the reference retriever, name the action, and click **Finish**.
3. **Agentforce Studio → Agents → your agent → Explorer** → click **+** on the target subagent, select **Add from Asset Library**, and click **Add to Agent** for the action.
4. Open the subagent’s action, complete its required inputs, make the retrieval output available for reasoning, and save the subagent instructions.
5. **Preview → Live Test → Trace** → verify the query, returned passage, and grounded reply. Click **Commit Version**, then **Activate** when the version is ready for traffic.
