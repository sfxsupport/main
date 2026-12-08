---
topic_research:
  source: "growth"
  new_market: false
  scores: {"demand": 3, "ai_fit": 4, "gap": 5, "timely": 0}
  evidence:
    - "Google autocomplete: no agentforce for developers permission in default org; einstein trust layer not showing; salesforce ai not working; salesforce generative ai user permission set; salesforce generative ai user permission"
layout: blog-post
sfx_blog: true
featured: false
title: "Fix no agentforce for developers permission in default org"
seo_title: "no agentforce for developers permission in default org: Fix"
description: "Fix no agentforce for developers permission in default org by selecting the right VS Code org, enabling Einstein, and assigning Agentforce Vibes access."
date: 2026-12-08 14:21:00 +0530
last_modified_at: 2026-12-08 14:21:00 +0530
permalink: /blog/fix-missing-salesforce-ai-permissions-einstein-setup-toggles-vs-code-a/
primary_category: "Salesforce Troubleshooting"
series: "Salesforce AI Permission & Setup Errors"
categories:
  - salesforce-ai
tags:
  - "no agentforce for developers permission in default org"
  - agentforce-vibes
  - einstein-setup
  - salesforce-permission-sets
  - salesforce-cli
  - vscode
reading_time: "9 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/fix-missing-salesforce-ai-permissions-einstein-setup-toggles-vs-code-a.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: no agentforce for developers permission in default org"
proficiency: "Intermediate"
answer: "The search phrase points to missing access to the Salesforce coding extension, now called Agentforce Vibes. A common cause is VS Code targeting a different org from the one your admin configured. Run sf org display, select the intended org, then verify Agentforce Vibes, Einstein, and the connected user's entitlement."
faq:
  - q: "Which permission set do I need for Agentforce Vibes in VS Code?"
    a: "For paid Flex Credits access, assign Agentforce Developer and Admin Tools. The org needs the Agentforce Platform Developer and Admin permission set license. Unmetered access requires Flex setup plus an additional license and permission set."
  - q: "Why is Agentforce Vibes Extension missing from Salesforce Setup?"
    a: "Open the intended org as an admin and check its edition and hosting. Group, Professional, Essentials, and EU Operating Zone are outside the standard availability. Qualifying Government Cloud Plus orgs have a separate desktop VS Code setup."
  - q: "Why is Einstein Trust Layer missing from Setup?"
    a: "Salesforce requires Einstein Generative AI to be enabled and Data 360, called Data Cloud in some documentation, to be configured. Verify both in the intended org, then search for Einstein in Setup Quick Find."
  - q: "Why is the Agentforce Vibes model picker empty after I authorize the org?"
    a: "Complete AI provider setup and check the connected user's permission set license and permission set. After an admin assigns access, restart VS Code and reopen the model picker."
  - q: "Which Salesforce generative AI user permission set lets users run prompt templates?"
    a: "Use Prompt Template User to run templates and Prompt Template Manager for users who create or manage templates. Agentforce Vibes uses its own entitlement."
extra_css:
  - /assets/css/blog.css
toc:
  - id: meaning
    label: "What the problem means"
  - id: causes
    label: "Common causes"
  - id: fix
    label: "Fix in VS Code and Setup"
  - id: reproduce
    label: "Reproduce in Developer Edition"
  - id: prevent
    label: "Prevent repeat failures"
  - id: related-errors
    label: "Related errors"
  - id: sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

Agentforce for Developers access is missing for the default Salesforce org in your IDE.

You open a Salesforce DX project in VS Code and the coding extension stops responding, or the Generate Code command is missing in an older installation. The access problem can also show up in the browser IDE formerly called Code Builder.

## What does missing Agentforce for Developers permission in the default org mean?
{: #meaning}

The Salesforce coding extension needs access through the org and user selected in your workspace. Salesforce now calls the extension **Agentforce Vibes**. Its browser IDE was formerly **Code Builder**. [Salesforce DX environment setup](https://developer.salesforce.com/docs/ai/agentforce/guide/agent-dx-set-up-env.html)

Salesforce’s public docs do not confirm the exact wording `no agentforce for developers permission in default org`. A September 2023 report describes a red Einstein icon and a missing Generate Code command. The developer resolved the issue after discovering that the selected org lacked Einstein GPT access. If you use the current extension, an empty model picker or a prompt that gets no response can indicate a missing entitlement. [Original GitHub report](https://github.com/forcedotcom/Einstein-GPT-for-Developers/discussions/4) · [Agentforce Vibes FAQ](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-faqs.html)

## Why does VS Code show missing Agentforce for Developers permission?
{: #causes}

Check the default org first because its org ID and username tell you which Setup pages and user assignments matter. A successful Salesforce login establishes the connection. Agentforce Vibes access also depends on org eligibility, org settings, and the entitlement for the connected user. [VS Code default org guide](https://developer.salesforce.com/docs/platform/sfvscode-extensions/guide/default-org.html) · [Agentforce Vibes license guide](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-entitlement-setup.html)

| Cause | How to confirm | Fix |
| --- | --- | --- |
| Wrong default org or user | Run `sf org display` in the project folder. Compare the org ID and username with the account the admin configured. | Select the intended org in the VS Code footer. |
| Missing or stale authorization | Run **SFDX: Open Default Org**. If the org cannot open, check the CLI login error. | Reauthorize the intended org with its current My Domain URL. |
| An org-wide switch is off | In Setup, check **Agentforce Vibes Extension** and **Einstein Setup**. | Enable Agentforce Vibes and **Turn on Einstein**. |
| Edition or hosting restriction | An admin searches Setup and cannot find the extension setting. Check the org’s edition and hosting. | Use an eligible org or follow the Government Cloud Plus instructions if they apply. |
| Scratch org created without the right Dev Hub setup | Check the Dev Hub used for creation, the scratch org edition, and the scratch definition. | Enable Agentforce Vibes in that Dev Hub and create a Developer or Enterprise scratch org. |
| Missing paid entitlement or incomplete provider setup | The picker is empty or prompts get no response. Check the provider, the org’s permission set licenses, and the connected user’s assignments. | Complete provider setup and assign the permission set for the user’s access type. |

## How do I fix missing Agentforce for Developers permission in VS Code?
{: #fix}

Set the eligible Salesforce org as your project default, then verify both Setup switches and the connected user’s access. Use the VS Code integrated terminal from the folder that contains `sfdx-project.json`.

**Common mistake:** opening the intended org by alias while leaving another org selected as the project default.

```bash
sf org open --target-org vibes-dev
```

**Fix:** if the intended org is already authorized, set that alias as the project default. Replace `vibes-dev` with your authorized alias.

```bash
sf config set target-org=vibes-dev
sf org display
sf org open
```

Compare the displayed **Org Id** with **Setup → Company Information → Salesforce.com Organization ID**. Check the username too. A correct org ID with a different username can explain why an admin sees working AI access and you still get an empty picker. Keep the raw `sf org display` output private because it can contain credentials. [Salesforce CLI Setup Guide](https://resources.docs.salesforce.com/latest/latest/en-us/sfdc/pdf/sfdx_setup.pdf#page=34) · [Salesforce CLI org commands](https://github.com/salesforcecli/plugin-org#sf-org-display)

### 1. Reauthorize the correct org if VS Code cannot open it

In VS Code, click the org name or plug icon in the footer. Select the authorized org or run **SFDX: Authorize an Org** from the Command Palette. Then run **SFDX: Open Default Org**. For CLI browser authorization, copy **Current My Domain URL** from **Setup → My Domain** and replace the example URL below. For a sandbox, use its own enhanced My Domain URL. [VS Code default org guide](https://developer.salesforce.com/docs/platform/sfvscode-extensions/guide/default-org.html) · [Salesforce DX authorization troubleshooting](https://developer.salesforce.com/docs/platform/sfdx-dev/guide/sfdx-dev-troubleshoot-auth-errors.html)

```bash
sf org login web \
  --instance-url https://your-domain.my.salesforce.com \
  --alias vibes-dev \
  --set-default
sf org display
sf org open
```

If browser authorization fails with `AuthCodeExchangeError`, run `sf doctor` and check the CLI version. Have the admin confirm that the org allows API access, the connecting user has API access, and any custom connected app is configured for that user. When the browser opens the right org under the right user, continue with Setup. [Salesforce CLI web login reference](https://github.com/salesforcecli/plugin-auth#sf-org-login-web) · [Salesforce DX authorization troubleshooting](https://developer.salesforce.com/docs/platform/sfdx-dev/guide/sfdx-dev-troubleshoot-auth-errors.html)

### 2. Turn on Agentforce Vibes and Einstein in the target org

1. Sign in as an admin to the org verified by ID. Open **Setup**, search Quick Find for **Agentforce Vibes Extension**, and turn on the extension. The install guide also uses **Agentforce Vibes** as the Quick Find search term.
2. In **Setup → Einstein Setup**, enable **Turn on Einstein** if the switch is off.
3. If you use the browser IDE, open **Agentforce Vibes** from the Salesforce gear menu and complete the terms prompt if Salesforce shows it. In desktop VS Code, confirm the extension is enabled in the workspace.

If your repository tracks this setting, check `agentforceForDevelopersOptOut` in `AgentforceForDevelopersSettings`. Starting with Metadata API 62.0, `true` opts the org out and `false` enables the feature. The documented default is `false`. [Agentforce Vibes admin settings](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-admin-settings.html) · [Extension setup](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-extension-setup.html) · [Metadata API Developer Guide](https://resources.docs.salesforce.com/latest/latest/en-us/sfdc/pdf/api_meta.pdf#page=1989)

### 3. Check the edition and hosting if Setup has no extension entry

Open **Setup → Company Information** and check the org edition. Salesforce lists Developer, Enterprise, Partner Developer, Performance, and Unlimited for Agentforce Vibes. Group, Professional, and Essentials are unsupported. EU Operating Zone is excluded. An EU org outside that offering can be eligible. If a sandbox is eligible and the tab is still missing, verify its org ID and ask the admin to confirm provisioning for that sandbox. [Agentforce Vibes admin settings](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-admin-settings.html)

For **Government Cloud Plus**, check the dedicated Salesforce setup guide. It documents desktop VS Code access for qualifying orgs with Agentforce Vibes enabled. The browser IDE is excluded. Some Salesforce overview pages still list Government Cloud as unavailable, so use the dedicated guide for the desktop setup. [Agentforce Vibes in Government Cloud](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-government-cloud.html)

### 4. Verify the Dev Hub and scratch org definition

Open the **Dev Hub org’s Setup → Agentforce Vibes Extension** and enable the extension there. Verify that the project’s `config/project-scratch-def.json` specifies Developer or Enterprise and that the scratch org was created from the intended Dev Hub. For unmetered access, Salesforce documents the `AgentforceVibesUnmeteredAccess` feature from Summer ’26. Add it to `features` before creating a new scratch org, and confirm that the Dev Hub already has unmetered access. Older Einstein beta instructions used `EinsteinGPTForDevelopers`. [Current scratch org rules](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-faqs.html) · [Einstein for Developers open beta instructions, August 2023](https://developer.salesforce.com/blogs/2023/08/einstein-for-developers-open-beta)

### 5. Check the license and assign access to the connected user

For paid Flex Credits access, open **Setup → Company Information → Permission Set Licenses**. Look for **Agentforce Platform Developer and Admin**. If the license is missing, have your Salesforce account team confirm the qualifying entitlement for that org. If the license is present, go to **Setup → Permission Sets → Agentforce Developer and Admin Tools → Manage Assignments → Add Assignments**. Select the username from `sf org display` and confirm. Salesforce says the assignment grants both the set and its associated license. [Agentforce Vibes license guide](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-entitlement-setup.html)

For unmetered access, retain the Flex assignment and verify that **Unmetered Platform Developer and Admin AI User** appears in **Company Information → Permission Set Licenses**. Go to **Setup → Permission Sets → New** and create a permission set with that license. On the new set, open **System Permissions → Edit**, search `unmetered`, and enable **Provides access to unmetered Agentforce Vibes and AI-powered developer and admin tools**. Save, then use **Manage Assignments → Add Assignments** to assign the set to the connected user. [Agentforce Vibes license guide](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-entitlement-setup.html)

Restart VS Code after the assignment. Open Agentforce Vibes and complete its setup checklist, including the AI provider setup if prompted. Select a model and send a short prompt such as “Reply with one sentence confirming this chat is working.” A model in the picker and a reply verify more than browser authorization alone. [Agentforce Vibes setup](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-user-setup.html) · [Agentforce Vibes FAQ](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-faqs.html)

### If Einstein Trust Layer is missing or Prompt Builder still fails

For **Einstein Trust Layer**, verify that **Data 360** is provisioned and configured. Salesforce Help also calls it **Data Cloud**. Then check **Setup → Einstein Setup → Turn on Einstein**. After setup syncs, search Quick Find for **Einstein** and select **Einstein Trust Layer**. If **Einstein Setup** itself is missing for an admin, check the edition and prerequisites for the specific AI feature you want to use. [Einstein Generative AI setup](https://help.salesforce.com/s/articleView?id=generative_ai_enable.htm&language=en_US&type=5) · [Einstein Trust Layer setup](https://help.salesforce.com/s/articleView?id=ai.generative_ai_trust_setup.htm&language=en_US&type=5)

For **Prompt Builder**, the permission depends on the action. From **Setup → Permission Sets**, assign **Prompt Template User** to users who run templates. Assign **Prompt Template Manager** to users who create and manage templates. If a user can see a prompt but cannot run it, verify **Execute Prompt Templates** in the assigned set. [Enable Prompt Builder](https://help.salesforce.com/s/articleView?id=prompt_builder_enable.htm&language=en_US&type=5) · [Prompt Builder troubleshooting](https://help.salesforce.com/s/articleView?id=ai.prompt_builder_troubleshoot.htm&language=en_US&type=5)

## How do I reproduce missing Agentforce access in Developer Edition?
{: #reproduce}

Use a dedicated Developer Edition org to reproduce the access failure by switching off Agentforce Vibes while keeping the same authenticated org and user. The symptom depends on the extension version. Salesforce does not document a guaranteed tooltip for this test. [Developer Edition availability](https://developer.salesforce.com/blogs/2026/04/new-developer-edition-agentforce-vibes-claude-mcp) · [Extension setup](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-extension-setup.html)

1. Authorize the Developer Edition org in a test Salesforce DX project and set the org as the default. Verify the org ID and username with `sf org display`.
2. Confirm that Agentforce Vibes can answer a short test prompt. If a new org cannot answer the baseline prompt, resolve that issue before toggling access.
3. In that test org, open **Setup → Agentforce Vibes Extension** and disable the extension. Reload the VS Code window. Run `sf org open` to confirm the org connection still works, then check the Agentforce Vibes panel.
4. Re-enable the extension, reload VS Code, and repeat the same prompt. A reply shows that access was restored for the same org and user.

## How do I prevent Agentforce Vibes access from breaking again?
{: #prevent}

Record the expected org ID, alias, and access type in the team’s setup instructions. Recheck the org ID and username after switching projects or replacing a scratch org. After a sandbox refresh, verify the Settings pages, permission set licenses, and assignments in the sandbox itself. [VS Code default org guide](https://developer.salesforce.com/docs/platform/sfvscode-extensions/guide/default-org.html) · [Agentforce Vibes license guide](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-entitlement-setup.html)

If prompts worked before and then stopped, check usage as well as permissions. Salesforce’s FAQ lists **110 requests or 1.5 million tokens per Developer Edition org**, whichever comes first, within one month of first use, with no refresh. For the premium unmetered models in the billing guide, Salesforce lists **3,600 requests or 50 million tokens per user per org**, whichever comes first, resetting every **30 days** after first use. The FAQ lists **2,500 requests or 36 million tokens per org** for older premium models. Check the relevant model and entitlement to find the applicable limit. [Agentforce Vibes FAQ](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-faqs.html) · [Agentforce Vibes billing guide](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-admin-billing.html)

For more on Salesforce access, see [profiles, permission sets, and user access](/blog/salesforce-admin-interview-permission-sets/).

## Related errors
{: #related-errors}

Match the error to where it occurs. A browser login failure needs a different fix from a prompt that fails after login.

- `SFApiRequestError: eGPT Request Error` appeared in the legacy Generate Code command. Switching to `BlockCodeGen` restored the command in one report, but generation still failed until the developer corrected the org selection. [September 2023 GitHub report](https://github.com/forcedotcom/Einstein-GPT-for-Developers/discussions/4)
- `AuthCodeExchangeError` with `invalid_grant::authentication failure` occurs during browser authorization. Check CLI version, API access, the enhanced My Domain URL, and connected app settings. [Salesforce DX authorization troubleshooting](https://developer.salesforce.com/docs/platform/sfdx-dev/guide/sfdx-dev-troubleshoot-auth-errors.html)
- `Invalid Authentication State` was documented during Code Builder’s Web Auth transition. For that transition, Salesforce gave an instance refresh time of about **15 minutes**. [Code Builder release notes, August 28, 2025](https://github.com/forcedotcom/code-builder-feedback/blob/main/release-notes.md)

## Official sources
{: #sources}

Use Salesforce’s setup and entitlement guides for the current labels. The following sources were checked on December 8, 2026.

- Extension Setup labels, org-wide switches, and edition rules. [Set Up Agentforce Vibes for Your Org](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-admin-settings.html)
- Flex Credits and unmetered permission set licenses and assignments. [Assign Licenses for Agentforce Vibes](https://developer.salesforce.com/docs/platform/agentforcevibes/guide/afv-entitlement-setup.html)
- VS Code org selection and OAuth troubleshooting. [Change or Open Your Default Org](https://developer.salesforce.com/docs/platform/sfvscode-extensions/guide/default-org.html) · [Resolve Common Authorization Errors](https://developer.salesforce.com/docs/platform/sfdx-dev/guide/sfdx-dev-troubleshoot-auth-errors.html)
- Einstein, Data Cloud, and feature-specific access. [Set Up Einstein Generative AI](https://help.salesforce.com/s/articleView?id=generative_ai_enable.htm&language=en_US&type=5) · [Enable Prompt Builder](https://help.salesforce.com/s/articleView?id=prompt_builder_enable.htm&language=en_US&type=5)

## Solution kit
{: #solution-kit}

This fix uses VS Code and Salesforce Setup. No deployment is needed.

1. In VS Code, set the intended org as the default and verify the org ID and username with `sf org display`.
2. In that org, enable **Setup → Agentforce Vibes Extension** and **Setup → Einstein Setup → Turn on Einstein**.
3. For paid access, check **Setup → Company Information → Permission Set Licenses**. Then assign the applicable set under **Setup → Permission Sets → Manage Assignments → Add Assignments**.
4. Restart VS Code, select a model, and confirm that a short prompt returns a reply.

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.
