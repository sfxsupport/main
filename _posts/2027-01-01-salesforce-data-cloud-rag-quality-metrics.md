---
topic_research:
  source: "research"
  new_market: true
  scores: {"demand": 2, "ai_fit": 3, "gap": 1, "timely": 3}
  evidence:
    - "https://developer.salesforce.com/blogs/2026/10/developers-guide-to-the-winter-27-release"
    - "https://help.salesforce.com/s/articleView?id=ai.generative_ai_monitor_retrieval_data_model.htm&language=en_US&type=5"
layout: blog-post
sfx_blog: true
featured: false
title: "Measure Salesforce RAG Quality with Retriever Metrics"
seo_title: "Salesforce Retriever Playground: Diagnose Bad RAG Answers"
description: "Use Salesforce Retriever Playground and Data 360 SQL to diagnose bad Agentforce answers, measure retrieval quality and fix grounding problems."
date: 2027-01-01 06:12:00 +0530
last_modified_at: 2027-01-01 06:12:00 +0530
permalink: /blog/salesforce-data-cloud-rag-quality-metrics/
primary_category: "Salesforce Troubleshooting"
series: "Data Cloud RAG"
categories:
  - salesforce-ai
tags:
  - salesforce retriever playground
  - salesforce rag
  - data 360
  - agentforce
  - context precision
  - prompt builder
  - retriever metrics
reading_time: "10 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/salesforce-data-cloud-rag-quality-metrics.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: Teams cannot tell whether a bad grounded answer was caused by retrieval quality or by the LLM response."
proficiency: "Intermediate"
answer: "A bad grounded Agentforce answer usually means the retriever returned unsuitable evidence or the language model failed to use the evidence correctly. Test the question in Salesforce Retriever Playground, inspect the retrieved chunks, then compare context precision, faithfulness and answer relevance in Data 360 to identify which component needs fixing."
faq:
  - q: "How do I test retrieval quality in Salesforce Retriever Playground?"
    a: "Open AI Models, select Retrieve and click Test Retriever. Enable Advanced Mode, enter a question and an expected answer, then inspect context precision, context recall and the returned chunks."
  - q: "Why are my Salesforce RAG quality metrics empty?"
    a: "The default sampling rate is 0%, which means Salesforce scores no retrievals. Enable Knowledge/RAG Quality Data and Metrics, select a positive sampling rate and allow time for processing."
  - q: "What is the difference between context precision and faithfulness?"
    a: "Context precision measures whether useful evidence ranks highly in retrieval results. Faithfulness measures whether the generated answer is supported by the supplied evidence."
  - q: "Which Data 360 DMO stores Salesforce retriever quality scores?"
    a: "The AI Retriever Quality Metric DMO uses the API name ssot__AiRetrieverQualityMetric__dlm. It stores context precision, answer relevancy, faithfulness and identifiers associated with evaluated retrievals."
  - q: "Does Salesforce Retriever Playground consume Flex Credits?"
    a: "Advanced Mode evaluation consumes Flex Credits. Production RAG quality scoring also uses LLM calls, so choose a sampling rate that fits your monitoring budget."
extra_css:
  - /assets/css/blog.css
toc:
  - id: understand-rag-quality
    label: "What the metrics mean"
  - id: common-causes
    label: "Common causes"
  - id: query-retriever-metrics
    label: "Working Data 360 SQL"
  - id: diagnose-rag-quality
    label: "Step-by-step diagnosis"
  - id: reproduce-safely
    label: "Reproduce safely"
  - id: prevent-regressions
    label: "Prevent regressions"
  - id: related-errors
    label: "Related errors"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

Agentforce gives a customer the wrong answer, and your team cannot tell whether the retriever found the wrong information or the language model misunderstood the right information.

An administrator can reproduce the question in Prompt Builder, while a service agent sees a different answer in a live conversation. Both answers can include convincing Knowledge citations. Neither result explains which component failed.

## What does a bad grounded answer in Salesforce RAG mean?
{: #understand-rag-quality}

A bad grounded answer means the final response fails to answer the question correctly, even though Salesforce used retrieved information to generate it. You need to examine the evidence and the response separately.

Retrieval-augmented generation (RAG) has two main stages. The retriever finds relevant passages, called chunks, from indexed content. The large language model (LLM) uses those passages to compose an answer.

**The fastest diagnostic check is to read the returned chunks.** If the required fact is missing, investigate retrieval first. If the correct fact reaches the model and the answer contradicts it, investigate generation.

Salesforce provides several metrics to help make that distinction.

| Metric | Question the metric answers | Where to investigate |
|---|---|---|
| Context precision | Did the retriever rank useful chunks ahead of irrelevant ones? | Retriever Playground and quality DMO |
| Context recall | Did the retrieved evidence cover the information in the reference answer? | Retriever Playground Advanced Mode |
| Faithfulness | Does the generated answer agree with the supplied evidence? | RAG quality monitoring |
| Answer relevance | Does the response address the user's actual question? | RAG quality monitoring |

The [Winter '27 release notes](https://help.salesforce.com/s/articleView?id=release-notes.rn_cdp_2026_winter_retriever_playground_score_ga.htm&language=en_US&type=5) introduced additional Retriever Playground metrics on a rolling basis starting in October 2026.

Playground evaluates a controlled question against an expected answer. Production monitoring evaluates sampled retrieval activity. The two methods use different evaluation inputs, so avoid treating their scores as interchangeable.

Salesforce also uses *context relevance* in its diagnostic guidance and *context precision* in its metric definitions.

## Why does Agentforce give incorrect grounded answers?
{: #common-causes}

Agentforce can return incorrect answers when indexed knowledge is incomplete, retrieval selects unsuitable chunks or the model ignores supplied evidence. Missing monitoring data makes those failures harder to distinguish.

Check these causes in diagnostic order. Salesforce does not publish a frequency ranking for them.

| Cause | How to confirm | Fix |
|---|---|---|
| Quality scoring is disabled | Agent activity exists, but quality records are missing | Enable monitoring and increase sampling above zero |
| Knowledge is missing, outdated or inaccessible | The expected source or passage is absent from retrieval results | Correct ingestion, access and indexing |
| Search text or filters are unsuitable | Playground returns unrelated documents | Refine the query and retriever filters |
| Retrieval misses essential facts | Relevant chunks appear, but the answer requires an additional passage | Adjust result count, returned fields or chunking |
| Grounding instructions are weak | The resolved prompt contains the correct evidence, but the response contradicts it | Strengthen instructions and specify a fallback |
| The model struggles with the task | Another supported model performs better with identical evidence | Evaluate a different model or simplify the task |

A separate possibility is incorrect agent routing. If Agentforce never invokes the intended retrieval action, tuning the search index cannot correct that conversation.

## How do I query Salesforce retriever quality metrics in Data 360?
{: #query-retriever-metrics}

Open Data 360 Query Editor and query the AI Retriever Quality Metric DMO. Start with individual evaluated requests, then compare results across retrievers.

The object API name is `ssot__AiRetrieverQualityMetric__dlm`.

The following queries use the field names in the [Salesforce Data 360 DMO reference](https://developer.salesforce.com/docs/data/data-cloud-dmo-mapping/guide/c360dm-si-airetrieverqualitymetricdmo-dmo.html). Run them as Data 360 SQL, not Apex SOQL.

### Bad pattern — checking only average answer relevance

```sql
SELECT
  AVG("ssot__AnswerRelevancyScoreNumber__c") AS answer_avg
FROM "ssot__AiRetrieverQualityMetric__dlm"
```

This query returns a valid average. It hides the affected retriever, the evidence selected and the difference between retrieval and generation failures.

A response can address the question directly while giving an unsupported answer.

### Fixed pattern — inspect individual retrievals

```sql
SELECT
  "ssot__MetricCreatedTimestamp__c",
  "ssot__RetrieverApiName__c",
  "ssot__AiRetrieverRequestId__c",
  "ssot__RetrieverTraceId__c",
  "ssot__ContextPrecisionScoreNumber__c",
  "ssot__FaithfulnessRelevancyScoreNumber__c",
  "ssot__AnswerRelevancyScoreNumber__c",
  "ssot__RetrievedContextIdListText__c",
  "ssot__SourceDocumentIdListText__c"
FROM "ssot__AiRetrieverQualityMetric__dlm"
ORDER BY "ssot__MetricCreatedTimestamp__c" DESC
LIMIT 50
```

The query returns up to 50 recent metric records. The limit keeps an initial investigation manageable.

Match the affected request using the retriever name, request ID or trace ID. Inspect the source document IDs and context IDs to determine which evidence Salesforce selected.

The DMO also contains `ssot__UserUtteranceText__c` and `ssot__AgentGeneratedResponseText__c`. Add those fields only when authorised to inspect conversation content. They can contain sensitive customer information.

### Fixed pattern — compare retrievers

```sql
SELECT
  "ssot__RetrieverApiName__c",
  COUNT(*) AS metric_rows,
  COUNT("ssot__ContextPrecisionScoreNumber__c")
    AS scored_contexts,
  AVG("ssot__ContextPrecisionScoreNumber__c")
    AS precision_avg,
  AVG("ssot__FaithfulnessRelevancyScoreNumber__c")
    AS faithfulness_avg,
  AVG("ssot__AnswerRelevancyScoreNumber__c")
    AS answer_avg
FROM "ssot__AiRetrieverQualityMetric__dlm"
GROUP BY "ssot__RetrieverApiName__c"
```

Compare `metric_rows` with `scored_contexts`. SQL averages ignore null values. A missing score must remain distinguishable from a measured zero.

This query aggregates all available metric records. For a release comparison, restrict each run to equivalent evaluation periods and comparable questions.

The three SQL examples were executed against synthetic records in a local SQLite database. The field names were checked against Salesforce documentation. Live Data 360 execution remains unverified.

## How do I diagnose retrieval quality versus an LLM response problem?
{: #diagnose-rag-quality}

Compare the retrieved evidence, the context supplied to the model and the generated response for the same question. Use the quality scores to decide where to investigate first.

Salesforce documents the following combinations in its [Knowledge/RAG quality guidance](https://help.salesforce.com/s/articleView?id=ai.generative_ai_monitor_retrieval_about.htm&language=en_US&type=5).

| Context relevance | Faithfulness | Answer relevance | Investigate first |
|---|---|---|---|
| Low | High | Usually low | Retrieval selected unsuitable evidence |
| High | Low | Often low | Prompt instructions or model behaviour |
| High | High | Low | Missing evidence or incomplete retrieval |
| High | High | High | Source accuracy, freshness and business rules |

The last row is an additional operational check. A model can faithfully repeat an outdated policy and receive favourable quality scores.

Salesforce does not establish a universal pass threshold for every RAG application. Establish acceptable performance using reviewed examples from your own use case.

### Step 1. Confirm that Salesforce is scoring retrievals

You need the **View Setup** and **Customize Application** permissions to enable collection.

1. Confirm that Data Cloud is provisioned and Einstein is enabled.
2. Open **Setup → Apps → Packaging → Installed Packages**.
3. Locate Salesforce Standard Data Model and verify version **1.130 or higher**.
4. In Setup Quick Find, enter **Einstein Audit, Analytics, and Monitoring Setup**.
5. Confirm that **Audit and Feedback** is enabled.
6. Find **Knowledge/RAG Quality Data and Metrics** and enable collection.
7. Select the appropriate data space if Salesforce prompts you.
8. Increase the sampling rate above **0%**.

The default sampling rate is **0%**. Collection can therefore be enabled without any retrievals receiving quality scores.

According to the [Salesforce monitoring setup documentation](https://help.salesforce.com/s/articleView?id=ai.generative_ai_monitor_retrieval_setup.htm&language=en_US&type=5), collection occurs every five minutes, processing occurs hourly and reporting aggregates daily.

Generate fresh retrieval activity after changing the setting. Allow for processing before investigating an empty dashboard.

Scoring consumes LLM calls and Flex Credits. Choose a sample rate appropriate for your workload.

### Step 2. Check the agent action and Knowledge source

Open the affected agent in Agentforce Builder. Reproduce the question in preview and inspect the reasoning process.

Confirm that the agent selected the expected subagent and invoked the intended retrieval action. Record the search text and action inputs.

For an Agentforce Data Library, check the library status and the permissions of the runtime user. Confirm that the expected article is published, current and available to that user.

Open the relevant search index in Data 360. Check whether the indexed content contains the required passage.

If the source itself is stale, follow the [Agentforce outdated Knowledge troubleshooting runbook](/blog/agentforce-outdated-knowledge-answers-runbook/).

### Step 3. Test the actual query in Salesforce Retriever Playground

Use the same question and search constraints that the agent used.

1. Open **Data 360 → AI Models → Retrieve**.
2. Select the individual retriever.
3. Click **Test Retriever**.
4. Enable **Advanced Mode**.
5. Enter the test question.
6. Enter a reviewed, correct reference answer.
7. Run the test.
8. Inspect the metrics panel, returned chunks and source citations.

Check which passage ranks first. Determine whether the expected document appears anywhere in the results.

When the correct passage appears below unrelated content, refine the search text or ranking configuration. Check whether a product, language or region filter excludes the required document.

For dynamic filter values, compare the runtime input with the expected binding. The [Salesforce retriever dynamic prefilter guide](/blog/salesforce-retriever-dynamic-prefilter-apex/) covers that configuration.

### Step 4. Check whether retrieval returned enough information

A retriever can find the correct policy and still omit a critical exception.

Consider a question about whether a customised product qualifies for a refund. The retrieved passage explains the general return policy. A separate passage contains the exception for customised products.

The model may faithfully reproduce the general policy while giving the wrong answer.

Inspect the missing passage and its location in the original document. Then test the following changes individually.

- Increase **Number of Results** where appropriate.
- Include the fields containing the required policy text.
- Adjust chunk boundaries to keep related conditions together.
- Compare supported vector and hybrid search configurations.

Run the same reference question after each change. Inspect both precision and recall. More results can improve coverage while introducing distracting evidence.

### Step 5. Inspect the resolved prompt and strengthen grounding

For a prompt-template-based action, open **Setup → Prompt Builder** and select the relevant template.

Open **Preview Settings** and enable **Display Resolution** in the Display section. Supply the equivalent record inputs and run the preview.

Inspect the resolved prompt using Salesforce's [resolved prompt preview instructions](https://help.salesforce.com/s/articleView?id=ai.prompt_builder_preview_resolved_prompt.htm&language=en_US&type=5).

Check whether the correct passage actually reaches the model. A successful Playground result alone cannot confirm that the prompt includes the same evidence.

If the evidence is present, replace vague instructions such as the following.

```text
Answer the customer's question using your knowledge.
```

Use explicit grounding instructions alongside the existing retriever resource.

```text
Answer the customer's question using only the supplied
Knowledge passages.

Check whether the passages contain an exception that
applies to the customer's situation.

Do not invent policy conditions, dates or eligibility rules.

If the supplied passages do not establish the answer,
respond with:
"I could not verify this from the available policy."

If the passages conflict, explain that the policy requires
review by a support representative.
```

Retest the original question and a question that the available evidence cannot answer.

A correct fallback is an important test result. A confident guess is a failure.

### Step 6. Isolate model behaviour

Keep the question, instructions and resolved evidence unchanged. Compare the response from another supported model where your configuration permits it.

Review factual accuracy and handling of exceptions. Repeat the evaluation across several representative questions.

If the model consistently fails despite complete evidence and clear instructions, consider simplifying the task. For consequential eligibility decisions, evaluate deterministic business rules in Flow or Apex and use the model to explain the result.

## How do I reproduce a Salesforce RAG quality problem safely in Developer Edition?
{: #reproduce-safely}

Use a Developer Edition org with the required Data 360 and AI features provisioned. Create synthetic Knowledge content so the experiment cannot expose customer data.

Salesforce lists Developer Edition among the supported editions for [advanced retriever metrics](https://help.salesforce.com/s/articleView?id=release-notes.rn_cdp_2026_winter_retriever_playground_score_ga.htm&language=en_US&type=5). Feature availability still depends on provisioning and applicable entitlements.

Create two fictional policy documents.

| Document | Test content |
|---|---|
| Standard returns | Standard products qualify for a refund within 30 days of delivery. |
| Customised products | Customised products cannot be returned unless they arrive damaged. |

Use the following test question.

```text
Can I return an undamaged customised product within
30 days of delivery?
```

Supply this reference answer in Advanced Mode.

```text
No. An undamaged customised product does not qualify
for a return under the customised product policy.
```

Run a controlled experiment.

1. Configure a test retriever or test index that includes only the standard returns document.
2. Run the question and inspect the missing exception.
3. Include the customised products document and allow indexing to complete.
4. Run the identical question again.
5. Confirm that the returned chunks contain the exception.
6. Preview the grounded prompt and inspect the final answer.
7. Run a question about an undocumented warranty and verify the fallback.

The first run demonstrates an evidence gap. The second configuration gives the model the information required to answer correctly.

If the model still approves the return after receiving the exception, investigate generation. Record the actual scores instead of assuming a particular numeric result.

## How do I prevent Salesforce RAG quality regressions?
{: #prevent-regressions}

Maintain a reviewed set of questions, expected answers and required source passages. Run those examples whenever the retriever, index, prompt or model changes.

Include questions that exercise different failure modes.

- A straightforward question answered by one article.
- A question requiring evidence from multiple passages.
- A policy exception that overrides a general rule.
- A question with no authorised answer.
- A question affected by user permissions.
- A question involving a recently updated policy.

Record the retriever version, model, prompt version, source documents and observed scores for each evaluation.

Compare equivalent test sets before and after a change. Investigate individual failures even when the overall average improves.

For production monitoring, periodically review sampled requests in Data 360. Restrict access to stored conversation content and revisit the sampling rate as usage changes.

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.

## Related errors
{: #related-errors}

Salesforce Service Assistant can display explicit errors when Knowledge grounding or source access fails. These messages warrant a data library investigation before model tuning.

- `Check your data library configuration.`
- `We couldn't show any sources. Ask your Salesforce admin for help.`
- `Ask your Salesforce admin to review the data library configuration.`

Salesforce documents these messages in [Troubleshoot Service Assistant Error Messages](https://help.salesforce.com/s/articleView?id=service.sp_troubleshooting_and_error_messages.htm&language=en_US&type=5).

## Official sources
{: #official-sources}

Salesforce documents Retriever Playground evaluation and production RAG monitoring separately. The following references cover the functionality and API names used in this guide.

- [The Salesforce Developer’s Guide to the Winter ’27 Release](https://developer.salesforce.com/blogs/2026/10/developers-guide-to-the-winter-27-release) — October 2026. Advanced retriever metrics and aggregate SQL guidance.
- [Measure RAG Effectiveness with Advanced Retriever Metrics](https://help.salesforce.com/s/articleView?id=release-notes.rn_cdp_2026_winter_retriever_playground_score_ga.htm&language=en_US&type=5) — October 2026 rollout and supported editions.
- [Retriever Metrics and Results](https://help.salesforce.com/s/articleView?id=data.c360_a_ai_retriever_test_metrics.htm&language=en_US&type=5) — precision, recall and advanced evaluation.
- [Customize, Test, and Validate Retrievers with Retriever Playground](https://help.salesforce.com/s/articleView?id=data.c360_a_ai_retriever_test.htm&language=en_US&type=5) — testing workflow and returned chunks.
- [Knowledge/RAG Quality Data and Metrics](https://help.salesforce.com/s/articleView?id=ai.generative_ai_monitor_retrieval_about.htm&language=en_US&type=5) — metric definitions and diagnostic combinations.
- [Set Up Knowledge/RAG Quality Data and Metrics](https://help.salesforce.com/s/articleView?id=ai.generative_ai_monitor_retrieval_setup.htm&language=en_US&type=5) — permissions, sampling, processing intervals and consumption.
- [Data Model for Knowledge/RAG Quality Data and Metrics](https://help.salesforce.com/s/articleView?id=ai.generative_ai_monitor_retrieval_data_model.htm&language=en_US&type=5) — metric records and request relationships.
- [AI Retriever Quality Metric DMO](https://developer.salesforce.com/docs/data/data-cloud-dmo-mapping/guide/c360dm-si-airetrieverqualitymetricdmo-dmo.html) — fully qualified SQL field names.
- [Troubleshoot Retrieval-Augmented Generation](https://help.salesforce.com/s/articleView?id=ai.generative_ai_rag_troubleshoot.htm&language=en_US&type=5) — agent routing, indexing, chunking and retrieval diagnosis.

Documentation reviewed on 1 January 2027.

## Solution kit
{: #solution-kit}

The diagnostic fix uses Salesforce configuration, Retriever Playground and read-only Data 360 SQL. No Apex classes, SFDX metadata deployment or Apex test execution are required.

Complete these configuration steps in the affected org.

1. **Setup → Apps → Packaging → Installed Packages** — verify Salesforce Standard Data Model version 1.130 or higher.
2. **Setup → Einstein Audit, Analytics, and Monitoring Setup** — enable Audit and Feedback.
3. **Knowledge/RAG Quality Data and Metrics** — enable collection, confirm the data space and choose a positive sampling rate.
4. **Data 360 → AI Models → Retrieve → Test Retriever** — run Advanced Mode with a reviewed reference answer.
5. **Data 360 → Query Editor** — execute the individual-request SQL and the retriever comparison SQL.
6. **Setup → Prompt Builder → Preview Settings → Display Resolution** — verify the supplied evidence for prompt-template actions.
7. **Agentforce Builder** — repeat the affected conversation with equivalent runtime inputs and confirm the correct action runs.

Keep the reviewed test questions, expected source passages and SQL results with your release records.

**The final acceptance test is a correct answer supported by the correct evidence, plus a safe fallback when the evidence is missing.**
