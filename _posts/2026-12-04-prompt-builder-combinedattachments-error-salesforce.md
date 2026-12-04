---
topic_research:
  source: "research"
  new_market: false
  scores: {"demand": 3, "ai_fit": 3, "gap": 3, "timely": 0}
  evidence:
    - "https://salesforce.stackexchange.com/questions/438037/salesforce-prompt-builder-error-these-fields-haven-t-been-defined-or-don-t-e"
    - "https://salesforce.stackexchange.com/questions/439136/prompt-template-cannot-find-the-resource-to-add-the-notes-and-attachments-of-the"
layout: blog-post
sfx_blog: true
featured: false
title: "Prompt Builder CombinedAttachments Error in Salesforce"
seo_title: "CombinedAttachments Error in Prompt Builder"
description: "Fix the Prompt Builder CombinedAttachments error by rebuilding the related-list resource and checking file type, layout, access, and limits."
date: 2026-12-04 08:57:00 +0530
last_modified_at: 2026-12-04 08:57:00 +0530
permalink: /blog/prompt-builder-combinedattachments-error-salesforce/
primary_category: "Salesforce Troubleshooting"
series: "Prompt Builder"
categories:
  - salesforce-ai
tags:
  - salesforce prompt builder combinedattachments records error
  - Prompt Builder
  - CombinedAttachments
  - Agentforce
  - Salesforce Files
  - ContentDocumentLink
reading_time: "11 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/prompt-builder-combinedattachments-error-salesforce.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: These fields haven't been defined or don't exist (Prompt Builder grounding on CombinedAttachments / Notes and Attachments)"
proficiency: "Intermediate"
answer: "The CombinedAttachments error means Prompt Builder cannot resolve the related-list resource saved in the template. Recreate the input and insert Notes & Attachments through Insert Resource instead of typing the expression. Then confirm the running user’s layout and access, and use Salesforce Files rather than classic Attachment records. The exact underlying Salesforce defect is unconfirmed."
faq:
  - q: "Does Prompt Builder support CombinedAttachments?"
    a: "Salesforce documents support for Salesforce Files found through Notes & Attachments or Combined Attachments. Classic Attachment records in those lists are not grounded."
  - q: "Why does CombinedAttachments.Records fail when I selected it from Insert Resource?"
    a: "The exact cause of this save-time validation error is not confirmed publicly. Rebuild the template input and related-list resource, then check the running user’s page layout, permissions, template version, and org release."
  - q: "Can Prompt Builder read classic Salesforce attachments?"
    a: "No. Convert classic Attachment records to Salesforce Files or upload the document through the Files related list."
  - q: "Why is an Email-to-Case attachment missing from the Case prompt?"
    a: "The Salesforce File may be linked to the EmailMessage instead of the Case. Inspect ContentDocumentLink and ground the record that actually owns the link."
  - q: "What are the Prompt Builder file limits?"
    a: "Salesforce permits up to 10 files and 15 MB total per request after conversion. A selected model can impose smaller limits."
extra_css:
  - /assets/css/blog.css
toc:
  - id: what-combinedattachments-error-means
    label: "What the error means"
  - id: why-combinedattachments-error-occurs
    label: "Common causes"
  - id: fix-combinedattachments-error
    label: "Working fix"
  - id: diagnose-combinedattachments-error
    label: "Diagnosis steps"
  - id: reproduce-combinedattachments-error
    label: "Safe reproduction"
  - id: prevent-combinedattachments-error
    label: "Prevention"
  - id: related-prompt-builder-errors
    label: "Related errors"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

```text
These field(s) haven't been defined or don't exist for RelatedList:
Agent.CombinedAttachments.Records (getRelatedList):
• Records.
```

This template error appears while saving or previewing an Agentforce Flex prompt template. It affects builders who add a record’s Notes & Attachments or Combined Attachments related list as grounding for uploaded documents.

## What does the CombinedAttachments error mean?
{: #what-combinedattachments-error-means}

Prompt Builder saved a related-list reference that it cannot resolve against the template input. The error concerns the resource definition, not the contents of a particular PDF or image.

A reported template contained this resource:

```text
{!$RelatedList:Agent.CombinedAttachments.Records}
```

`Agent` was the name of an input backed by a custom object. Prompt Builder rejected the resource even though the builder had selected it through Insert Resource.

Salesforce officially documents that related lists such as Notes & Attachments and Combined Attachments can contain both Salesforce Files and classic Attachment records. Prompt Builder grounds only the Salesforce Files in those lists. Salesforce does not document `CombinedAttachments` as categorically unsupported.

That distinction matters:

- A save-time `Records` validation error means the related-list resource did not resolve.
- A successful preview with no document means the resource resolved, but no eligible file was sent.
- A Resolution warning means Prompt Builder excluded a file because of its type, conversion, model, size, or quantity constraints.

The precise product condition that produces the reported `CombinedAttachments.Records` validation error remains unconfirmed. The public reports do not prove that every Combined Attachments resource fails, and Salesforce’s current documentation shows related-list file grounding as supported.

## Why do I get the CombinedAttachments error?
{: #why-combinedattachments-error-occurs}

The strongest first check is a stale or mismatched resource binding. Layout, access, classic attachments, file ownership, and model limits explain missing grounding, but Salesforce has not confirmed that they cause this exact save-time message.

| Cause | How to confirm | Fix |
|---|---|---|
| Stale or mismatched template resource | The input name, object, or version changed after the related list was inserted | Create a new template version, rebuild the input, and reinsert the list with Insert Resource |
| Manually entered related-list expression | The expression was pasted or edited as text | Delete it and let the resource picker create the binding |
| Related list missing from the applicable layout | The running user’s parent-object layout does not contain Notes & Attachments or the relevant file list | Add the related list to the applicable layout |
| Associated object is inaccessible | The running user lacks Read access needed by the related-list resource | Grant the required object and record access |
| File is a classic `Attachment` | The item exists in `Attachment`, not as `ContentDocument` plus `ContentDocumentLink` | Convert it or upload it through Files |
| File is linked to another parent | `ContentDocumentLink.LinkedEntityId` points to an `EmailMessage` or another record | Use the actual linked record as an input or add the intended parent link |
| Model or conversion excludes the file | Resolution shows an unsupported type, failed conversion, timeout, or limit warning | Select a compatible model or reduce the file request |
| Template metadata is stale | A newly created object or field is absent from the picker | Sign out and back in, then recreate the resource |
| Salesforce product defect | A clean resource created through the picker still fails with supported inputs | Preserve the trace details and open a Salesforce Support case |

These checks are ordered by diagnostic value. No published frequency data establishes which cause is most common.

## How do I fix the CombinedAttachments error?
{: #fix-combinedattachments-error}

Create a new editable template version, remove the failing resource, verify the record input, and insert Notes & Attachments again through the resource picker. Do not replace the error with a hand-written relationship expression.

### Bad pattern: typing or preserving a stale token

```text
Review every document in:
{!$RelatedList:Case.CombinedAttachments.Records}
```

The displayed expression may look valid while its saved binding points to an old input or resource definition. Editing `Case`, `CombinedAttachments`, or `Records` by hand does not rebuild that binding.

### Fixed pattern: let Prompt Builder create the token

1. Go to **Setup → Prompt Builder**.
2. Open the Flex prompt template.
3. Select **Save As → Save as a New Version**.
4. Delete the failing related-list resource from the prompt.
5. Open **Resources** and confirm that the input uses:
   - Source Type: **Object**
   - Object: the real parent object, such as **Case**
6. Recreate the input if its name or object is wrong.
7. Place the cursor where the file grounding belongs.
8. Select **Insert Resource → Inputs → Case → Notes & Attachments**.
9. Do not edit the generated resource text.
10. Select a model whose **Details** show support for the required file type.
11. Save and preview with a known Salesforce File.
12. Open **Resolution** and confirm that the file appears.

Salesforce’s own Flex-template procedure uses Notes & Attachments from the picker. The resolved internal relationship can still involve Combined Attachments. The important fix is rebuilding the resource binding, not guessing a different merge-field string.

### Optional Apex audit for linked Salesforce Files

The following invocable class does not send file bodies to an LLM. It shows whether the selected parent records have Salesforce Files linked through `ContentDocumentLink`. An administrator can call it from an autolaunched Flow while diagnosing the record passed to Prompt Builder.

```apex
public with sharing class PromptFileGroundingAudit {
    public class Request {
        @InvocableVariable(required=true)
        public Id parentRecordId;
    }

    public class Result {
        @InvocableVariable
        public Id parentRecordId;

        @InvocableVariable
        public Integer linkedFileCount;

        @InvocableVariable
        public List<Id> contentDocumentIds;
    }

    @InvocableMethod(
        label='Audit Prompt Grounding Files'
        description='Lists Salesforce Files linked to each parent record.'
    )
    public static List<Result> inspect(List<Request> requests) {
        Set<Id> parentIds = new Set<Id>();

        for (Request requestItem : requests) {
            if (requestItem != null &&
                requestItem.parentRecordId != null) {
                parentIds.add(requestItem.parentRecordId);
            }
        }

        Map<Id, Set<Id>> documentIdsByParent =
            new Map<Id, Set<Id>>();

        for (ContentDocumentLink fileLink : [
            SELECT LinkedEntityId, ContentDocumentId
            FROM ContentDocumentLink
            WHERE LinkedEntityId IN :parentIds
            WITH USER_MODE
        ]) {
            if (!documentIdsByParent.containsKey(
                fileLink.LinkedEntityId
            )) {
                documentIdsByParent.put(
                    fileLink.LinkedEntityId,
                    new Set<Id>()
                );
            }

            documentIdsByParent.get(
                fileLink.LinkedEntityId
            ).add(fileLink.ContentDocumentId);
        }

        List<Result> results = new List<Result>();

        for (Request requestItem : requests) {
            Result resultItem = new Result();
            resultItem.parentRecordId =
                requestItem.parentRecordId;

            Set<Id> documentIds = documentIdsByParent.get(
                requestItem.parentRecordId
            );

            resultItem.contentDocumentIds =
                documentIds == null
                ? new List<Id>()
                : new List<Id>(documentIds);

            resultItem.linkedFileCount =
                resultItem.contentDocumentIds.size();

            results.add(resultItem);
        }

        return results;
    }
}
```

Use this test class:

```apex
@IsTest
private class PromptFileGroundingAuditTest {
    @IsTest
    static void returnsFilesLinkedToParent() {
        Account parentRecord = new Account(
            Name = 'Prompt grounding audit'
        );
        insert parentRecord;

        ContentVersion versionRecord = new ContentVersion(
            Title = 'Grounding audit',
            PathOnClient = 'grounding-audit.txt',
            VersionData = Blob.valueOf('Audit content'),
            FirstPublishLocationId = parentRecord.Id
        );
        insert versionRecord;

        ContentVersion storedVersion = [
            SELECT ContentDocumentId
            FROM ContentVersion
            WHERE Id = :versionRecord.Id
        ];

        Integer databaseLinkCount = [
            SELECT COUNT()
            FROM ContentDocumentLink
            WHERE LinkedEntityId = :parentRecord.Id
            AND ContentDocumentId =
                :storedVersion.ContentDocumentId
        ];

        PromptFileGroundingAudit.Request requestItem =
            new PromptFileGroundingAudit.Request();
        requestItem.parentRecordId = parentRecord.Id;

        Test.startTest();
        List<PromptFileGroundingAudit.Result> results =
            PromptFileGroundingAudit.inspect(
                new List<PromptFileGroundingAudit.Request>{
                    requestItem
                }
            );
        Test.stopTest();

        PromptFileGroundingAudit.Result actualResult =
            results.get(0);

        System.assertEquals(
            databaseLinkCount,
            actualResult.linkedFileCount
        );
        System.assertEquals(
            storedVersion.ContentDocumentId,
            actualResult.contentDocumentIds.get(0)
        );
        System.assertEquals(
            parentRecord.Id,
            actualResult.parentRecordId
        );
    }
}
```

The assertions use record values read back from Salesforce. Existing automation can therefore change populated fields without breaking string-based expectations.

For a production AI workflow, keep human review around generated case summaries and other consequential output. The pattern in [A Production-Safe Salesforce AI Case Summary Pattern](/blog/salesforce-ai-case-summary-human-review/) shows where that review belongs.

## How do I diagnose the CombinedAttachments error?
{: #diagnose-combinedattachments-error}

Separate resource validation from file eligibility. Work through the template, layout, security, record link, and model in that order.

### 1. Verify the template input

Open **Setup → Prompt Builder → the Flex template → Resources**.

Confirm that the displayed input name matches the first segment of the resource. Confirm that its Source Type is Object and that it uses the expected object.

If the object or input name changed, delete and recreate the related-list resource. For a newly created object or field that does not appear, sign out and back in before rebuilding it.

### 2. Verify the page layout

Open **Setup → Object Manager → Case → Page Layouts** or the equivalent path for the parent object.

Open the layout used by the running user. Confirm that Notes & Attachments or the intended related list is present.

Salesforce states that related-list fields follow the running user’s parent-object layout. If custom record types exist, Prompt Builder uses the related lists on the master record type’s layout for availability. Record-level related-list filters are not applied.

A missing list or permission normally sends no related-list data. It does not prove the cause of the `Records` validation error.

### 3. Verify access as the running user

Open **Setup → Permission Sets → the user’s permission set → Object Settings**.

Check Read access for the parent object and associated objects. Also verify record access to the selected parent record.

Run Preview with the same user context and input used by the calling agent or Flow. A template can work in Prompt Builder Preview but fail when Agentforce passes a different record.

### 4. Distinguish Files from classic Attachments

A Salesforce File uses `ContentDocument`, `ContentVersion`, and `ContentDocumentLink`. A classic attachment uses `Attachment`.

Upload a new test document from the Lightning **Files** related list. Preview again. If the new file appears but the old item does not, convert the old Attachment to a Salesforce File.

For Classic uploads, review **Setup → Salesforce Files → General Settings** and the preference that uploads files to the Attachments related list as Salesforce Files. Salesforce recommends using the Files related list for new uploads.

### 5. Check the real linked parent

Inspect `ContentDocumentLink.LinkedEntityId` with the audit class, Developer Console, or another read-only query.

Email-to-Case files can be linked to an `EmailMessage` rather than directly to the Case. A community workaround adds the email as a prompt input and grounds its related list. Salesforce has not documented that workaround as a universal fix, so confirm the link structure in the affected org.

### 6. Read the Resolution panel

Open the selected model’s **Details** and then Preview the template.

Salesforce permits at most 10 files and 15 MB total per request after conversion. A model can impose smaller limits. Unsupported files, failed conversions, conversion timeouts, and files over a limit are excluded and listed in Resolution.

As of Winter ’27, eligible orgs can use PDF, JPEG, PNG, Word, PowerPoint, Excel, text, CSV, and EML formats. Salesforce began the Winter ’27 rollout during the week of October 12, 2026. Model support still controls whether a particular file is accepted.

## How do I reproduce the CombinedAttachments error safely?
{: #reproduce-combinedattachments-error}

Use an isolated template and test record. Developer Edition availability depends on the Einstein or Agentforce entitlements enabled for that org.

1. Create a test Account or another supported parent record.
2. Upload a small PDF through the Lightning Files related list.
3. Go to **Setup → Prompt Builder**.
4. Create a Flex prompt template with an Account object input.
5. Insert Notes & Attachments through **Insert Resource**.
6. Save and Preview with the test Account.
7. Save a new version.
8. Delete or rename the object input while preserving or manually recreating the old related-list expression.
9. Save again.

Step 8 demonstrates the resource-mismatch class of failure without changing production templates. It may not reproduce the exact Salesforce defect reported for a picker-created `CombinedAttachments.Records` resource. That product-specific trigger remains unconfirmed.

## How do I prevent the CombinedAttachments error?
{: #prevent-combinedattachments-error}

Treat related-list resources as managed Prompt Builder bindings. Do not maintain them as hand-written merge-field strings.

- Create a new template version before changing inputs.
- Reinsert dependent resources after renaming an input.
- Upload new documents through Files in Lightning Experience.
- Test as the same user who runs the Flow or Agentforce action.
- Keep the required related list on the applicable page layout.
- Preview one known file before testing a multi-file record.
- Check Resolution after every model change.
- Keep requests below 10 files and 15 MB after conversion.
- Record the template version, input record, running user, and trace ID when escalating an unresolved failure.

For wider design choices between declarative and coded grounding, use [Flow or Apex? A Decision Guide for Real Salesforce Requirements](/blog/salesforce-flow-vs-apex-decision-guide/).

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.

## What errors are related to the CombinedAttachments error?
{: #related-prompt-builder-errors}

These Prompt Builder errors indicate different resolution failures:

- `TEMPLATE_FIELD_INVALID`: A field is missing, inaccessible, or incompatible with the template.
- `TEMPLATE_FIELD_MISSING`: A required field value or input was not supplied.
- `TEMPLATE_DELETED`: The calling Flow, agent, or Apex code references a deleted template.
- `EMPTY_PROMPT_TEXT`: Every merge field or conditional section resolved to empty text.
- `DATA_PROVIDER_INVALID`: A referenced action or provider is missing, unavailable, or inaccessible.

Do not diagnose these codes as a file-size problem without checking the error reference and Resolution details.

## What are the official sources for the CombinedAttachments fix?
{: #official-sources}

Salesforce’s current documentation supports the checks and limits in this article:

- [Grounding with Related List Merge Fields](https://help.salesforce.com/s/articleView?id=sf.prompt_builder_ground_related_list.htm&language=en_US&type=5), accessed December 4, 2026. It covers layouts, access, zero-result behaviour, Salesforce Files, classic Attachments, and Combined Attachments.
- [Add a Related List with File Inputs to a Flex Prompt Template](https://help.salesforce.com/s/articleView?id=ai.prompt_builder_add_related_lists_file_flex.htm&language=en_US&type=5), accessed December 4, 2026. It documents the resource-picker procedure.
- [Grounding with File Inputs](https://help.salesforce.com/s/articleView?id=ai.prompt_builder_ground_file.htm&language=en_US&type=5), accessed December 4, 2026. It explains conversion and Resolution warnings.
- [Prompt Builder Limits](https://help.salesforce.com/s/articleView?id=ai.prompt_builder_limits.htm&language=en_US&type=5), accessed December 4, 2026. It specifies 10 files and 15 MB per request.
- [Troubleshoot Prompt Builder](https://help.salesforce.com/s/articleView?id=ai.prompt_builder_troubleshoot.htm&language=en_US&type=5), accessed December 4, 2026. It covers save failures, stale resources, permissions, and excluded files.
- [Prompt Builder Errors](https://developer.salesforce.com/docs/ai/agentforce/guide/error-ref-prompt-builder.html), accessed December 4, 2026. It defines the related API error codes.
- [Ground Prompt Templates with Microsoft Office, Text, and Email Files](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein_prompt_builder_file_input.htm&release=264&type=5), Winter ’27 release note, accessed December 4, 2026.
- [File Inputs in Prompt Builder](https://developer.salesforce.com/blogs/2025/05/unlock-multi-modal-ai-with-file-inputs-in-prompt-builder), published May 2025 and accessed December 4, 2026.

The original reports are available on [Salesforce Stack Exchange for the exact Agent error](https://salesforce.stackexchange.com/questions/438037/salesforce-prompt-builder-error-these-fields-haven-t-been-defined-or-don-t-e) and the [Case and Campaign file-grounding question](https://salesforce.stackexchange.com/questions/439136/prompt-template-cannot-find-the-resource-to-add-the-notes-and-attachments-of-the). Their proposed explanations are community claims, not confirmed Salesforce product diagnoses.

## What is included in the CombinedAttachments solution kit?
{: #solution-kit}

The configuration fix requires no deployment. Rebuild the Flex input and insert Notes & Attachments through **Setup → Prompt Builder → template version → Insert Resource**.

The optional link-audit code uses these SFDX files:

```text
force-app/main/default/classes/
├── PromptFileGroundingAudit.cls
├── PromptFileGroundingAudit.cls-meta.xml
├── PromptFileGroundingAuditTest.cls
└── PromptFileGroundingAuditTest.cls-meta.xml
```

Use this metadata content for both class metadata files:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ApexClass xmlns="http://soap.sforce.com/2006/04/metadata">
    <apiVersion>68.0</apiVersion>
    <status>Active</status>
</ApexClass>
```

Deploy the optional audit classes:

```bash
sf project deploy start \
  --source-dir force-app/main/default/classes
```

Run the focused test:

```bash
sf apex run test \
  --tests PromptFileGroundingAuditTest \
  --result-format human \
  --wait 20
```

After deployment, create an autolaunched Flow from **Setup → Flows → New Flow → Autolaunched Flow**. Add the **Audit Prompt Grounding Files** Apex action, pass the parent record ID, and inspect `linkedFileCount` and `contentDocumentIds`. The audit confirms the link structure; the Prompt Builder resource-picker steps remain the actual fix for the template error.
