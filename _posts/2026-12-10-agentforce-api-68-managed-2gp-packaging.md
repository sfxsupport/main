---
topic_research:
  source: "research"
  new_market: true
  scores: {"demand": 3, "ai_fit": 3, "gap": 3, "timely": 3}
  evidence:
    - "https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5"
    - "https://developer.salesforce.com/blogs/2026/11/agentforce-metadata-types-in-winter-27-dive-into-aiagentdefinition"
    - "https://salesforce.stackexchange.com/questions/439744/recommended-approach-for-packaging-and-distributing-agentforce-agents-in-a-manag"
layout: blog-post
sfx_blog: true
featured: false
title: "Package Agentforce After the API 68 Metadata Change"
seo_title: "Agentforce API 68 Deployment and Managed 2GP Fix"
description: "Fix Agentforce API 68 mixed metadata deployments. Keep AiAgentDefinition out of managed 2GP and deploy the agent separately after package install."
date: 2026-12-10 19:30:00 +0530
last_modified_at: 2026-12-10 19:30:00 +0530
permalink: /blog/agentforce-api-68-managed-2gp-packaging/
primary_category: "Salesforce Troubleshooting"
series: "Agentforce errors"
categories:
  - salesforce-ai
tags:
  - Agentforce managed 2GP packaging
  - Salesforce API 68
  - AiAgentDefinition
  - AiAgentDefinitionVersion
  - AiAuthoringBundle
  - Salesforce Metadata API
reading_time: "10 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/agentforce-api-68-managed-2gp-packaging.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: API 68 deployments fail when old and new agent metadata are mixed, and AiAgentDefinition metadata cannot be included in managed 2GP."
proficiency: "Intermediate"
answer: "API 68 rejects deployments that mix an Agentforce agent’s legacy Bot or BotVersion metadata with its new definition or version. Managed 2GP also excludes AiAgentDefinition, AiAgentDefinitionVersion, and AiAuthoringBundle. Keep supported dependencies in managed 2GP, install the package first, then deploy freshly retrieved API 68 agent metadata into the subscriber org."
faq:
  - q: "Can I include AiAgentDefinition in an Agentforce managed 2GP package?"
    a: "Salesforce excludes AiAgentDefinition, AiAgentDefinitionVersion, and AiAuthoringBundle from managed 2GP. Package supported dependencies and deploy the agent to the subscriber org through Metadata API after installation."
  - q: "Can an unlocked package include an Agent Script agent?"
    a: "The Metadata Coverage Report lists AiAgentDefinition and AiAgentDefinitionVersion for unlocked packaging. AiAuthoringBundle is excluded, so an unlocked package alone cannot deliver the Agent Script source."
  - q: "Does API 68 still support Bot and BotVersion?"
    a: "API 68 supports Bot and BotVersion for classic Einstein Bots. Use AiAgentDefinition and AiAgentDefinitionVersion for Agentforce agents at API 68, or use API 67 for an end-to-end legacy Agentforce deployment."
  - q: "Can I deploy only AiAgentDefinitionVersion?"
    a: "Yes, if the matching AiAgentDefinition already exists in the target org. Include the matching AiAuthoringBundle when the version uses Agent Script, and make sure its other dependencies are available."
  - q: "Will a managed package upgrade update the subscriber’s Agentforce agent?"
    a: "Install the compatible package version and deploy the new agent version separately. Preview the agent in the subscriber org, then commit and activate the version when it is ready."
extra_css:
  - /assets/css/blog.css
toc:
  - id: why-api-68-fails
    label: "What changed in API 68"
  - id: common-causes
    label: "Common causes"
  - id: fix-manifest
    label: "Working manifest and commands"
  - id: diagnose
    label: "Diagnosis and subscriber setup"
  - id: reproduce
    label: "Safe reproduction"
  - id: prevent
    label: "Prevention and upgrades"
  - id: related-errors
    label: "Related errors"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

An Agentforce release can fail during an API 68 metadata deployment or when the Dev Hub builds a managed 2GP version.

If the agent previews in your build org but CI turns red, check which command failed. A component failure from `sf project deploy start` and a package version failure from `sf package version create` point to different inputs.

## Why does Agentforce packaging change at API 68?
{: #why-api-68-fails}

Winter ’27 introduced `AiAgentDefinition` for agent-level settings and `AiAgentDefinitionVersion` for each version’s settings, planner, subagents, and actions. Salesforce corrected the release note the week of November 2, 2026, to confirm that managed packaging is unsupported for both new types. [Winter ’27 release note changes](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5)

At API 68, Salesforce rejects an Agentforce deployment when the same agent appears in both the legacy and new formats. `Bot` and `BotVersion` remain valid for classic Einstein Bots. Salesforce documents the validation, but the public references give no verbatim CLI or server error for the mixed deployment or the managed package failure. Use the failing component type and API version to identify the cause. [Salesforce Developers’ November 2026 API 68 guide](https://developer.salesforce.com/blogs/2026/11/agentforce-metadata-types-in-winter-27-dive-into-aiagentdefinition)

For AppExchange distribution, Salesforce documents managed packaging for eligible actions, topics, prompt templates, and legacy agent templates. For a new Agent Script agent, install the managed dependencies first and use Salesforce’s documented org-to-org metadata deployment for the agent. The AppExchange install is one step in that rollout. [Package Agentforce Metadata Components](https://developer.salesforce.com/docs/platform/pkg2-dev/guide/dev2gp-packageable-agentforce-md.html) · [Move an Agent to a New Org](https://developer.salesforce.com/docs/ai/agentforce/guide/agent-dx-deploy-metadata.html)

## Why does an Agentforce API 68 deployment or 2GP build fail?
{: #common-causes}

Start with the command that failed. For a managed 2GP build, inspect the package directory. For an API 68 deployment, inspect the manifest and the files selected by CI.

| Cause | How to confirm | Fix |
| --- | --- | --- |
| Managed 2GP includes unsupported agent types | The create report names `AiAgentDefinition`, `AiAgentDefinitionVersion`, or `AiAuthoringBundle`. All three have blank managed packaging columns. | Move all three out of the managed package path. Deploy the agent after package installation. |
| One agent appears in both formats | Compare the same agent’s API name in `bots/`, `genAiPlannerBundles/`, `aiAgents/`, and `aiAgentDefinitionVersions/`. | Retrieve and deploy the API 68 representation, or use API 67 and legacy metadata throughout. |
| API versions disagree | Compare both org releases, the manifest version, `sourceApiVersion`, and CI’s `--api-version`. | Use API 68 when both orgs support it. Otherwise use API 67 for the legacy deployment. |
| Definition or version is missing | The target lacks the parent, or the manifest includes the definition without a version. | Include the definition and at least one version on first deploy. For a version-only deploy, verify that the parent already exists. |
| Agent Script source is missing | The agent uses Agent Script and the matching `AiAuthoringBundle` is absent from the deploy selection. | Include the retrieved authoring bundle for that version. |
| Dependencies or versions have drifted | The retrieve skipped dependency expansion, the CLI is outdated, or the target has versions absent from source. | Update the CLI, retrieve direct dependencies, add required transitive dependencies, and reconcile versions. |

Unlocked packaging supports the definition and version. The coverage report also shows that `AiAuthoringBundle` is unavailable for unlocked packaging, so an Agent Script rollout still needs a way to deploy that bundle. [Metadata Coverage Report](https://developer.salesforce.com/docs/success/metadata-coverage-report/references)

## How do I deploy Agentforce with a valid API 68 manifest?
{: #fix-manifest}

Retrieve the agent in a clean Salesforce DX project at API 68. Use a manifest with the agent definition, the selected version, and the matching authoring bundle for Agent Script.

**Bad pattern.** This API 68 deployment manifest selects both representations of version 1. Use it only for the dry run in the reproduction section.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Package xmlns="http://soap.sforce.com/2006/04/metadata">
  <types>
    <members>TestAgent</members>
    <name>AiAgentDefinition</name>
  </types>
  <types>
    <members>TestAgent#1</members>
    <name>AiAgentDefinitionVersion</name>
  </types>
  <types>
    <members>TestAgent_1</members>
    <name>AiAuthoringBundle</name>
  </types>
  <types>
    <members>TestAgent.v1</members>
    <name>BotVersion</name>
  </types>
  <version>68.0</version>
</Package>
```

**Fixed pattern.** Save this as `manifest/agent-api68.xml`. Replace `TestAgent` and the version members with the API names from your source org. `TestAgent#1` selects one version. `TestAgent#*` selects every version of that agent. For Agent Script, include the authoring bundle for each selected version. For an agent built without Agent Script, omit the `AiAuthoringBundle` block. [API 68 member names and version syntax](https://developer.salesforce.com/blogs/2026/11/agentforce-metadata-types-in-winter-27-dive-into-aiagentdefinition)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Package xmlns="http://soap.sforce.com/2006/04/metadata">
  <types>
    <members>TestAgent</members>
    <name>AiAgentDefinition</name>
  </types>
  <types>
    <members>TestAgent#1</members>
    <name>AiAgentDefinitionVersion</name>
  </types>
  <types>
    <members>TestAgent_1</members>
    <name>AiAuthoringBundle</name>
  </types>
  <version>68.0</version>
</Package>
```

Set `sourceApiVersion` to `"68.0"` in the deployment project’s `sfdx-project.json`. Use `agent-source` for the org where you built the agent and `subscriber-test` for the target test org. Authorize sandbox orgs with their own login URL. Run these commands from the deployment project.

```bash
sf --version

sf project retrieve start \
  --target-org agent-source \
  --api-version 68.0 \
  --manifest manifest/agent-api68.xml \
  --root-type-with-dependencies AiAgentDefinitionVersion
```

Salesforce CLI **2.149.9 or later** supports the new selector and dependency retrieval. Dependency retrieval is limited to **25 requests per day**, **100 components per request**, and **one level of dependencies**. An Apex action can bring in its entry class while leaving out a helper class the action calls. [Salesforce Developers’ API 68 retrieval limits](https://developer.salesforce.com/blogs/2026/11/agentforce-metadata-types-in-winter-27-dive-into-aiagentdefinition)

Review the retrieved files before deployment. Keep references to components that the target already gets from managed 2GP. For required local components that the target lacks, retrieve the files and add their members to the deployment manifest. Check custom fields, Flow references, prompt templates, and any Apex helpers. Use the dependency flag on retrieve and pass the reviewed manifest to deploy. [Move an Agent to a New Org](https://developer.salesforce.com/docs/ai/agentforce/guide/agent-dx-deploy-metadata.html) · [Salesforce CLI deploy reference](https://developer.salesforce.com/docs/platform/salesforce-cli-reference/guide/cli_reference_project_deploy_start.html)

After installing the managed dependencies in the target, validate the agent deployment.

```bash
sf project deploy start \
  --target-org subscriber-test \
  --api-version 68.0 \
  --manifest manifest/agent-api68.xml \
  --dry-run \
  --wait 30
```

The sample manifests were checked for XML syntax. The Salesforce commands require validation in your org.

## How do I diagnose the failure and set up the subscriber org?
{: #diagnose}

Identify the failing component first. Then check whether the subscriber org has the package dependencies, agent permissions, and correct version before activating the agent.

1. **Check the package build and contents.** Run the create report against the Dev Hub with the `08c` request ID from CI. Inspect the `packageDirectories` entry for your package in `sfdx-project.json`. If that path contains the three agent types, move their source to the deployment project and rebuild. Managed 2GP can carry supported Apex, Flows, custom metadata, permission sets, and eligible Agentforce assets. Salesforce requires packageable actions and topics to come from the Agentforce Asset Library. [Package version creation reference](https://developer.salesforce.com/docs/platform/salesforce-cli-reference/guide/cli_reference_package_version_create.html) · [Package Agentforce Metadata Components](https://developer.salesforce.com/docs/platform/pkg2-dev/guide/dev2gp-packageable-agentforce-md.html)

   ```bash
   sf package version create report \
     --target-dev-hub "$DEV_HUB" \
     --package-create-request-id "$PACKAGE_CREATE_REQUEST_ID"
   ```

2. **Check the deploy job, payload, and API.** In the target org, go to **Setup → Quick Find → Deployment Status** and open the failed job. Use the reported component name to inspect the selected files and CI flags. For mixed formats, retrieve fresh API 68 source in a clean project. If either org still uses API 67, set the manifest, project, and command to `67.0` and retrieve the legacy agent metadata again. [Metadata API deployment status](https://developer.salesforce.com/docs/platform/api-metadata/references/file-based-calls/meta-deploy.html) · [Agentforce DX for API 67 and earlier](https://developer.salesforce.com/docs/ai/agentforce/guide/agent-dx-api-v67-earlier.html)

3. **Check enablement, the parent, and the authoring bundle.** In both orgs, check **Setup → Quick Find → Einstein Setup** and confirm Einstein generative AI is enabled. Winter ’27 auto-enables Agentforce for entitled orgs and removes the separate Agentforce toggle. In the target, open **App Launcher → Agentforce Studio → Agents** to verify whether the agent and expected versions already exist. Check the manifest for the parent and version on the first deploy. For Agent Script, include the matching source bundle under `aiAuthoringBundles/`. The version’s `agentScript/` folder holds compiled output. [Agentforce winter release notes](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein_copilot.htm&language=en_US&type=5) · [Move an Agent to a New Org](https://developer.salesforce.com/docs/ai/agentforce/guide/agent-dx-deploy-metadata.html)

4. **Install the package and verify references.** Use the `04t` subscriber package version ID. Confirm installation under **Setup → Quick Find → Installed Packages**. Build or rehearse the agent in an org with the same package installed so the retrieved agent references the actual namespaced actions and fields. A direct managed Apex action needs a `global` class, a `global static` invocable method, and `global` input and output types and invocable members. In Agentforce Builder, verify the action binding and test its inputs and outputs. [Package install reference](https://developer.salesforce.com/docs/platform/salesforce-cli-reference/guide/cli_reference_package_install.html) · [Design Managed Apex for Agentforce](https://developer.salesforce.com/docs/platform/apex-dev/references/apex-dev/apex-manpkgs-agent.html)

   ```bash
   sf package install \
     --package "$SUBSCRIBER_PACKAGE_VERSION_ID" \
     --target-org subscriber-test \
     --wait 30
   ```

5. **Assign the agent user and go live.** Deploy with the command in the solution kit. For a draft, use Salesforce CLI string replacement for the target username or assign the user in Agentforce Builder. For a committed version that needs a different user, create a new draft version. Use **Setup → Quick Find → Permission Sets → [permission set] → Manage Assignments** to grant the agent user the access its actions require. Preview the version in Agentforce Builder, choose **Commit Version**, then **Activate**. For Enhanced Chat v2, configure the connection in Builder and publish the embedded service deployment for the channel. [Agent username replacement](https://developer.salesforce.com/docs/ai/agentforce/guide/string-replace-example.html) · [Permission set assignments](https://help.salesforce.com/s/articleView?id=platform.perm_sets_manage_assignments.htm&language=en_US&type=5) · [Agent activation](https://help.salesforce.com/s/articleView?id=ai.agent_versions_commit.htm&language=en_US&type=5) · [Enhanced Chat v2 setup](https://help.salesforce.com/s/articleView?id=ai.service_agent_deploy_enhanced_chat_v2.htm&language=en_US&type=5)

## How do I reproduce the API 68 failure safely?
{: #reproduce}

Use an Agentforce-enabled Winter ’27 Developer Edition org and an inactive test agent. A dry run exercises Metadata API validation without saving the deployment.

1. Create and commit version 1 of a simple Agent Script agent in Agentforce Builder. Leave it inactive and use an agent without production integrations.
2. Retrieve the new representation at `68.0` using the fixed manifest. In a second clean DX project, use the legacy `67.0` manifest syntax to retrieve the same committed version. Copy the legacy `bots/` source for that agent into the disposable API 68 project.
3. Save the bad manifest as `manifest/agent-mixed.xml`. Use the legacy version member returned by your retrieve. Run the dry-run command with that manifest and your Developer Edition alias. Expect a failure on the legacy Agentforce component or the mixed version payload. Repeat with the fixed manifest and inspect any remaining dependency errors.
4. To reproduce the separate packaging failure, use a disposable managed package in a packaging-enabled Dev Hub. Add the retrieved agent metadata to its package directory and request a beta version. Inspect the create report and keep the experiment out of your release package. [Agentforce DX for API 67 and earlier](https://developer.salesforce.com/docs/ai/agentforce/guide/agent-dx-api-v67-earlier.html) · [Salesforce CLI deploy reference](https://developer.salesforce.com/docs/platform/salesforce-cli-reference/guide/cli_reference_project_deploy_start.html) · [Package version creation reference](https://developer.salesforce.com/docs/platform/salesforce-cli-reference/guide/cli_reference_package_version_create.html)

## How do I prevent Agentforce packaging failures on upgrades?
{: #prevent}

Release the managed package version and its compatible agent version together. Automate package installation, deployment validation, and deployment in that order. Keep activation as a subscriber rollout step after a preview with the intended user and channel.

- Check package directories in CI for unsupported agent types. Check API 68 deployment manifests for duplicate legacy and new representations of the same agent. Keep classic Einstein Bots eligible.
- Track the `04t` package ID, agent API name, exact agent version, and required subscriber settings in release notes. Rehearse both a clean install and an upgrade.
- Compare versions in source and target before each upgrade. Salesforce can block a future deployment when a target-created version has no corresponding source version. Reconcile the versions before retrying. Keep the prior compatible version available for reactivation if the new version fails its smoke test. [Move an Agent to a New Org](https://developer.salesforce.com/docs/ai/agentforce/guide/agent-dx-deploy-metadata.html) · [Agent activation](https://help.salesforce.com/s/articleView?id=ai.agent_versions_commit.htm&language=en_US&type=5)

For validation and rollback gates, see [12 Salesforce Deployment Interview Questions: Validation to Rollback](/blog/salesforce-deployment-interview-runbook/).

## Related errors
{: #related-errors}

Three other API 68 validations can fail after you remove the legacy metadata. Check the component named in the deploy report.

- **Version without a parent definition.** Include `AiAgentDefinition` in the deployment or verify that the target already has it.
- **Definition without a version.** Add at least one matching `AiAgentDefinitionVersion`.
- **Agent Script version without its source.** Include the version’s `AiAuthoringBundle`. [Salesforce’s API 68 deployment rules](https://developer.salesforce.com/docs/ai/agentforce/guide/agent-dx-deploy-metadata.html)

## Official sources
{: #official-sources}

Salesforce Help records the managed packaging correction. Salesforce Developers documents type coverage and the supported retrieve and deploy workflow. References checked December 10, 2026.

- Winter ’27 update, week of November 2, 2026. [Release note changes](https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5) · [Simplified agent metadata release note](https://help.salesforce.com/s/articleView?id=release-notes.rn_agentforce_metadata.htm&language=en_US&type=5)
- November 2026 metadata mapping, CLI requirements, and retrieval limits. [Agentforce Metadata Types in Winter ’27](https://developer.salesforce.com/blogs/2026/11/agentforce-metadata-types-in-winter-27-dive-into-aiagentdefinition)
- Metadata type references and packaging coverage. [AiAgentDefinition](https://developer.salesforce.com/docs/platform/api-metadata/references/meta-types/metadata-aiagentdefinition.html) · [AiAgentDefinitionVersion](https://developer.salesforce.com/docs/platform/api-metadata/references/meta-types/metadata-aiagentdefinitionversion.html) · [Metadata Coverage Report](https://developer.salesforce.com/docs/success/metadata-coverage-report/references)

## Solution kit
{: #solution-kit}

Use a Salesforce DX project with freshly retrieved API 68 agent files and a reviewed deployment manifest. The metadata fix requires no new Apex classes or test classes.

```text
sfdx-project.json
manifest/
  agent-api68.xml
force-app/main/default/
  aiAgents/                       # Retrieved TestAgent definition
  aiAgentDefinitionVersions/      # Retrieved TestAgent version 1 files
  aiAuthoringBundles/              # Retrieved TestAgent_1 bundle for Agent Script
```

Keep each retrieved bundle intact. Include any required local dependencies still missing from the target, with their metadata files, in the same DX layout. Examples include `objects/` for custom fields, `flows/` for local flows, and `classes/` for local Apex with its `.cls-meta.xml` files. Keep the managed package project’s `sfdx-project.json` and package source with the managed build.

After the dry run succeeds, run the deployment. If the release changes an Apex action, set `ACTION_TEST_CLASS` to its existing test class and run the test command in your verification org. Preview the agent separately to verify the action binding and runtime permissions. [Salesforce CLI Apex test reference](https://developer.salesforce.com/docs/platform/salesforce-cli-reference/guide/cli_reference_apex_run_test.html)

```bash
sf project deploy start \
  --target-org subscriber-test \
  --api-version 68.0 \
  --manifest manifest/agent-api68.xml \
  --wait 30

sf apex run test \
  --target-org subscriber-test \
  --class-names "$ACTION_TEST_CLASS" \
  --result-format human \
  --wait 30
```

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.
