---
topic_research:
  source: "research"
  new_market: true
  scores: {"demand": 2, "ai_fit": 3, "gap": 1, "timely": 1}
  evidence:
    - "https://help.salesforce.com/s/articleView?id=005467563&language=en_US&type=1"
    - "https://help.salesforce.com/s/articleView?id=release-notes.rn_salesforce_in_claude.htm&language=en_US&type=5"
layout: blog-post
sfx_blog: true
featured: false
title: "Connect Salesforce Sales in Claude Beta"
seo_title: "Salesforce Claude Connector: Beta Setup"
description: "Set up the Salesforce Claude connector beta, configure OAuth and Headless 360, and verify each user's Salesforce connection."
date: 2026-11-29 07:10:00 +0530
last_modified_at: 2026-11-29 07:10:00 +0530
permalink: /blog/salesforce-claude-beta-connector-setup/
primary_category: "Salesforce Troubleshooting"
series: "MCP"
categories:
  - salesforce-ai
tags:
  - salesforce claude connector
  - Salesforce MCP
  - Claude beta
  - OAuth
  - external client app
  - Headless 360
reading_time: "9 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/salesforce-claude-beta-connector-setup.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: A Salesforce administrator needs to enable the Claude beta and verify a user's Salesforce connection."
proficiency: "Intermediate"
answer: "To connect Salesforce Sales in Claude beta, request beta access, configure a Salesforce external client app with the required OAuth scopes, and activate the Headless 360 MCP server. Connect and roll out the plugin in Claude, then have each user authorize Salesforce and ask about an account they own."
faq:
  - q: "How do I connect Salesforce to Claude beta?"
    a: "Request beta access, create an external client app with the required OAuth settings, and activate Headless 360 in Salesforce. Connect Salesforce - Beta in Claude, roll out the plugin, and have each user complete Salesforce sign-in."
  - q: "Does every user need to authorize Salesforce in Claude?"
    a: "Yes. After the administrator connects and makes the plugin available, each user signs in with their own Salesforce credentials and completes OAuth."
  - q: "Why does the Salesforce Claude connector show OAUTH_APPROVAL_ERROR_GENERIC?"
    a: "Salesforce identifies incorrect external client app OAuth settings as a possible cause. Check the callback URL, MCP and refresh-token scopes, and the documented PKCE and JWT settings before retrying."
  - q: "Does Salesforce Sales in Claude beta consume Flex Credits?"
    a: "Salesforce says the open beta has no additional charge and consumes no Flex Credits. General availability pricing had not been announced in the November 26, 2026 setup guide."
  - q: "Can external Salesforce users connect to Claude beta?"
    a: "Salesforce's beta setup guide says MCP servers do not currently support portal or external users, including Customer Community Plus users."
extra_css:
  - /assets/css/blog.css
toc:
  - id: meaning
    label: "How the connection works"
  - id: causes
    label: "Why connection problems happen"
  - id: setup
    label: "Connect and verify"
  - id: diagnosis
    label: "Diagnose connection failures"
  - id: reproduce
    label: "Reproduce safely"
  - id: prevention
    label: "Prevent problems"
  - id: related-errors
    label: "Related errors"
  - id: sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

A Salesforce administrator needs to enable Sales in Claude beta and verify that a user can connect to the right Salesforce org.

You may be setting this up for a sales user who can already sign in to both products but cannot yet see Salesforce data in Claude. The work spans Salesforce Setup, Claude organization settings, and the user's own sign-in.

## What does connecting Salesforce Sales in Claude beta involve?
{: #meaning}

The Salesforce Claude connector gives Claude access to Salesforce through a hosted Model Context Protocol (MCP) server and an authorized Salesforce identity. The administrator prepares the org and connector; each user then signs in and authorizes their own connection.

There are three separate checks:

1. **Org readiness:** Beta access, an external client app, and an active Headless 360 MCP server.
2. **Claude rollout:** The organization connector is configured and the Sales Cloud in Claude plugin is made available to users.
3. **User verification:** The intended user completes OAuth and gets a relevant answer based on Salesforce data they can access.

A successful admin connection alone does not prove that a sales user's OAuth connection works. Likewise, a successful sign-in does not grant access to every record: Salesforce profiles, permission sets, field access, and sharing still apply.

Salesforce's [beta setup guide](https://help.salesforce.com/s/articleView?id=005467563&language=en_US&type=1), published November 26, 2026, requires Enterprise Edition or higher and an active Claude Teams or Enterprise subscription. It says the open beta has no additional charge and consumes no Flex Credits; general availability pricing was yet to be announced.

There is a documentation difference to check before purchasing or testing. The [broader Salesforce in Claude setup page](https://help.salesforce.com/s/articleView?id=platform.set_up_salesforce_in_claude.htm&language=en_US&type=5) lists Developer Edition and mentions direct Enterprise, Team, or Console subscriptions, while its required-editions section says Claude Enterprise. Confirm your org, plan, and beta eligibility with Salesforce. Access to Claude only through AWS Bedrock or Google Cloud Vertex AI does not meet the direct-subscription requirement on that page.

## Why do Salesforce Claude connector problems happen?
{: #causes}

A connection can fail at eligibility, OAuth, server activation, rollout, or the individual user's access. Use the table as a **triage order**, not a frequency ranking; Salesforce has not published frequency data for these causes.

| Cause | How to confirm | Fix |
|---|---|---|
| Beta access or a required subscription is missing | Check the beta request, Salesforce edition, and direct Anthropic subscription | Request access and confirm eligibility with Salesforce |
| External client app OAuth settings are incomplete | Inspect its callback, scopes, and security settings in Salesforce Setup | Correct the settings and retry authorization |
| App is disabled or the user is excluded | Check app status and its user access policies; compare an affected user with an allowed user | Enable the app and authorize the appropriate profile or permission set |
| Headless 360 is inactive | Check **Setup → MCP Servers** under **API Catalog** | Activate Headless 360 and reconnect |
| MCP entitlement is missing | The Salesforce Servers tab is absent under MCP Servers | Ask Salesforce Support to check `MCPService_Permission` |
| Plugin is not rolled out or the user has not signed in | Check plugin availability and the user's connector in Claude | Roll out the plugin and have the user complete OAuth |
| User-specific session or data access issue | Compare the failing user's session settings and Salesforce access with a working user's | Apply the documented session workaround when it matches; correct only the access the user needs |

Salesforce documents these connection checks in its [beta troubleshooting guide](https://help.salesforce.com/s/articleView?id=005460096&language=ja&type=1), published November 26, 2026. A generic OAuth message is a starting point for diagnosis, not proof that one particular setting is wrong.

## How do I connect Salesforce Sales in Claude beta and verify a user?
{: #setup}

Request beta access, configure the Salesforce app and server, then connect and roll out the plugin in Claude. Finally, have the intended user authorize and test their own connection.

This is a configuration task. It does not require an Apex class, Flow, or deployment.

### 1. Request access and choose the test user

1. Open the [Salesforce beta setup guide](https://help.salesforce.com/s/articleView?id=005467563&language=en_US&type=1) and follow its AgentExchange listing link for **Sales Cloud in Claude**.
2. Follow the listing's signup instructions to request beta access. Confirm that the Salesforce org and Claude organization you intend to use are eligible.
3. Choose an internal Salesforce user who can sign in and who owns at least one suitable test account. Confirm that the user can see the account directly in Salesforce.
4. Confirm that the user has access to the Claude organization where the plugin will be rolled out.

Salesforce's guide says portal and external users, including Customer Community Plus users, are not currently supported by MCP servers. If the intended tester is an external user, choose a supported internal user for this test and confirm the external-user requirement with Salesforce.

### 2. Create the external client app

In the Salesforce org you intend to connect:

1. Open **Setup**. In Quick Find, enter **External Client App**, then select **External Client App Manager**.
2. Select **New External Client App** and complete the required basic information.
3. Expand **API (Enable OAuth Settings)** and select **Enable OAuth**.
4. Set the callback URL to:

   ```text
   https://claude.ai/api/mcp/auth_callback
   ```

5. Under **OAuth Scopes**, add **Access Salesforce hosted MCP servers** (`mcp_api`) and **Perform requests at any time** (`refresh_token`, `offline_access`).
6. Under **Security**, select **Issue JSON Web Token (JWT)-based access tokens for named users**. The setup guide directs administrators to deselect other options that do not require Salesforce Support assistance to modify.
7. Review and create the app. Under its **Settings → OAuth Settings → Consumer Key and Secret**, obtain the consumer key and secret for the Claude administrator.

Treat the secret as a credential. Enter it in the intended Claude organization settings; do not paste it into chat, a ticket, or a shared document.

Salesforce says a new external client app can take **up to 30 minutes** to become available. If the settings are correct immediately after creation, allow for that propagation time before treating an initial failure as conclusive. The same [setup guide](https://help.salesforce.com/s/articleView?id=005467563&language=en_US&type=1) documents the settings and timing.

### 3. Activate Headless 360

1. In Salesforce **Setup**, enter **MCP Servers** in Quick Find.
2. Select **MCP Servers** under **API Catalog**.
3. Locate and activate **Headless 360**.
4. Allow activation to complete. Salesforce says this can take **up to two minutes**.

If the Salesforce Servers tab is missing, do not assume that creating a different MCP server will solve it. See the entitlement check in the diagnosis section.

### 4. Connect and roll out in Claude

The [Salesforce admin connection instructions](https://help.salesforce.com/s/articleView?id=platform.connect_claude_to_salesforce_mcp.htm&language=en_US&type=5) describe this organization connector path:

1. In Claude, open **Organization Settings → Connectors** and find **Salesforce - Beta**.
2. Enter the external client app's **Consumer Key** and **Consumer Secret**.
3. Open **Organization Settings → Plugins** and install **Sales Cloud in Claude**.
4. Roll out the plugin to the intended users separately. Salesforce says installing it initially makes it available to the installer personally.
5. Set the Salesforce MCP server's tool restrictions for the intended use. Start with the read access needed for the verification below; review any create or update access separately.

The November 26 setup guide also describes a plugin or custom-connector approach that asks for the **Headless 360 server URL**, client ID, and client secret. Use the URL copied from the activated server in your org when that flow asks for it. The organization connector steps above specify the key and secret and do not instruct you to enter an MCP URL. Follow the fields in the path available to your organization, and do not substitute an SObject server URL for Headless 360.

### 5. Have the user sign in and verify

Ask the intended user to perform these steps in their own Claude account:

1. Open **Customize → Connectors**, find **Salesforce - Beta**, and select **Connect to Claude**.
2. Select **Sign In**, authenticate to the intended Salesforce org with their own credentials, review the OAuth request, and approve it.
3. In Salesforce, confirm the name of an account they own and can access. Use a suitable test record if your data policy requires one.
4. In a Claude conversation, ask:

   ```text
   What accounts do I own?
   ```

5. Check that Claude gives a relevant answer and compare the named account with Salesforce for that user. A connector marked connected is useful evidence, but the data check confirms that a user request reached Salesforce and returned usable context.

Salesforce recommends this question in its [user sign-in instructions](https://help.salesforce.com/s/articleView?id=platform.sign_in_to_salesforce_in_claude.htm&language=en_US&type=5). If the user owns no accounts, an empty answer alone cannot distinguish a working connection from a data issue. Use a known, accessible test record and compare it directly with Salesforce. Do not increase access just to make a response appear.

## How do I diagnose a Salesforce Claude connector that will not connect?
{: #diagnosis}

Identify the failing stage first: app creation, OAuth login, server connection, plugin availability, or a user's data request. Change one relevant setting at a time, then repeat the same user's sign-in or verification.

### Check OAuth settings and app access

For `OAUTH_APPROVAL_ERROR_GENERIC` during Salesforce login, return to **Setup → External Client App Manager**, open the app, and review its OAuth settings. Compare the callback URL and both scope selections with the setup steps above.

Salesforce's troubleshooting guide also says to verify that **PKCE and JWT** are enabled. Its setup guide directs administrators to deselect other options that can be modified without Support assistance, so the published instructions are not fully explicit about how that direction applies to PKCE in every app configuration. If your available settings or defaults make the two directions unclear, confirm the correct configuration with Salesforce Support rather than guessing.

If login completes but authorization fails, check whether the external client app is enabled and whether its policies allow the user's profile or assigned permission set. Also review applicable trusted-IP restrictions. Use the affected user's actual identity for the retry; an administrator's successful login does not establish that the user is authorized.

For a restricted-IP message, Salesforce's troubleshooting guide points to the user's **Login IP Ranges** and the app security option **Enforce Refresh Token IP Allowlist**. Review those settings with your security administrator before changing them. Salesforce documents disabling that app option as a troubleshooting resolution; assess the security effect and follow your org's policy before doing so.

### Check the server and its URL

In **Setup → MCP Servers** under **API Catalog**, confirm that **Headless 360** is active. If it was just activated, allow the documented activation period and reconnect.

If a flow asks for a server URL, copy the URL associated with the activated Headless 360 server. Salesforce documents a mismatched-URL failure when a Salesforce Beta server selection is paired with the URL of SObject All or another server. A server being active does not make its URL interchangeable with Headless 360.

If the **Salesforce Servers** tab is absent, Salesforce identifies missing `MCPService_Permission` as a possible cause. Open a Salesforce Support case and ask Support to check and enable the required backend entitlement. Salesforce's troubleshooting guide directs beta setup cases to the **Sales** product and **Claudeforce** topic.

### Check a failure affecting one user

If others connect but one user gets HTTP 401 with `INVALID_SESSION_ID`, inspect that user's profile in **Setup → Profiles** and look for **Session Security Level Required at Login**. Salesforce documents a known limitation when this requirement is configured at profile level and recommends configuring the session security requirement through a permission set instead.

Coordinate that change with your security administrator. Preserve the intended security requirement, assign the permission set to the affected user, and retest. A 401 can have other causes, so use this workaround when the documented profile setting matches the observed situation.

If the connection works but an expected account is missing, check the user in Salesforce first: account ownership, object and field permissions, and sharing. Compare the record's actual access with the answer in Claude. For a systematic access investigation, see [Why Can This Salesforce User See the Record?](/blog/why-salesforce-user-can-see-record/).

## How do I reproduce the connection safely in a Developer Edition org?
{: #reproduce}

Use an isolated org and test account only if Salesforce confirms that your Developer Edition org and Claude subscription are eligible for this beta. Developer Edition availability appears in the broader setup documentation, but the November 26 sales beta guide specifies Enterprise Edition or higher.

1. Request and confirm beta access for the chosen test org. Confirm that the Claude organization can use the beta.
2. Create an internal test user with only the access needed for a test account. Give that user ownership of a clearly labelled test account and verify access while signed in as that user.
3. Follow the external client app and Headless 360 setup above in the test org. Use its own app credentials and, if requested, its own server URL.
4. Configure the Claude organization connector and make the plugin available to the test user. Set read-oriented tool restrictions for the test.
5. Have the test user complete OAuth, ask what accounts they own, and compare the answer with the test account in Salesforce.
6. To investigate a failure, record the exact stage and message, check the relevant row in the causes table, make one approved correction, and retry.

Do not intentionally weaken a shared org's login, session, or IP policy to force an error. If beta access is unavailable for the test org, the end-to-end test cannot be completed there; confirm eligibility or use an approved eligible test environment.

## How do I prevent Salesforce Claude connector problems?
{: #prevention}

Keep the connector's configuration, rollout, and user-access checks together in an admin runbook. Retest with a representative user after a relevant policy or configuration change.

- Record the target Salesforce org, Claude organization, beta approval, app owner, and server name. Store credentials only in your approved secret-management process.
- Keep the callback and scopes alongside the app's change record so an administrator can compare them during an OAuth failure.
- Roll out to a small set of eligible internal users first. Verify each user's own Salesforce sign-in and a known accessible record.
- Review tool restrictions before enabling record creation or updates. Salesforce warns that Claude may update fields normally controlled by automation, so review permissions and validation rules for the intended workflow.
- Recheck access when users change roles. Salesforce permissions and sharing remain the boundary for the user's record access.

For a separate Apex-based integration approach, see [Call the Claude API from Apex with Named Credentials](/blog/call-claude-api-from-apex/). That pattern addresses an API call from Salesforce; it does not replace the beta connector setup on this page.

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.

## Related errors
{: #related-errors}

These messages point to different stages of the connection. Match the message and stage before changing settings.

- **`OAUTH_APPROVAL_ERROR_GENERIC`**: Salesforce documents incorrect or missing external client app OAuth settings as a cause.
- **`INVALID_SESSION_ID`**: For a user-specific HTTP 401, check the documented profile-level session security limitation as well as the user's authentication context.
- **`McpServerError`**: A redirect containing this parameter has been reported by a user, but it is not established here as a canonical Salesforce error or proof of a specific cause. Check the active server, matching URL, and OAuth setup, and provide the exact message to Support if it persists.

## Official sources
{: #sources}

These Salesforce pages describe the beta requirements and connection flow. Accessed November 29, 2026.

- [Salesforce Sales in Claude beta setup guide](https://help.salesforce.com/s/articleView?id=005467563&language=en_US&type=1), published November 26, 2026: signup, licensing, pricing, external client app, Headless 360, and limitations.
- [Salesforce in Claude beta release note](https://help.salesforce.com/s/articleView?id=release-notes.rn_salesforce_in_claude.htm&language=en_US&type=5): beta rollout and feature context.
- [Set Up Salesforce in Claude](https://help.salesforce.com/s/articleView?id=platform.set_up_salesforce_in_claude.htm&language=en_US&type=5): requirements, callback, permissions, and setup sequence.
- [Connect Claude to the Salesforce MCP Server](https://help.salesforce.com/s/articleView?id=platform.connect_claude_to_salesforce_mcp.htm&language=en_US&type=5): organization connector and plugin installation.
- [Sign In to Salesforce in Claude](https://help.salesforce.com/s/articleView?id=platform.sign_in_to_salesforce_in_claude.htm&language=en_US&type=5): per-user OAuth and verification question.
- [Salesforce in Claude beta troubleshooting guide](https://help.salesforce.com/s/articleView?id=005460096&language=ja&type=1), published November 26, 2026: OAuth, server, entitlement, session, URL, and IP checks. The linked Salesforce page displays the troubleshooting text in English.

## Solution kit
{: #solution-kit}

This solution uses Salesforce and Claude configuration. **No code files or deployment are needed.**

1. Request beta access through the Sales Cloud in Claude listing linked from the Salesforce setup guide.
2. In **Salesforce Setup → External Client App Manager**, create the OAuth app with the documented callback, MCP and refresh-token scopes, and named-user JWT setting.
3. In **Salesforce Setup → MCP Servers** under **API Catalog**, activate **Headless 360**.
4. In **Claude → Organization Settings → Connectors**, configure **Salesforce - Beta** with the app's consumer key and secret.
5. In **Claude → Organization Settings → Plugins**, install **Sales Cloud in Claude**, roll it out to the intended users, and set appropriate server tool restrictions.
6. Have each user open **Claude → Customize → Connectors → Salesforce - Beta**, connect, sign in, and approve OAuth.
7. Ask **“What accounts do I own?”** and compare the response with a known account the user owns and can access in Salesforce.
