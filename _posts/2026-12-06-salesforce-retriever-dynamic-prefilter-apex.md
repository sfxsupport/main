---
topic_research:
  source: "research"
  new_market: false
  scores: {"demand": 2, "ai_fit": 3, "gap": 3, "timely": 0}
  evidence:
    - "https://salesforce.stackexchange.com/questions/439750/knowledge-custom-retriever-with-dynamic-pre-filter-how-to-use-apex-method-in-d"
layout: blog-post
sfx_blog: true
featured: false
title: "Bind Apex Values to a Salesforce Retriever Filter"
seo_title: "Retriever Dynamic Pre-Filter: Bind Apex Values"
description: "Fix a Salesforce custom retriever dynamic filter Apex failure by running Apex as an action, then binding its output through the pre-filter picker."
date: 2026-12-06 06:58:00 +0530
last_modified_at: 2026-12-13 10:00:00 +0530
tested_on: "khemjiorgs (SFX test org, Salesforce Developer Edition), 13 Dec 2026: KnowledgeLanguageProvider and its test deployed at API 60.0, 2/2 Apex tests passed, 100% class coverage. Prompt Builder binding not run: the test org has no Data Cloud retriever."
permalink: /blog/salesforce-retriever-dynamic-prefilter-apex/
primary_category: "Salesforce Troubleshooting"
series: "Data Cloud RAG"
categories:
  - salesforce-ai
tags:
  - salesforce custom retriever dynamic filter apex
  - Prompt Builder
  - Salesforce Knowledge
  - Data Cloud RAG
  - dynamic pre-filter
  - Apex
reading_time: "10 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/salesforce-retriever-dynamic-prefilter-apex.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: A custom Knowledge retriever does not resolve an Apex-calculated value in its dynamic pre-filter."
proficiency: "Intermediate"
answer: "A retriever pre-filter does not execute Apex. In a custom prompt template, add the invocable Apex method as an earlier action, then select its output from the pre-filter resource picker. Keep the retriever active and Dynamic. With a Data Library and the standard Answer Questions with Knowledge template, only static pre-filters work."
faq:
  - q: "Can a Salesforce retriever pre-filter call Apex directly?"
    a: "Do not type an Apex expression directly into the pre-filter. Add Apex as a Prompt Builder action, then select the action output from the pre-filter resource picker."
  - q: "Why does Prompt Builder say the retriever data provider is invalid?"
    a: "The retriever may be missing, inactive, inaccessible, or incorrectly configured. An unresolved pre-filter source can also make the retriever action fail during prompt resolution."
  - q: "Does capabilityType fix an Apex dynamic pre-filter?"
    a: "No. Current Salesforce documentation says capabilityType is no longer required for Apex used in prompt templates. It does not turn an Apex merge expression into a retriever pre-filter binding."
  - q: "Why does a valid language pre-filter return no Knowledge articles?"
    a: "Compare the Apex output with the exact indexed language value. A null value, a code-format difference, missing access, or an unindexed article can produce zero results without causing a provider-resolution error."
  - q: "How many retriever filter conditions can Salesforce use?"
    a: "Salesforce allows up to 10 filter conditions in total on an individual retriever, static and dynamic together. Each placeholder can contain at most 40 characters and must follow Salesforce's naming rules."
extra_css:
  - /assets/css/blog.css
toc:
  - id: what-error-means
    label: "What the error means"
  - id: why-error-happens
    label: "Common causes"
  - id: fix-error
    label: "Working fix"
  - id: diagnose-error
    label: "Diagnosis"
  - id: reproduce-error
    label: "Safe reproduction"
  - id: prevent-error
    label: "Prevention"
  - id: related-errors
    label: "Related errors"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

```text
Error occurs resolving a data provider: EinsteinSearch:Custom_KA_All_Records_and_Fields_Def_Retriev_1Cx_Z1d4b89b929
```

This appears in Prompt Builder Preview when a Knowledge Answers template resolves a custom Einstein Search retriever. Administrators and developers usually hit it after placing an Apex-style expression in a dynamic pre-filter.

## What does “the data provider is either invalid or no longer exists” mean?
{: #what-error-means}

Prompt Builder could not resolve the retriever action before sending the prompt to the model. The message does not prove that the retriever was deleted.

Salesforce documents a general `DATA_PROVIDER_INVALID` error for a provider that does not exist, has incomplete configuration, or is inaccessible. Salesforce does not confirm that this Preview data-provider message maps to that exact error code.

The reported configuration used this value in the pre-filter:

```text
{!$Apex:LEXAI_KnowledgeLanguageService}
```

That expression treats an Apex resource name as the filter value. A dynamic retriever placeholder accepts a runtime value, but it does not call Apex by itself.

Salesforce's supported pre-filter process is to click the Pre-filter field and choose a source through the resource picker. Apex can supply that source when it is configured as an earlier action. Prompt Builder then passes the action output into the retriever action.

Check which setup you have before you change anything. With an Agentforce Data Library and the standard Answer Questions with Knowledge prompt template, Salesforce says "Only static pre-filters are supported" ([Use a Custom Retriever](https://help.salesforce.com/s/articleView?id=ai.data_library_custom_retriever.htm&language=en_US&type=5), checked 13 Dec 2026.)

| Your setup | Dynamic pre-filter from Apex? | What to do |
|---|---|---|
| Agentforce Data Library + standard **Answer Questions with Knowledge** template | Not supported | Use a static pre-filter, or move to a custom prompt template with a custom retriever |
| Custom prompt template + custom Einstein Search retriever | Supported through an earlier action | Run an invocable Apex action before the retriever and bind its `Prompt` output through the Pre-filter resource picker |

The provider identifier after `EinsteinSearch:` is generated for the org. Do not copy the identifier from another org or article.

The original [Salesforce Stack Exchange report](https://salesforce.stackexchange.com/questions/439750/knowledge-custom-retriever-with-dynamic-pre-filter-how-to-use-apex-method-in-d) had 93 views and no confirmed answer when reviewed on December 6, 2026. Adding `capabilityType` had already been tried and did not solve the binding.

## Why do I get a Salesforce custom retriever dynamic filter Apex failure?
{: #why-error-happens}

The usual cause is an Apex expression entered where Prompt Builder expects a selected runtime resource. Check the binding first, then the retriever, permissions, and returned value.

| Cause | How to confirm | Fix |
|---|---|---|
| Apex expression was typed into the pre-filter | Replace it temporarily with a supported resource selected from the picker | Add Apex as an earlier action and select its text output in the pre-filter picker |
| Retriever reference is stale or invalid | Open AI Models and confirm that the named retriever exists and has an active version | Remove the retriever action from the template and insert the current retriever again |
| Filter condition is not Dynamic | The Prompt Builder retriever settings do not show a Pre-filter field | Edit the retriever condition in AI Models, enable Dynamic, save, and activate |
| Pre-filter has no binding | The Pre-filter field is empty or contains manually entered text instead of a selected resource | Click the field and select an available resource |
| User lacks access | Preview works for an administrator but fails for the agent or runtime user | Assign the required Prompt Builder, Data Cloud, Apex, Knowledge, record, and field access |
| Apex returns null or the wrong language format | Log or test the Apex result, then compare it with indexed values in the retriever playground | Return a non-null text value that exactly matches the indexed Knowledge language |
| Retriever works but Knowledge results disappear | The playground returns articles, but Knowledge Answers collapses or omits them | Return `SourceRecordId` from the custom retriever |

A valid filter that returns zero records is different from a provider-resolution failure. Zero records usually point to the filter value, access, or indexing. Resolution failure means Prompt Builder could not prepare or execute the action correctly.

## How do I fix a Salesforce custom retriever dynamic filter Apex failure?
{: #fix-error}

Run the language calculation as an invocable Apex action before the retriever. Bind the action's `Prompt` output through the Pre-filter resource picker instead of typing an Apex token.

### Fixed Apex class

Create `KnowledgeLanguageProvider.cls`:

```apex
public with sharing class KnowledgeLanguageProvider {
    public class Request {
        @InvocableVariable(
            label='Question'
            description='Optional. The question being answered; not used to pick the language.'
        )
        public String question;
    }

    public class Response {
        @InvocableVariable(
            label='Language'
            description='Knowledge language code for the running user'
        )
        public String Prompt;
    }

    @InvocableMethod(
        label='Get Knowledge Language'
        description='Returns the running user language for a retriever filter'
    )
    public static List<Response> getLanguage(List<Request> requests) {
        List<Response> results = new List<Response>();
        if (requests == null || requests.isEmpty()) {
            return results;
        }

        User runningUser = [
            SELECT LanguageLocaleKey
            FROM User
            WHERE Id = :UserInfo.getUserId()
        ];

        for (Request req : requests) {
            Response result = new Response();
            result.Prompt = runningUser.LanguageLocaleKey;
            results.add(result);
        }
        return results;
    }
}
```

When an Apex prompt resource takes inputs, Salesforce documentation says it must accept `List<Request>` and return `List<Response>`. The response contains one string member named `Prompt`. Salesforce also says `capabilityType` is no longer required.

The `Request` class needs at least one `@InvocableVariable`. An empty inner class does not compile as an invocable parameter: Apex rejects it with "InvocableMethod methods do not support parameter type". The method also returns one response per request, as invocable methods must.

If your Knowledge index stores a custom language field, replace `LanguageLocaleKey` with the source used by that index. Do not convert `en_US` to `en-US` unless the indexed field actually contains `en-US`.

### Test class

Create `KnowledgeLanguageProviderTest.cls`:

```apex
@IsTest
private class KnowledgeLanguageProviderTest {
    @IsTest
    static void returnsLanguageStoredForRunningUser() {
        User storedUser = [
            SELECT LanguageLocaleKey
            FROM User
            WHERE Id = :UserInfo.getUserId()
        ];

        Test.startTest();
        List<KnowledgeLanguageProvider.Response> results =
            KnowledgeLanguageProvider.getLanguage(
                new List<KnowledgeLanguageProvider.Request>{
                    new KnowledgeLanguageProvider.Request(),
                    new KnowledgeLanguageProvider.Request()
                }
            );
        Test.stopTest();

        System.assertEquals(2, results.size(), 'One response per request');
        for (KnowledgeLanguageProvider.Response r : results) {
            System.assertEquals(storedUser.LanguageLocaleKey, r.Prompt);
        }
    }

    @IsTest
    static void returnsEmptyListForNoRequests() {
        System.assertEquals(0, KnowledgeLanguageProvider.getLanguage(null).size());
        System.assertEquals(
            0,
            KnowledgeLanguageProvider.getLanguage(
                new List<KnowledgeLanguageProvider.Request>()
            ).size()
        );
    }
}
```

The language assertion reads the expected value from the database. It therefore remains valid if org automation changes the user's language. The second test covers a null or empty request list.

### Bind the output in Prompt Builder

**Not run by us.** Our test org has no Data Cloud retriever, so these steps follow Salesforce's documentation and were not run end to end. The Apex class and its tests above were run.

1. Go to **Setup → Prompt Builder**.
2. Open your custom Flex prompt template, not the standard Answer Questions with Knowledge template, and create an editable version.
3. If the Flex template has no input for the user's question, add a **Free Text** input, for example `Query`. Salesforce offers Free Text inputs only in Flex templates.
4. Add an Apex action before the retriever. Use **Insert Resource → Apex → Configure Apex** and select **Get Knowledge Language**.
5. Add or select the custom retriever action.
6. Under **Template Settings → Search Parameters**, set **Search Text** to the Free Text input.
7. Click the Pre-filter field and select the language output from the Apex action in the resource picker.
8. Do not type an `$Apex` expression into that field.
9. Click **Apply and Insert**, then save the template.
10. Preview with a query that has a published article in the selected language.
11. Review the resolved prompt and generated response, then activate the version.
12. In **Setup → Agentforce Agents**, open the agent in Agentforce Builder. Work in a draft version of the agent. Create a custom agent action from this prompt template and use it in place of the standard Answer Questions with Knowledge action in the topic.
13. Commit the agent version, then activate it, so the agent uses the new action.

Salesforce documents passing an earlier action's output into a later action's input. The exact generated token can vary with the action name and editor version, so select it instead of hand-writing it.

If the template does not expose the Apex output in its pre-filter picker, Salesforce has not documented direct Apex-to-prefilter binding for that template configuration. Use a custom template that supports both actions, or bind an existing text input or record field that the picker exposes. Do not guess a merge-field syntax.

### Bad pattern

This class shape (a bare `List<String>` with no `Prompt` output field) and direct binding are unsuitable for the pre-filter workflow:

```apex
public with sharing class LEXAI_KnowledgeLanguageService {
    @InvocableMethod(label='Get Knowledge Language')
    public static List<String> getKnowledgeLanguage() {
        User runningUser = [
            SELECT LanguageLocaleKey
            FROM User
            WHERE Id = :UserInfo.getUserId()
        ];
        return new List<String>{ runningUser.LanguageLocaleKey };
    }
}
```

Typing the `$Apex` token into the Pre-filter field does not identify an output field. It also bypasses the resource picker that Prompt Builder uses to create the action binding.

## How do I diagnose the retriever error step by step?
{: #diagnose-error}

Start with a known literal value in the retriever playground. This separates retriever and index problems from Prompt Builder action binding problems.

1. Open **App Launcher → Data Cloud**, then the **AI Models** tab and its **Retrievers** tab. Salesforce previously called this area Einstein Studio.
2. Open the individual retriever used by the prompt template.
3. Confirm that its search index exists and is active.
4. Confirm that the language condition has **Dynamic** selected.
5. Test the retriever in its playground with a known indexed language value.
6. Confirm that the expected article appears.
7. For Knowledge Answers, confirm that the returned fields include `SourceRecordId`.
8. Open **Setup → Prompt Builder** and inspect the template's Resources or actions.
9. Confirm that both the Apex action and current retriever exist.
10. Select the Apex output again through the Pre-filter picker.
11. Save and preview as the same user context that fails at runtime.

Next, check access. Salesforce lists these permissions for the documented pre-filter workflow:

- **Prompt Template Manager** to create and manage templates.
- **Data Cloud** to create and manage retrievers.
- **Data Cloud User** to run prompts with Einstein Search.

The runtime user also needs access to the Apex class, Knowledge content, indexed data, objects, and fields used by the actions. Compare administrator Preview with the agent user's execution.

Finally, inspect the returned value. Test the Apex class independently and compare its output character for character with the indexed language. Check nulls, spaces, case, underscores, hyphens, and the filter operator.

Salesforce allows up to **10** filter conditions in total per individual retriever, static and dynamic together. A placeholder can have at most **40 characters**. It must begin with a letter, use only letters, numbers and single underscores, not end with an underscore, and be unique among the pre-filter fields.

`ArrayOfTexts` is not supported. Filter values cannot contain single quotes. Text values allow up to 255 characters, or 254 with `LIKE`. In Prompt Builder, append `%` when a dynamic `LIKE` filter needs prefix matching.

## How do I reproduce the dynamic pre-filter problem safely?
{: #reproduce-error}

Reproduce the binding failure only in a non-production org with the required Data Cloud and Agentforce features. A standard Developer Edition is not listed among Salesforce's supported editions for this feature.

Salesforce documents prefilters for Enterprise, Performance, and Unlimited Editions with an eligible Einstein or Agentforce entitlement. A normal Developer Edition can still compile and test the Apex class, but it may not provide AI Models, a search index, retrievers, or Prompt Builder generation.

In an enabled test org:

1. Publish two test Knowledge articles in different languages.
2. In the search index, define the language field as a filter field, and include `SourceRecordId` in the retriever output. Retriever filters are available only for fields the search index defines as filter fields.
3. Create an individual retriever with `Language Equal To {!$KnowledgeLanguage}`.
4. Enable **Dynamic** for that condition.
5. Activate the retriever.
6. Add it to a draft custom prompt template.
7. Enter an Apex expression manually in the Pre-filter field, if the editor permits it, and preview to observe the resolution failure.
8. Remove that value.
9. Add `KnowledgeLanguageProvider` as an earlier action.
10. Select its `Prompt` output through the Pre-filter picker.
11. Preview again with a query answered by the article in the running user's language.

Use synthetic articles only. Retriever generation can consume entitled AI usage, so keep the reproduction small.

## How do I prevent Salesforce retriever pre-filter failures?
{: #prevent-error}

Treat every dynamic pre-filter as a typed action input. Select sources through Prompt Builder and verify the binding after changing Apex, retrievers, indexes, or template versions.

Keep these controls in the release checklist:

- Test the retriever independently with one known query and filter value.
- Reject null or blank language values before retrieval.
- Keep language-code conversion in one Apex method.
- Verify that the prompt's runtime user can execute the Apex class.
- Reinsert actions after renaming or replacing their underlying resources.
- Include `SourceRecordId` for custom retrievers used by Knowledge Answers.
- Preview the saved version that will be activated.
- Recreate and validate retrievers in each destination org.

Salesforce states that change sets and Metadata API deployments do not include Einstein Search retriever or search-index metadata with the prompt. Those parts need destination-org configuration and validation.

For broader design choices, read [Flow or Apex? A Decision Guide for Real Salesforce Requirements](/blog/salesforce-flow-vs-apex-decision-guide/) and [Top 30 Salesforce Data Cloud Interview Questions and Answers](/blog/salesforce-data-cloud-interview-questions-answers/).

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.

## What errors are related to a retriever pre-filter failure?
{: #related-errors}

Six Prompt Builder errors sit close to this one: `DATA_PROVIDER_INVALID`, `INPUT_RESOLUTION_FAILURE`, `TEMPLATE_NO_ACTIVE_VERSION`, `TEMPLATE_QUERY_INVALID`, `TEMPLATE_FIELD_INVALID` and `OUTPUT_LANGUAGE_RESOLUTION_FAILURE`. Each needs a different fix:

- `DATA_PROVIDER_INVALID`: A provider is missing, misconfigured, or inaccessible.
- `INPUT_RESOLUTION_FAILURE`: A required input is absent, unreadable, or has the wrong type.
- `TEMPLATE_NO_ACTIVE_VERSION`: The requested prompt template has no active version.
- `TEMPLATE_QUERY_INVALID`: A template query references an invalid or inaccessible object or field.
- `TEMPLATE_FIELD_INVALID`: A referenced field is missing, inaccessible, or incompatible.
- `OUTPUT_LANGUAGE_RESOLUTION_FAILURE`: The requested output language is unsupported or invalid.

Indexing issues and missing `SourceRecordId` normally explain absent or collapsed Knowledge results after retrieval. They do not, by themselves, prove why a provider failed during prompt resolution.

## What are the official sources for Salesforce retriever pre-filters?
{: #official-sources}

The main sources are Salesforce Help's prefilter guide and the Prompt Builder error reference. All seven links were reviewed on December 6, 2026.

- [Customize Retriever Output with Prefilters](https://help.salesforce.com/s/articleView?id=ai.prompt_builder_prefilters.htm&language=en_US&type=5)
- [Retriever Filters Reference](https://help.salesforce.com/s/articleView?id=data.c360_a_retriever_filter_reference.htm&language=en_US&type=5)
- [Grounding with Apex Merge Fields](https://help.salesforce.com/s/articleView?id=prompt_builder_ground_apex.htm&language=en_US&type=5)
- [Pass Data Between Actions in Prompt Builder](https://help.salesforce.com/s/articleView?id=ai.prompt_builder_configure_data_piping.htm&language=en_US&type=5)
- [Prompt Builder Errors](https://developer.salesforce.com/docs/ai/agentforce/guide/error-ref-prompt-builder.html)
- [Agent Unable to Retrieve Expected Knowledge Responses](https://help.salesforce.com/s/articleView?id=005317459&language=en_US&type=1)
- [Prompt Builder Limitations](https://help.salesforce.com/s/articleView?id=ai.prompt_builder_limitations.htm&language=en_US&type=5)

## Solution kit: what is included?
{: #solution-kit}

The solution contains the project file, the Apex provider, its test, and their metadata files. The same files are in our public repository as a ready SFDX project: [salesforce-solutions/solutions/salesforce-retriever-dynamic-prefilter-apex](https://github.com/krrishjoshi/salesforce-solutions/tree/main/solutions/salesforce-retriever-dynamic-prefilter-apex). We deployed them to our Developer Edition test org on 13 Dec 2026 and both tests passed. The Prompt Builder binding itself needs an org with Data Cloud and a retriever, which that test org does not have.

```text
sfdx-project.json
force-app/main/default/classes/KnowledgeLanguageProvider.cls
force-app/main/default/classes/KnowledgeLanguageProvider.cls-meta.xml
force-app/main/default/classes/KnowledgeLanguageProviderTest.cls
force-app/main/default/classes/KnowledgeLanguageProviderTest.cls-meta.xml
```

Use this metadata content for both `.cls-meta.xml` files:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ApexClass xmlns="http://soap.sforce.com/2006/04/metadata">
    <apiVersion>60.0</apiVersion>
    <status>Active</status>
</ApexClass>
```

Create `sfdx-project.json` in the project folder. The CLI deploy command only runs inside a project:

```json
{
  "packageDirectories": [{ "path": "force-app", "default": true }],
  "sourceApiVersion": "60.0"
}
```

From that folder, deploy the classes:

```bash
sf project deploy start \
  --source-dir force-app/main/default/classes \
  --target-org myOrg
```

Run the focused test:

```bash
sf apex run test \
  --tests KnowledgeLanguageProviderTest \
  --result-format human \
  --wait 10 \
  --target-org myOrg
```

After deployment, manually add the Apex action before the retriever and select its output in the Pre-filter resource picker. Also create or validate the search index and retriever in the destination org because Salesforce does not move that complete Einstein Search configuration with the Apex classes.
