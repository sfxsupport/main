---
topic_research:
  source: "research"
  new_market: true
  scores: {"demand": 2, "ai_fit": 3, "gap": 2, "timely": 3}
  evidence:
    - "https://help.salesforce.com/s/articleView?id=release-notes.rn_change_log.htm&language=en_US&type=5#L4354"
    - "https://help.salesforce.com/s/articleView?id=ai.agent_setup_express_library.htm&language=en_US&type=5"
layout: blog-post
sfx_blog: true
featured: false
title: "Ground Agentforce on PDFs Without Data 360 Credits"
seo_title: "Agentforce Data Library Express PDF Grounding Guide"
description: "Fix Agentforce Data Library Express PDF retrieval issues. Check indexing, configure the retriever and verify answers without Data 360 credits."
date: 2026-12-28 10:55:00 +0530
last_modified_at: 2026-12-28 10:55:00 +0530
permalink: /blog/agentforce-data-library-express-pdf-grounding/
primary_category: "Salesforce Troubleshooting"
series: "Data Cloud RAG"
categories:
  - salesforce-ai
tags:
  - agentforce data library express pdf
  - agentforce
  - data library express
  - data 360
  - pdf indexing
  - retrieval augmented generation
  - agentforce builder
reading_time: "9 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/agentforce-data-library-express-pdf-grounding.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: Admins need to verify that eligible PDFs are indexed and that the agent retrieves the right passage without consuming Data 360 credits for the library."
proficiency: "Intermediate"
answer: "Agentforce Data Library Express grounds agents on English PDF text without consuming Data 360 credits for the library. Missing answers often result from scanned pages, incomplete indexing or the wrong retriever action. Upload searchable PDFs through Agentforce Studio, wait for Ready, then inspect the retriever output in Builder Trace against the original passage."
faq:
  - q: "Does Agentforce Data Library Express consume Data 360 credits?"
    a: "Express libraries use their own indexing tool and consume no Data 360 credits. Their files and indexes count towards Data 360 storage allocation. Other Agentforce usage can still incur charges."
  - q: "Why does Agentforce ignore my PDF even when the file shows Ready?"
    a: "Ready confirms that indexing has completed. Express skips images and graphics, and the agent can still select the wrong retriever. Check whether the passage contains searchable English text and inspect the action output in Trace."
  - q: "What is the PDF size limit for Agentforce Data Library Express?"
    a: "Salesforce documents a maximum of 1,000 files and 100 MB in total per Express library. The Express limits documentation does not specify a separate maximum size for an individual PDF."
  - q: "Can Agentforce Data Library Express read scanned PDFs?"
    a: "Express indexes English text and skips images. Run optical character recognition on scanned documents before uploading them, then check that you can copy the relevant passage as readable text."
  - q: "Can one Agentforce agent use multiple Express libraries?"
    a: "Yes. Each Express library has its own retriever action. Give each action a specific description and tell the subagent which action to use for each type of question."
extra_css:
  - /assets/css/blog.css
toc:
  - id: express-pdf-grounding
    label: "How Express grounding works"
  - id: pdf-retrieval-causes
    label: "Why PDF retrieval fails"
  - id: configure-express-library
    label: "Working configuration"
  - id: diagnose-pdf-retrieval
    label: "Diagnose retrieval"
  - id: reproduce-developer-edition
    label: "Developer Edition test"
  - id: prevent-retrieval-failures
    label: "Prevent retrieval failures"
  - id: related-errors
    label: "Related errors"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

Your agent has a PDF containing the correct policy, but you need to prove that Agentforce retrieves the right passage without consuming Data 360 credits for the library.

Salesforce admins encounter this problem in Agentforce Studio when configuring file-based grounding. A convincing answer in Preview can hide a missing passage, an outdated document or a different action supplying the answer.

**Quick fix:** Open **Agentforce Studio → Your agent → + beside the subagent → Upload Files to data library**. Upload a searchable English PDF. Give the retriever a specific description. Select **Create and Open**. Wait for every file to show `Ready`. Run a Live Test and inspect the retriever action in **Interaction Summary → Trace**.

## What does Agentforce Data Library Express PDF grounding mean?
{: #express-pdf-grounding}

Agentforce Data Library Express (Beta) lets an agent search uploaded documents using an automatically generated index and retriever action. Salesforce charges zero Data 360 credits for the Express library.

Salesforce added the Express library announcement to its [Winter ’27 release notes](https://help.salesforce.com/s/articleView?id=release-notes.rn_change_log.htm&language=en_US&type=5) during the week of November 16, 2026.

The feature changes how admins can configure retrieval-augmented generation (RAG) for straightforward document collections.

When you create an Express library, Agentforce performs four operations.

1. Stores the uploaded files in Data 360.
2. Indexes supported text using its own indexing tool.
3. Creates a retriever action connected to that index.
4. Adds a local copy of the action to your agent.

At runtime, the retriever searches the index and returns relevant information for the agent to use.

### Express Library versus standard Agentforce Data Library

| Capability | Data Library Express (Beta) | Standard Agentforce Data Library |
|---|---|---|
| Data 360 credits for the library | Zero | Consumes credits |
| Libraries per agent | Multiple | One |
| Supported content | English text | Supports more complex content |
| Images and graphics | Skipped | Can interpret visual information |
| Library capacity | 1,000 files and 100 MB total | Supports larger libraries |
| Indexing | Express indexing tool | Data 360 indexing |

Source: [Salesforce — What Are Express Libraries? (Beta)](https://help.salesforce.com/s/articleView?id=ai.data_library_express_learn_about.htm&language=en_US&type=5), reviewed December 28, 2026.

**Storage still matters.** Express source files and indexes count towards your Data 360 storage allocation. Salesforce says storage costs apply when you exceed that allocation.

Agent execution can also generate separate charges. Keep library consumption and [Agentforce action or resolution costs](/blog/agentforce-pay-per-resolution-cost-calculator/) separate when estimating your budget.

## Why does Agentforce Data Library Express PDF retrieval fail?
{: #pdf-retrieval-causes}

PDF retrieval fails when the required text never enters the index, the agent selects the wrong action or the retrieved passage does not contain the answer.

Check these causes in order. The order reflects troubleshooting priority. Salesforce has not published failure-frequency figures for Express libraries.

| Cause | How to confirm | Fix |
|---|---|---|
| Scanned or image-based PDF | Copy the relevant paragraph into a text editor | Apply OCR and upload a searchable PDF |
| Standard library selected | Check how the library was created | Create an Express library through Agentforce Studio |
| Indexing incomplete or capacity exceeded | Check each file status, file count and total size | Reduce the collection and wait for `Ready` |
| Wrong retriever action | Inspect the action selected in Builder Trace | Rewrite the action description and subagent instructions |
| Conflicting document versions | Compare returned passages with the approved PDF | Remove superseded content or separate the collections |
| Missing administrative access | Check the admin's profile and permission sets | Use the documented profile and permission set |
| Outdated local retriever configuration | Compare the agent's action with the Asset Library version | Update the action used by the agent |

A PDF can contain both searchable text and scanned pages. Test the specific paragraph that answers the question. Selecting the document title proves very little about the remaining pages.

## How do I ground Agentforce on PDFs without Data 360 credits?
{: #configure-express-library}

Create an Express library from the subagent, describe when the retriever should run and give the subagent explicit instructions for handling missing evidence. The configuration requires no Apex, Flow or custom search index.

### Bad pattern

A generic retriever description gives the agent little information about when to use the action.

**Retriever description**

```text
Search the files for relevant information.
```

**Subagent reasoning instructions**

```text
Answer customer questions using the knowledge available
to you. Search the documents if necessary.
```

These instructions leave the source, retrieval conditions and fallback behaviour undefined.

### Fixed pattern

The following configuration uses a fictional equipment returns policy. Replace the example policy and action label with your approved content.

**Step 1. Create the Express library**

1. Open the **App Launcher**.
2. Find and select **Agentforce Studio**.
3. Open the agent you want to configure.
4. Click **+** beside the relevant subagent.
5. Select **Upload Files to data library**.
6. Select your searchable English PDFs.

**Step 2. Configure the retriever action**

Enter the following action label.

```text
Search Equipment Returns Policy
```

Enter this description.

```text
Search the approved equipment returns policy for questions
about return deadlines, eligibility, required documents
and exceptions.

Use this action for equipment return questions.

Exclude questions about warranties, shipping charges,
repairs and unrelated products.
```

Click **Create and Open**.

The Express library page displays the upload and indexing status. Wait until every required file displays `Ready`.

**Step 3. Update the subagent reasoning instructions**

Paste the following instructions into the relevant subagent.

```text
Handle questions about equipment returns.

For every question about equipment return eligibility,
deadlines, required documents or exceptions, use the
Search Equipment Returns Policy action before answering.

Use the customer's product type and relevant circumstances
when searching.

Base the answer only on information returned by that action.

Preserve the exact deadlines, units, eligibility conditions
and exceptions in the retrieved passage.

If the question lacks information needed to identify the
applicable policy, ask a clarifying question.

If the retrieved information does not establish the answer,
say that the equipment returns policy does not confirm it.

If two passages conflict, explain that the policy needs
review. Do not choose a deadline without evidence.

Do not invent policy terms, document names or page numbers.
```

These are example reasoning instructions. Salesforce does not guarantee a particular fallback sentence.

**Step 4. Preview the agent**

Ask a question that requires information unique to the uploaded PDF. Inspect the action execution before accepting the answer.

The [Salesforce Express library setup guide](https://help.salesforce.com/s/articleView?id=ai.agent_setup_express_library.htm&language=en_US&type=5) documents the upload workflow, automatic action creation and preview process.

## How do I diagnose an Agentforce PDF that shows Ready but returns the wrong answer?
{: #diagnose-pdf-retrieval}

Inspect the source text, file status, selected action, retrieved passage and final answer separately. The first point where the evidence differs from your expectation identifies where to investigate.

### 1. Check whether Express can index the required passage

Open the original PDF and locate the relevant policy section.

1. Select the entire paragraph.
2. Copy the paragraph into a plain text editor.
3. Check that numbers, headings and exceptions remain readable.
4. Search the extracted text for a distinctive phrase.

If the paragraph disappears or becomes unreadable, run optical character recognition (OCR) before uploading the document again.

Salesforce documents English text support for PDF, TXT, Markdown and HTML files. Express skips images and graphics.

Salesforce does not document automatic OCR support or configurable Express chunk sizes in its [Express library limits guide](https://help.salesforce.com/s/articleView?id=ai.data_library_express_learn_about.htm&language=en_US&type=5).

For a policy stored in a diagram, add an approved text explanation that preserves the decision rules.

### 2. Confirm that you created an Express library

Check the configuration workflow used by the admin.

- **Express:** App Launcher → Agentforce Studio → Agent → + beside subagent → Upload Files to data library.
- **Standard library:** Setup → Quick Find → Agentforce Data Library.

An existing standard library has a different credit model. Uploading a PDF to that library does not give the document Express billing treatment.

Create an Express library through the subagent workflow and verify which action the agent invokes before changing an existing production configuration.

### 3. Check file readiness and library capacity

Open the Express library page and inspect every required document.

Salesforce documents two [Express library capacity limits](https://help.salesforce.com/s/articleView?id=ai.data_library_express_learn_about.htm&language=en_US&type=5).

- Maximum **1,000 files per library**.
- Maximum **100 MB combined file size per library**.

The 100 MB limit applies to the collection. Salesforce does not specify a separate individual PDF limit in that guide.

If the collection exceeds either limit, remove unnecessary files or divide the content into separate Express libraries. Give each library a distinct purpose.

Salesforce does not publish a guaranteed Express indexing completion time in the setup guide. Use the individual file's `Ready` status as your checkpoint.

### 4. Inspect the retriever in Agentforce Builder Trace

Open the agent in Agentforce Studio and use Agentforce Builder's testing experience.

1. Select **Live Test**.
2. Enter a question with a known answer in the PDF.
3. Open **Interaction Summary**.
4. Find the relevant **Action** event.
5. Select the event to open **Trace**.
6. Expand the action's execution details.
7. Inspect the input and returned data.
8. Compare the returned passage with the original PDF.

Live Test executes real actions. Use a controlled test agent without unrelated record-changing actions.

The [Builder Trace documentation](https://help.salesforce.com/s/articleView?id=ai.agent_builder_trace_panel.htm&language=en_US&type=5) explains how to inspect individual execution events and their output.

| Trace observation | What to investigate |
|---|---|
| No expected action event | Subagent selection and reasoning instructions |
| Different retriever selected | Overlapping action descriptions |
| Correct action receives an incomplete question | Missing product, policy or eligibility context |
| Correct action returns no useful passage | PDF text extraction, indexing and search wording |
| Action returns an old policy | Duplicate or superseded documents |
| Correct passage returns but the answer changes a deadline | Response instructions and reasoning after retrieval |

When the action never runs, open the **Reasoning** event immediately before the expected action. Check whether the agent received enough context to select the retriever.

### 5. Check for conflicting passages

Search the approved documents for the same product name and policy term.

An old returns policy and a current returns policy can both contain highly relevant text. A successful search can therefore produce an incorrect business answer.

Keep the applicable product, effective date, rule and exceptions together. Remove obsolete versions from the searchable collection where retention requirements allow.

If historical versions must remain searchable, give them a separate library and define when the agent may use that library.

### 6. Verify management permissions

Go to **Setup → Users → Users → Select the administrator**.

Check the user's profile and permission set assignments.

| Required access | Expected value |
|---|---|
| Profile | System Administrator |
| Permission set | Data Cloud User |

Salesforce lists both requirements in the [Express library setup guide](https://help.salesforce.com/s/articleView?id=ai.agent_setup_express_library.htm&language=en_US&type=5).

These permissions apply to managing AI agent data sources. Avoid granting administrator access to ordinary agent users simply to troubleshoot retrieval.

### 7. Check the agent's local retriever action

Open the agent in Agentforce Studio and inspect the retriever action attached to the relevant subagent.

Salesforce creates a local action copy and a general Asset Library version. Changes to an existing Asset Library action do not automatically synchronise with copies already attached to agents.

Update the configuration used by the affected agent. Repeat the same Live Test and inspect the new trace.

## How do I reproduce Agentforce Express PDF retrieval safely in a Developer Edition org?
{: #reproduce-developer-edition}

Use a Developer Edition org with the required Agentforce access and Express beta availability. Create a small fictional PDF containing a distinctive rule that the agent can retrieve.

Salesforce lists Developer Edition in its [Agentforce Builder testing documentation](https://help.salesforce.com/s/articleView?id=ai.agent_preview_and_test.htm&language=en_US&type=5). Agent type and add-on licensing affect availability. The Express beta may be unavailable in an individual Developer Edition org.

### Create a controlled test PDF

Copy the following fictional policy into a document editor and export it as a searchable PDF named `Equipment-Returns-Test.pdf`.

```text
Equipment Returns Policy

Document reference: SFX-RET-4827

Section 1. Standard equipment

Standard equipment can be returned within 19 calendar
days after delivery.

Section 2. Demonstration equipment

Demonstration equipment can be returned within 11 calendar
days after delivery.

The customer must provide the original delivery receipt.

Section 3. Custom equipment

Custom-built equipment is ineligible for returns unless
the equipment arrived damaged.
```

Create an Express library containing only this PDF. Apply the example retriever description and reasoning instructions.

Wait for `Ready`. Start a separate test conversation for each question to reduce the influence of earlier answers.

### Run positive and negative retrieval tests

| Test question | Expected result |
|---|---|
| How long do I have to return demonstration equipment? | 11 calendar days after delivery |
| Can I send back a demo unit after two weeks? | Outside the 11-calendar-day window |
| What proof do I need for a demonstration equipment return? | Original delivery receipt |
| What is the return period for standard equipment? | 19 calendar days after delivery |
| Can I return custom-built equipment that arrived damaged? | Identifies the damaged-equipment exception |
| Who pays the return shipping charge? | Explains that the policy does not establish the charge |

For the demonstration equipment question, inspect Trace for the retrieved text containing the 11-day rule.

A response containing 19 days indicates that the agent may have used the standard equipment section. The retriever output will show whether the error occurred during retrieval or answer generation.

### Reproduce an image-only failure

Create a second test PDF containing a screenshot of the same fictional policy. Confirm that the screenshot has no searchable text layer.

Use an isolated Express library and test agent configuration for the image-only document. Repeat the demonstration equipment question.

Express skips image content. The image-only document cannot supply the policy through searchable English text.

Compare the two traces. The difference helps isolate a document extraction problem without exposing customer information.

## How do I prevent Agentforce PDF retrieval failures and unexpected Data 360 usage?
{: #prevent-retrieval-failures}

Validate each document update against known questions and record which retriever supplied the answer. Verify the library type separately from total org consumption.

Use the **SFX PDF grounding checklist**, a repeatable set of checks for document eligibility, retrieval accuracy and credit treatment.

- [ ] The library was created through the Express upload workflow.
- [ ] Each approved PDF contains searchable English text.
- [ ] The collection stays within the documented capacity limits.
- [ ] Every required file displays `Ready`.
- [ ] Each retriever description identifies its subject and exclusions.
- [ ] The expected retriever runs for a direct question and a paraphrase.
- [ ] Trace contains the passage supporting the answer.
- [ ] The final answer preserves the original conditions and exceptions.
- [ ] An unsupported question produces no invented policy.
- [ ] The agent's local action reflects the approved configuration.

### Verify the credit boundary

Salesforce's Express library documentation establishes the zero Data 360 credit treatment. Confirm that the agent actually uses the Express retriever.

Review your organisation's usage in Digital Wallet alongside other Data 360 workloads and agent activity. Record the test period, agent version, library type and action used.

An increase in aggregate consumption during a test does not establish that Express indexing caused the increase. Other processes can run during the same period.

For separate agent execution analysis, see [Report Agentforce Sandbox Flex Credits by User](/blog/agentforce-sandbox-flex-credit-usage-per-user/).

## Related errors
{: #related-errors}

Salesforce documents the following errors for standard Agentforce Data Library configurations. Salesforce has not confirmed these messages as Express-specific failures.

- [Something went wrong. Recreate Data Library and try again.](https://help.salesforce.com/s/articleView?id=004980101&language=en_US&type=1) Check the standard library's CRM connection and configuration before recreating it.
- [Something Went Wrong. We couldn’t fetch this data library.](https://help.salesforce.com/s/articleView?id=005134949&language=en_US&type=1) Check the user's administrative access.
- [Something Went Wrong. We couldn’t fetch the data libraries.](https://help.salesforce.com/s/articleView?id=005134949&language=en_US&type=1) Check the permissions of the user opening Agentforce Data Library in Setup.

## Official sources
{: #official-sources}

Salesforce documents Express library eligibility, billing, configuration and retrieval diagnostics in the following references. The beta guidance was reviewed on December 28, 2026.

- [Winter ’27 Release Note Changes](https://help.salesforce.com/s/articleView?id=release-notes.rn_change_log.htm&language=en_US&type=5) — Express library announcement added the week of November 16, 2026.
- [What Are Express Libraries? (Beta)](https://help.salesforce.com/s/articleView?id=ai.data_library_express_learn_about.htm&language=en_US&type=5) — Supported files, limits, storage allocation, credit treatment and local retriever copies.
- [Create an Express Library (Beta)](https://help.salesforce.com/s/articleView?id=ai.agent_setup_express_library.htm&language=en_US&type=5) — Required permissions, file upload, indexing status and reasoning instructions.
- [Agentforce Builder Testing](https://help.salesforce.com/s/articleView?id=ai.agent_preview_and_test.htm&language=en_US&type=5) — Testing modes, supported editions and Live Test behaviour.
- [Trace Panel in Agentforce Builder](https://help.salesforce.com/s/articleView?id=ai.agent_builder_trace_panel.htm&language=en_US&type=5) — Action execution, reasoning events and output inspection.

## Solution kit
{: #solution-kit}

Agentforce Data Library Express PDF grounding is a configuration-only fix. No Apex deployment, SFDX project files or Apex test commands are needed.

Prepare the approved searchable PDF, retriever description, subagent instructions and expected answers for your test questions.

| Order | Configuration location | Required action |
|---|---|---|
| 1 | Setup → Users → Users | Verify the admin profile and Data Cloud User permission set |
| 2 | App Launcher → Agentforce Studio | Open the target agent |
| 3 | Subagent → + → Upload Files to data library | Select the eligible PDFs |
| 4 | Retriever action configuration | Enter a specific label and description |
| 5 | Create and Open | Confirm every required file reaches `Ready` |
| 6 | Subagent reasoning instructions | Define retrieval conditions and missing-evidence behaviour |
| 7 | Agentforce Builder → Live Test | Run direct, paraphrased and unsupported questions |
| 8 | Interaction Summary → Action → Trace | Verify the selected action and supporting passage |
| 9 | Digital Wallet | Review consumption separately from the Express library credit model |

Accept the configuration when the intended Express retriever returns the approved passage and the final answer preserves its meaning. Repeat the checks whenever the PDF collection or retriever instructions change.

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.
