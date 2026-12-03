---
topic_research:
  source: "growth"
  new_market: false
  scores: {"demand": 3, "ai_fit": 3, "gap": 3, "timely": 0}
  evidence:
    - "Google autocomplete: no agentforce for developers permission in default org; salesforce generative ai user permission set; salesforce generative ai user permission; salesforce ai not working; einstein trust layer not showing"
layout: blog-post
sfx_blog: true
featured: false
title: "No Agentforce for Developers Permission in Default Org: Fix"
seo_title: "No Agentforce for Developers Permission in Default Org"
description: "Fix 'No Agentforce for Developers permission in default org' by selecting the right org, enabling Einstein, and assigning Vibes access."
date: 2026-12-03 14:33:00 +0530
last_modified_at: 2026-12-03 14:33:00 +0530
permalink: /blog/fix-no-agentforce-for-developers-permission-in-default-org-ai-errors/
primary_category: "Salesforce Troubleshooting"
series: "Agentforce & AI Permission Errors"
categories:
  - salesforce-ai
tags:
  - no agentforce for developers permission in default org
  - Agentforce Vibes
  - Generative AI User permission set
  - Salesforce AI permissions
  - Einstein Trust Layer
  - Salesforce CLI
reading_time: "10 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/fix-no-agentforce-for-developers-permission-in-default-org-ai-errors.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: No Agentforce for Developers permission in default org (and missing Generative AI User permission set)"
proficiency: "Intermediate"
answer: "The message means Agentforce Vibes cannot find valid AI access for the user in the selected default org. Confirm the org and username first. Then enable Einstein and Agentforce Vibes, provision the required permission set license, assign Agentforce Developer and Admin Tools, and restart VS Code."
faq:
  - q: "How do I fix no Agentforce for Developers permission in default org?"
    a: "Select the intended default org, verify the authenticated username, and assign that user the current Agentforce Vibes entitlement. Restart VS Code after the assignment."
  - q: "Why is the Generative AI User permission set missing?"
    a: "That older name is not a universal requirement for Agentforce Vibes. Current Salesforce documentation uses Agentforce Developer and Admin Tools for Flex access and a custom permission set licensed by Unmetered Platform Developer and Admin AI User for unmetered access."
  - q: "Why does Agentforce Vibes show no AI models?"
    a: "The user may lack the required permission set license or the AI provider may not be configured. Check both conditions before reinstalling the extension."
  - q: "Why is Einstein Trust Layer or Agentforce Vibes not showing in Setup?"
    a: "Confirm that Einstein is enabled and that the org uses a supported edition and region. Agentforce Vibes is not available in Group, Professional, Essentials, EU Operating Zone, or Government Cloud orgs."
  - q: "Is Agentforce for Developers the same as Agentforce DX?"
    a: "No. Agentforce for Developers was renamed Agentforce Vibes Extension. Agentforce DX contains tools for creating, previewing, testing, and deploying agents."
toc:
  - id: what-it-means
    label: "What the error means"
  - id: causes
    label: "Common causes"
  - id: fix
    label: "Working fix"
  - id: diagnosis
    label: "Step-by-step diagnosis"
  - id: reproduce
    label: "Safe reproduction"
  - id: prevent
    label: "Prevention"
  - id: related-errors
    label: "Related errors"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
extra_css:
  - /assets/css/blog.css
---

```text
No Agentforce for Developers permission in default org
```

Developers report this while opening or using the Agentforce Vibes Extension in VS Code against a Salesforce default org. Salesforce has renamed Agentforce for Developers to **Agentforce Vibes Extension**. Salesforce documentation does not currently publish the quoted message verbatim, so the wording can vary by extension version.

## What does “No Agentforce for Developers permission in default org” mean?
{: #what-it-means}

Agentforce Vibes cannot establish usable AI access for the authenticated user in the selected default org. The failure can come from the org selection, the user’s entitlement chain, an org-level setting, provider configuration, or an unsupported org.

Agentforce Vibes checks the org connected through Salesforce CLI. It does not automatically use the org open in a separate browser tab. A developer can therefore receive the message while looking at an org where the correct permission was assigned.

The name also causes confusion. These products solve different problems:

- **Agentforce Vibes Extension** is the VS Code AI coding assistant formerly called Agentforce for Developers.
- **Agentforce Vibes IDE** is the browser-based development environment formerly called Code Builder.
- **Agentforce DX** provides commands and metadata tooling for building and testing agents.
- Agent-user permissions and Prompt Builder permissions do not automatically grant a human developer access to Agentforce Vibes.

The missing **Generative AI User** permission set is not, by itself, proof of a fault. Current Salesforce instructions use different entitlements for Agentforce Vibes.

## Why do I get “No Agentforce for Developers permission in default org”?
{: #causes}

The most common cause is a mismatch between the VS Code default org and the org where access was assigned. Check the causes in this order because reinstalling the extension cannot provision an org or repair a missing license.

| Cause | How to confirm | Fix |
|---|---|---|
| Wrong default org or username | Run `sf config get target-org` and `sf org display`. Compare the username and org ID with the user configured by the admin. | Set the intended org as the project default or authorize it again. |
| Missing Flex entitlement | Check **Setup > Company Information > Permission Set Licenses** for **Agentforce Platform Developer and Admin**. Check the user’s permission-set assignments. | Provision a qualifying Foundation Entitlement SKU, then assign **Agentforce Developer and Admin Tools**. |
| Incomplete unmetered entitlement | Check for **Unmetered Platform Developer and Admin AI User** and the required custom permission set. | Complete Flex setup first. Then create and assign the licensed unmetered permission set. |
| Einstein or Agentforce Vibes disabled | Open **Setup > Einstein Setup** and the **Agentforce Vibes Extension** Setup page. | Enable Einstein, enable Agentforce Vibes Extension, and accept applicable terms. |
| Unsupported org | Check the edition, operating zone, and cloud type. | Use a supported, entitled org or ask the Salesforce account team about provisioning. |
| Empty model selector | Open the model selector in Agentforce Vibes. | Complete AI-provider configuration and verify the user entitlement. |
| Scratch org lacks the feature | Inspect `config/project-scratch-def.json` and the Dev Hub entitlement. | Add `AgentforceVibesUnmeteredAccess` and recreate the scratch org from an entitled Dev Hub. |
| Stale tools or session | Run `sf version` and inspect the Salesforce extensions in VS Code. | Update the CLI and Extension Pack, reload VS Code, and authorize the org again if needed. |
| Usage exhausted | Check the usage message and Digital Wallet rather than treating every refusal as a permission error. | Wait for an applicable reset, select an included model, or use metered Flex Credits. |

Supported editions are Developer, Enterprise, Partner Developer, Performance, and Unlimited. Salesforce excludes Group, Professional, Essentials, EU Operating Zone, and Government Cloud from Agentforce Vibes availability.

## How do I fix “No Agentforce for Developers permission in default org”?
{: #fix}

Fix the target org before changing permissions. Then complete the entitlement chain for the same username shown by Salesforce CLI.

### Bad pattern: assuming the open browser org is the default org

```bash
sf config set target-org=old-sandbox
sf org open
```

This can open a valid Salesforce org while Agentforce Vibes checks a user that has no AI entitlement.

### Fixed pattern: verify and set the intended org explicitly

Replace `intended-vibes-org` with the alias or username you authorized.

```bash
sf org list
sf config set target-org=intended-vibes-org
sf config get target-org
sf org display --target-org intended-vibes-org
sf org open --target-org intended-vibes-org
```

Compare the displayed username and org ID with the user record configured by the admin. If the authorization is stale, authorize the intended org again:

```bash
sf org login web \
  --alias intended-vibes-org \
  --set-default
```

Reload VS Code after the org or permission change.

### Bad scratch-org definition

This definition enables the Agentforce platform but does not request unmetered Agentforce Vibes access:

```json
{
  "orgName": "Vibes Development",
  "edition": "Developer",
  "settings": {
    "agentPlatformSettings": {
      "enableAgentPlatform": true
    },
    "einsteinGptSettings": {
      "enableEinsteinGptPlatform": true
    }
  }
}
```

### Fixed scratch-org definition

From Summer ’26, an entitled Dev Hub can create a supported scratch org with the required feature:

```json
{
  "orgName": "Vibes Development",
  "edition": "Developer",
  "features": [
    "AgentforceVibesUnmeteredAccess"
  ],
  "settings": {
    "agentPlatformSettings": {
      "enableAgentPlatform": true
    },
    "einsteinGptSettings": {
      "enableEinsteinGptPlatform": true
    }
  }
}
```

Create the scratch org and make it the default:

```bash
sf org create scratch \
  --definition-file config/project-scratch-def.json \
  --alias vibes-scratch \
  --set-default \
  --duration-days 7
```

The Dev Hub must already have unmetered Agentforce Vibes usage enabled. Adding the feature name cannot manufacture a missing SKU.

No Apex class, test class, Flow, or deployable permission-set XML can provision the required commercial permission set license. The fix is an org entitlement and user assignment, so adding unrelated Apex would hide the real cause.

## How do I diagnose Agentforce Vibes permission errors?
{: #diagnosis}

Use the SFX Org-User-Entitlement check: confirm the org, confirm the user, and then confirm every link in the entitlement chain. This prevents a valid permission assignment in one org from being mistaken for access in another.

### 1. Confirm the default org and authenticated user

Run:

```bash
sf config get target-org
sf org display --target-org intended-vibes-org
```

In VS Code or Agentforce Vibes IDE, the status bar also shows the default org. Click the org name or plug icon and select **SFDX: Set a Default Org** when the wrong org appears.

### 2. Confirm Einstein and Agentforce Vibes

An admin should check these paths:

1. Go to **Setup > Einstein Setup**.
2. Select **Turn on Einstein** if Einstein is disabled.
3. In Setup, search for **Agentforce Vibes Extension**.
4. Enable the feature if the toggle is off.
5. Open **Settings > Agentforce Vibes** and accept the terms when prompted.

If the Agentforce Vibes option is absent, verify the edition and region before searching for permission sets. An unsupported org cannot be fixed by user assignment.

### 3. Configure metered Flex Credit access

Salesforce documents a three-part chain: Einstein enabled, a permission set license assigned, and a permission set assigned.

1. Open **Setup > Company Information > Permission Set Licenses**.
2. Verify that **Agentforce Platform Developer and Admin** appears.
3. If it is absent, ask the Salesforce account team to provision a qualifying Foundation Entitlement SKU.
4. Open **Setup > Permission Sets**.
5. Select **Agentforce Developer and Admin Tools**.
6. Select **Manage Assignments > Add Assignments**.
7. Select the developer and confirm the assignment.
8. Restart VS Code.

There is no in-product assignment that can repair a missing permission set license. The SKU must exist before the permission set becomes useful.

### 4. Configure unmetered access

Unmetered access is cumulative. Complete the Flex assignment first.

1. Open **Setup > Company Information > Permission Set Licenses**.
2. Verify **Unmetered Platform Developer and Admin AI User**.
3. Open **Setup > Permission Sets > New**.
4. Enter a label such as `Unmetered Vibes`.
5. Set **License** to **Unmetered Platform Developer and Admin AI User**.
6. Save the permission set.
7. Open **System Permissions > Edit**.
8. Search for `unmetered`.
9. Enable **Provides access to unmetered Agentforce Vibes and AI-powered developer and admin tools**.
10. Save, then select **Manage Assignments > Add Assignments**.
11. Assign the permission set to the developer.

If the unmetered license is absent, Salesforce says the org needs the **Agentforce 360 Platform—Developer and Admin Tools** SKU.

### 5. Check the model selector and provider

Salesforce documents an empty model selector as either an incomplete AI-provider configuration or missing user access. Complete the **Getting Setup for Success** checklist in the Agentforce Vibes panel. Do not treat the missing **Generative AI User** permission set name as a universal diagnosis.

### 6. Update the local tools

Run:

```bash
sf version
```

Salesforce’s FAQ requires Salesforce CLI version `2.91.5` or later. Current setup guidance also requires the latest Salesforce CLI and Salesforce Extension Pack. Update both when the setup checklist blocks progress, then reload the VS Code window.

### 7. Separate quota exhaustion from permission failure

The Salesforce FAQ published for Agentforce Vibes states a Developer Edition allowance of **110 requests or 1.5 million tokens per org**, whichever occurs first, for one month after first use, without renewal.

Salesforce’s billing page currently lists an unmetered premium limit of **3,600 requests or 50 million tokens per user per org**, whichever occurs first, resetting every 30 days after first use. Other Salesforce pages still display older or internally inconsistent figures. Check Digital Wallet and the terms attached to the org before relying on a quota number.

## How do I reproduce the Agentforce Vibes error safely?
{: #reproduce}

Reproduce the org-selection condition with two non-production Developer Edition orgs. This demonstrates the diagnosis without removing an administrator’s working permissions.

1. Authorize an entitled Developer Edition org as `vibes-enabled`.
2. Authorize a second Developer Edition org as `vibes-control`.
3. Set `vibes-control` as the default org.
4. Open the Agentforce Vibes panel and inspect the setup status or model selector.
5. Run `sf org display` and record the control org’s username.
6. Set `vibes-enabled` as the default org.
7. Reload VS Code and repeat the check.

```bash
sf config set target-org=vibes-control
sf org display
sf config set target-org=vibes-enabled
sf org display
```

This safely reproduces the wrong-default-org symptom. It may not reproduce the exact quoted text because Salesforce does not document that wording as a stable error identifier.

Do not remove the only working entitlement from a production user merely to reproduce the problem. Developer Edition orgs are intended for development rather than production use.

## How do I prevent Agentforce Vibes permission errors?
{: #prevent}

Make the target org and entitlement part of project onboarding. A short check prevents most failures after sandbox refreshes, new-user setup, and project changes.

- Give each org a clear CLI alias.
- Run `sf org display` before changing AI configuration.
- Record whether the project uses Flex Credits or unmetered access.
- Verify both the permission set license and permission set assignment.
- Recheck sandbox entitlements after refresh or creation.
- Keep the Salesforce CLI and Extension Pack current.
- Keep a valid `sfdx-project.json` at the workspace root.
- Add `AgentforceVibesUnmeteredAccess` only when the Dev Hub has that entitlement.
- Monitor usage separately from access failures.
- Review generated code before deployment.

For production AI patterns, read [A Production-Safe Salesforce AI Case Summary Pattern](/blog/salesforce-ai-case-summary-human-review/). For broader access diagnosis, use [Why Can This Salesforce User See the Record?](/blog/why-salesforce-user-can-see-record/).

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.

## What errors are related to Agentforce Vibes access?
{: #related-errors}

These messages point to different layers and need different fixes.

- **`No Default Org Set`** means VS Code has no selected target org. Authorize an org or use **SFDX: Set a Default Org**.
- **`OAUTH_APPROVAL_ERROR_GENERIC`** means org authorization failed. Investigate the OAuth login and connected-app flow before changing AI permissions.
- **`invalid_grant: restricted IP`** means an IP restriction blocked authorization. An admin must review the applicable login IP and network access policy.
- **No models in the selector** can mean missing access or incomplete AI-provider configuration.
- **Prompts receive no response** can indicate a missing Agentforce Vibes permission assignment.
- **Einstein Trust Layer not showing** is not proof that the old Generative AI User permission set is required. Check Einstein enablement, supported edition, region, and current product provisioning.

## What are the official sources for this fix?
{: #official-sources}

These Salesforce sources were accessed on December 3, 2026.

- [Assign Licenses for Agentforce Vibes](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-entitlement-setup.html) documents the Flex and unmetered entitlement chains.
- [Agentforce Vibes FAQ](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-faqs.html) covers missing models, permissions, editions, scratch orgs, limits, and CLI requirements.
- [Set Up Agentforce Vibes for Your Org](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-admin-settings.html) documents edition support, Einstein enablement, and the Agentforce Vibes Extension toggle.
- [Usage and Billing for Agentforce Vibes](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-admin-billing.html) explains Flex Credits, unmetered access, and current billing limits.
- [Change or Open Your Default Org](https://developer.salesforce.com/docs/platform/code-builder/guide/codebuilder-default-org.html) explains how the IDE selects its target org.
- [Agentforce DX environment setup](https://developer.salesforce.com/docs/ai/agentforce/guide/agent-dx-set-up-env.html) distinguishes Agentforce Vibes Extension, Agentforce Vibes IDE, and Agentforce DX.
- [Scratch org definition features](https://developer.salesforce.com/docs/platform/sfdx-dev/guide/sfdx-dev-scratch-orgs-def-file-config-values.html) documents `AgentforceVibesUnmeteredAccess`.

## What is the solution kit for this Agentforce Vibes error?
{: #solution-kit}

This is a configuration fix. A normal Developer Edition org, sandbox, or production org needs no source file, Apex class, test class, Flow, metadata deployment, or test command.

Complete these Setup actions:

1. **Setup > Einstein Setup > Turn on Einstein**.
2. Search Setup for **Agentforce Vibes Extension** and enable it.
3. **Setup > Company Information > Permission Set Licenses**.
4. Confirm **Agentforce Platform Developer and Admin**.
5. **Setup > Permission Sets > Agentforce Developer and Admin Tools**.
6. Select **Manage Assignments > Add Assignments**.
7. Assign the same username shown by `sf org display`.
8. Set that org as `target-org`.
9. Reload VS Code and complete the Agentforce Vibes setup checklist.

For an entitled scratch-org workflow, the only project file needed is:

```text
config/project-scratch-def.json
```

Create the scratch org with:

```bash
sf org create scratch \
  --definition-file config/project-scratch-def.json \
  --alias vibes-scratch \
  --set-default \
  --duration-days 7
```

No deployment is needed, so do not run `sf project deploy start`. No Apex is involved, so do not run `sf apex run test`. The working verification is the correct default username, completed entitlement assignments, a ready setup checklist, and models appearing in Agentforce Vibes.
