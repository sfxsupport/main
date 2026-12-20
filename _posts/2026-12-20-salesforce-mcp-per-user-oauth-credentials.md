---
topic_research:
  source: "research"
  new_market: true
  scores: {"demand": 2, "ai_fit": 3, "gap": 2, "timely": 3}
  evidence:
    - "https://help.salesforce.com/s/articleView?id=release-notes.rn_einstein.htm&language=en_US&type=5"
    - "https://www.salesforce.com/blog/connect-agentforce-external-mcp-servers/"
layout: blog-post
sfx_blog: true
featured: false
title: "Use Per-User OAuth for Agentforce MCP Tools"
seo_title: "Agentforce MCP Shared Identity: Fix With Per-User OAuth"
description: "Agentforce MCP tools use one shared service identity for every user. Configure per-user OAuth credentials, grant access and verify each user's identity."
date: 2026-12-20 06:20:00 +0530
last_modified_at: 2026-12-20 06:20:00 +0530
permalink: /blog/salesforce-mcp-per-user-oauth-credentials/
primary_category: "Salesforce Troubleshooting"
series: "MCP"
categories:
  - salesforce-ai
tags:
  - salesforce mcp connector
  - agentforce mcp
  - per-user oauth
  - external credentials
  - named credentials
  - agentforce registry
  - mcp authentication
reading_time: "9 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/salesforce-mcp-per-user-oauth-credentials.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: Every Agentforce user invokes an external MCP server through one shared service identity instead of their own OAuth identity."
proficiency: "Intermediate"
answer: "Agentforce MCP tools use one shared identity when the server registration uses client credentials or a shared Named Principal. Register the server with Use External Credential, configure OAuth 2.0 Browser Flow with a Per User Principal, grant principal access, and have each Salesforce user authorize their own external account."
faq:
  - q: "How do I make Agentforce MCP tools run as the current Salesforce user?"
    a: "Use an Agentforce Employee agent with a Salesforce-authenticated user. Configure the MCP registration with Use External Credential and an OAuth 2.0 Browser Flow external credential that has a Per User Principal. Each user must authorize their own external account."
  - q: "Can I change an existing Agentforce MCP registration from client credentials to per-user OAuth?"
    a: "Salesforce locks the authentication method after registration. Create a new registration with Use External Credential, allowlist the required tools and replace the old actions in the agent."
  - q: "Does OAuth 2.0 automatically give every Agentforce user a separate token?"
    a: "No. OAuth client credentials support a shared service identity. OAuth Browser Flow also supports a shared Named Principal. Select Per User Principal for individual authorization."
  - q: "Why does Agentforce show Configured when users still need to sign in?"
    a: "Configured indicates that the selected credential meets the registration authentication requirement. Each user still needs permission to use the principal and must authorize their own external account."
  - q: "What if my external MCP server supports only client credentials?"
    a: "Ask the provider whether it supports the authorization code grant for delegated user access. If it only supports client credentials, use a tightly scoped service account or change the external authentication design."
extra_css:
  - /assets/css/blog.css
toc:
  - id: what-shared-identity-means
    label: "What shared identity means"
  - id: why-agentforce-shares-identity
    label: "Common causes"
  - id: configure-per-user-oauth
    label: "Working configuration"
  - id: diagnose-mcp-authentication
    label: "Step-by-step diagnosis"
  - id: reproduce-in-developer-edition
    label: "Reproduce safely"
  - id: prevent-shared-access
    label: "Prevent shared access"
  - id: related-errors
    label: "Related errors"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

Every Agentforce user invokes an external MCP server through the same service account, even when users sign in to Salesforce separately.

Your Agentforce action succeeds. Two employees search for different documents, but the external audit log attributes both searches to the integration account. You may discover the problem when someone retrieves a document they cannot open directly in the external application.

## What does a shared identity mean for Agentforce MCP tools?
{: #what-shared-identity-means}

A shared identity means the external system authenticates Agentforce requests as one account. The external system applies that account's permissions to each request.

This is a configuration issue. Salesforce does not document a specific error message for successful MCP calls under a shared identity.

There are two separate identity decisions.

- **Salesforce authentication** establishes who is using the Employee agent.
- **External OAuth authentication** establishes whose permissions the external MCP server receives.

A Salesforce login alone cannot establish that the employee owns a particular Google Drive, Atlassian or Snowflake account.

With per-user OAuth, each employee authorizes their external account. Salesforce stores separate credentials for each user. The external application then applies its own access controls.

Salesforce began rolling out generally available per-user authentication for external MCP servers in Winter '27, starting the **week of October 5, 2026**. The feature covers Lightning Experience in Enterprise, Performance, Unlimited and Developer editions. [Salesforce Winter '27 release notes](https://help.salesforce.com/s/articleView?id=release-notes.rn_agentforce_mcp_per_user_auth.htm&language=en_US&release=264&type=5).

This guide covers the Salesforce MCP connector direction where Agentforce calls an external server. Connecting an external AI client to a Salesforce-hosted MCP server follows a different authentication process.

## Why does Agentforce use the same MCP service account for every user?
{: #why-agentforce-shares-identity}

Check the active MCP server registration first. Client credentials deliberately authenticate an application using a shared identity.

The following checks are ordered by diagnostic priority. Salesforce does not publish frequency data for these causes.

| Cause | How to confirm | Fix |
|---|---|---|
| Registration uses client credentials | Open the server in Agentforce Registry and inspect its authentication method. | Create a registration using **Use External Credential**. |
| External credential uses a Named Principal | Inspect **Principals → Identity Type** on the external credential. | Create a **Per User Principal** with OAuth Browser Flow. |
| Users have access to competing principals | Compare effective principal grants and sequence numbers. | Give the MCP connection a dedicated per-user credential. |
| Agent still invokes the original action | Compare the action's server name with the new registration. | Replace the shared connection's action in the agent. |
| Agent or session is ineligible | Check the agent type and whether Salesforce authenticated the employee at runtime. | Use a supported Employee agent session. |
| Individual authorization is incomplete | Check principal access and the user's External Credentials page. | Assign access and complete OAuth consent. |
| External provider supports only application authentication | Check the provider's supported OAuth grants. | Enable delegated authorization or retain a restricted service account. |

Missing consent can block a call or trigger authorization. Salesforce does not document automatic fallback to a shared service token when individual consent is missing.

## How do I configure per-user OAuth for Agentforce MCP tools?
{: #configure-per-user-oauth}

Create an OAuth 2.0 external credential with Browser Flow and a Per User Principal. Select that credential when registering the external MCP server.

This fix uses native Salesforce configuration. No Apex class, Flow wrapper or custom token storage is required.

### Incorrect configuration for individual access

The following configuration describes a shared connection. The values are a reference for comparing Setup fields.

```text
Agent type: Agentforce Employee
Server authentication: OAuth 2.0
OAuth grant: client_credentials
External identity: Shared service account

Employee A -> Service account
Employee B -> Service account
```

A second configuration also produces shared access.

```text
Server authentication: Use External Credential
Authentication protocol: OAuth 2.0
Authentication flow: Browser Flow
Identity type: Named Principal

Employee A -> Administrator-authorized account
Employee B -> Administrator-authorized account
```

Browser Flow alone does not establish individual identities.

### Correct configuration for individual access

Use these settings when the external provider supports delegated OAuth authorization.

```text
Agent type: Agentforce Employee
Runtime user: Salesforce-authenticated employee

Agentforce Registry
  Authentication method: Use External Credential

External Credential
  Label: MCP Employee OAuth
  Name: MCP_Employee_OAuth
  Authentication Protocol: OAuth 2.0
  Authentication Flow Type: Browser Flow
  Authentication Provider: Your OAuth provider
  Scope: Provider-required delegated scopes

Principal
  Parameter Name: EmployeeAccess
  Sequence Number: 1
  Identity Type: Per User Principal

Permission Set
  External Credential Principal Access:
    MCP_Employee_OAuth - EmployeeAccess

Employee A -> External account A
Employee B -> External account B
```

The credential and principal names are examples. The sequence number is an example for a dedicated credential with one principal.

Use your provider's actual authorization configuration and scopes. Salesforce cannot supply a universal client ID, callback registration or scope list for every MCP server.

### Step 1. Confirm that the provider supports user authorization

Review the authorization server's OAuth discovery metadata. Look for `authorization_code` in the supported grant types.

For example, a provider supporting both authentication models might advertise the following.

```json
{
  "grant_types_supported": [
    "authorization_code",
    "client_credentials"
  ]
}
```

This is an illustrative metadata fragment. Use the provider's published discovery URL and documentation.

If the provider only offers `client_credentials`, changing the Salesforce principal type cannot create delegated user access.

Each employee also needs an account in the external system.

### Step 2. Create the external credential

1. Open **Setup → Named Credentials**.
2. Select **External Credentials**.
3. Click **New**.
4. Enter a label and name.
5. Set **Authentication Protocol** to **OAuth 2.0**.
6. Set **Authentication Flow Type** to **Browser Flow**.
7. Select the authentication provider configured for the external service.
8. Enter the delegated scopes required by the provider.
9. Save the credential.

If the authentication provider does not exist, configure the OAuth application with the external provider first. Register the callback URL supplied by Salesforce in the provider's application configuration.

The exact provider fields depend on the external service.

### Step 3. Create the Per User Principal

Open the external credential and find **Principals**.

1. Click **New**.
2. Enter a parameter name such as `EmployeeAccess`.
3. Enter the sequence number.
4. Select **Per User Principal** under **Identity Type**.
5. Save.

Salesforce locks the identity type of an existing principal. Create a replacement principal or a dedicated external credential when migrating a shared connection. [Salesforce OAuth Browser Flow configuration](https://help.salesforce.com/s/articleView?id=xcloud.nc_create_edit_oath_browser_ext_cred.htm&language=en_US&type=5).

### Step 4. Grant access to the principal

Open **Setup → Permission Sets → your permission set → External Credential Principal Access**.

1. Click **Edit**.
2. Enable the new external credential principal.
3. Save.
4. Open **Manage Assignments**.
5. Assign the permission set to the employees who need the tool.

Include the administrator performing registration if that administrator needs to authenticate the credential.

The permission set allows someone to use the principal. OAuth consent connects that person to an external account.

### Step 5. Register the MCP server

1. Open **Setup → Agentforce Registry**.
2. Click **New**.
3. Enter a distinct server name, description and MCP endpoint URL.
4. Select **Use External Credential**.
5. Select the per-user external credential.
6. Refresh the credential list if you created the credential in another tab.

Check **Authentication Status** before proceeding.

| Status | What to do |
|---|---|
| **Configure** | Complete the missing credential configuration and refresh. |
| **Authenticate** | Sign in to the provider, authorize access and refresh. |
| **Configured** | Continue with registration. |

Click **Create and Continue**. Salesforce sends a ping to validate the connection.

Select the required tools and click **Allow and Continue**. Use **Manage User Assignments** to assign the applicable permission set. Save the registration.

A successful ping confirms connectivity. You still need to test the identity used during an employee's actual tool call.

### Step 6. Replace the shared MCP actions

Open **Setup → Agentforce Assets → Actions**.

Salesforce identifies MCP tool actions using the tool name followed by the server name. Find the action associated with the new registration.

In Agentforce Builder, open the Employee agent and its relevant subagent. Remove the old shared action and add the corresponding action from the new registration.

Save and activate the updated agent version through your normal release process.

Avoid leaving both versions of the same tool available to the agent. An invocation of the original action will continue to use its original authentication configuration.

### Step 7. Complete OAuth consent for each user

Each employee can authorize access when first prompted during a tool invocation.

Employees can also authorize in advance.

1. Click the Salesforce profile icon.
2. Select **Settings → My Personal Information → External Credentials**.
3. Find the external credential for the MCP server.
4. Click **Allow Access**.
5. Choose their own external account.
6. Select **Continue** and then **Confirm**.

In Agentforce Builder preview, Salesforce instructs users to acknowledge completed authorization in the conversation. Typing `Done` is one supported example.

[Salesforce MCP registration and user authorization guide](https://help.salesforce.com/s/articleView?id=ai.agent_mcp_connect_register.htm&language=en_US&type=5).

## How do I diagnose an Agentforce MCP connection that still uses a shared identity?
{: #diagnose-mcp-authentication}

Trace the action from the active agent to its registered server, external credential and effective principal. Then compare the external account IDs recorded for two separate employees.

### Check 1. Inspect the active registration

Open **Setup → Agentforce Registry → server name → Edit**.

Inspect the authentication method. Salesforce allows changes to certain OAuth settings, but the authentication method is locked after creation.

If the registration uses client credentials, create a replacement registration. Rotating the client secret will preserve the shared authentication model.

[Salesforce MCP registration edit restrictions](https://help.salesforce.com/s/articleView?id=ai.agent_mcp_registration_manage_edit.htm&language=en_US&type=5).

### Check 2. Inspect the credential behind the action

Open **Setup → Named Credentials**. Find the Named Credential associated with the MCP connection and inspect its linked External Credential.

Confirm the following values.

- Authentication protocol is OAuth 2.0.
- Authentication flow is Browser Flow.
- Principal identity type is Per User Principal.
- The selected authentication provider belongs to the intended external environment.

A Named Credential identifies the connection endpoint and related authentication configuration. A Named Principal defines shared authentication. The similar names can lead to configuration mistakes.

### Check 3. Investigate competing principal grants

Open **Setup → Permission Sets → permission set → External Credential Principal Access** for each permission set assigned to the affected employee.

Check whether the employee can use both shared and individual principals.

Salesforce documents that lower sequence numbers take priority when more than one external credential principal applies to a user.

Salesforce does not explicitly document how every mixed-principal configuration behaves during native MCP execution. A dedicated external credential containing only the intended per-user principal removes that ambiguity.

### Check 4. Verify the agent and logged-in user

Confirm the agent is an **Agentforce Employee agent**. Test from an authenticated employee session.

The Salesforce registration guide restricts this external credential authentication option to Employee agents and requires Salesforce-authenticated runtime users.

An administrator's successful Builder preview cannot establish which identity another employee will use.

### Check 5. Reauthorize the correct external account

Ask the affected employee to open **Settings → My Personal Information → External Credentials**.

If the employee previously selected the integration account during consent, use **Revoke Access** for that credential. Then select **Allow Access** and authorize the employee's own account.

Use separate browser profiles when testing. An existing provider session can cause two testers to choose the same external account.

If the MCP server receives distinct authenticated users but a downstream application still records the service account, inspect the server's downstream authentication implementation. The server may use its own application credentials when calling that application.

## How do I reproduce shared MCP authentication safely in a Developer Edition org?
{: #reproduce-in-developer-edition}

Use two Salesforce users, two external test accounts and one read-only MCP tool. Give the external accounts different permissions so you can verify both identity and data access.

Developer Edition is listed as supported. Required Agentforce access and add-on licences depend on the agent type. [Salesforce registration requirements](https://help.salesforce.com/s/articleView?id=ai.agent_mcp_connect_register.htm&language=en_US&type=5).

### Prepare the test

Create two synthetic documents in a non-production external workspace.

| Test resource | External account A | External account B | Test service account |
|---|---|---|---|
| Test Document A | Allowed | Denied | Allowed |
| Test Document B | Denied | Allowed | Allowed |

Use a server that supports both OAuth grant types if you want to reproduce both configurations.

1. Register the test server using client credentials.
2. Allowlist a read-only search or retrieval tool.
3. Add the action to a test Employee agent.
4. Sign in as Salesforce user A and request Test Document A.
5. Repeat the request as Salesforce user B in a separate session.
6. Compare the authenticated account IDs in the external audit logs.
7. Replace the action with the per-user registration.
8. Complete separate OAuth consent for both employees.
9. Repeat the requests for both documents.

### Verify the result

| Test | Expected observation |
|---|---|
| Shared connection, user A | External log identifies the service account. |
| Shared connection, user B | External log identifies the same service account. |
| Per-user connection, user A | External log identifies account A. Only Document A is accessible. |
| Per-user connection, user B | External log identifies account B. Only Document B is accessible. |
| User B revokes consent | A subsequent call requires authorization or fails without authorized access. |

Verify the authenticated **user account ID**, not just the OAuth client ID. Two legitimate user tokens can belong to the same OAuth application.

Record the request time, tool name, authenticated account ID and access outcome. Never copy bearer tokens or client secrets into troubleshooting logs.

These are expected test results for a correctly configured provider. No live Salesforce org execution is claimed.

## How do I prevent Agentforce MCP tools from sharing credentials accidentally?
{: #prevent-shared-access}

Use separate external credentials for employee-delegated access and service-account access. Verify the external identity whenever you change an agent action or its connection.

- Give registrations distinctive names such as `Documents_Employee` and `Documents_Service`.
- Allowlist only the tools required by the agent's subagent.
- Review principal access when assigning permission sets.
- Test with employees who have different external permissions.
- Include consent revocation and reauthorization in regression testing.
- Review downstream audit logs after activating a new agent version.

A service account remains appropriate when every request should have the same restricted access. For example, an agent searching an approved internal knowledge collection may need one deliberately limited account.

For tools that search employee-specific documents or update records on someone's behalf, per-user OAuth provides a clearer audit trail.

If identity verification succeeds but search results remain incorrect, check the tool-specific behaviour in [Fix Atlassian Search in an Agentforce MCP Action](/blog/agentforce-atlassian-mcp-search-failure/).

For Salesforce record visibility issues, use [Why Can This Salesforce User See the Record?](/blog/why-salesforce-user-can-see-record/) to investigate Salesforce permissions separately.

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.

## Related errors
{: #related-errors}

Authentication failures and MCP tool retrieval failures can occur during migration. None of these errors independently proves that Agentforce used a shared identity.

- **`401 Unauthorized`** — Check the provider's authentication response, token validity and required authorization.
- **`INVOCABLE_ACTION_RESULT_EXTERNAL_AUTH_FAILED`** — Check whether the external system rejected the stored credentials. Reauthorize the affected account.
- **`BASE_AGENT_RUNTIME_MCP_PRIMITIVES_RETRIEVAL_FAILURE`** — Investigate MCP resource or tool retrieval. Check server availability and authentication before changing principal access.

Salesforce documents the Agentforce error identifiers in its [Agent Management Errors reference](https://developer.salesforce.com/docs/ai/agentforce/guide/error-ref-agent-enablement-core.html).

## Official sources
{: #official-sources}

Salesforce documents the release timing, supported authentication model, registration restrictions and individual consent process in the following references.

- [Authenticate to External MCP Servers with Per-User Credentials](https://help.salesforce.com/s/articleView?id=release-notes.rn_agentforce_mcp_per_user_auth.htm&language=en_US&release=264&type=5) — Winter '27 release notes, rolling availability beginning the week of October 5, 2026.
- [Connect Agentforce and Slackbot to External MCP Servers](https://www.salesforce.com/blog/connect-agentforce-external-mcp-servers/) — Salesforce, July 28, 2026. Covers OAuth discovery, identity resolution and service-account alternatives.
- [Register a Third-Party MCP Server in Agentforce Registry](https://help.salesforce.com/s/articleView?id=ai.agent_mcp_connect_register.htm&language=en_US&type=5) — Salesforce Help, reviewed December 20, 2026. Covers registration, tool access and user consent.
- [Edit MCP Server Details](https://help.salesforce.com/s/articleView?id=ai.agent_mcp_registration_manage_edit.htm&language=en_US&type=5) — Salesforce Help, reviewed December 20, 2026. Lists editable and locked registration settings.
- [Create or Edit an OAuth External Credential with the Browser Flow](https://help.salesforce.com/s/articleView?id=xcloud.nc_create_edit_oath_browser_ext_cred.htm&language=en_US&type=5) — Salesforce Help, reviewed December 20, 2026. Explains principal identity types and selection priority.
- [Agent Management Errors](https://developer.salesforce.com/docs/ai/agentforce/guide/error-ref-agent-enablement-core.html) — Salesforce Developers, reviewed December 20, 2026. Documents external authentication and MCP retrieval errors.

## Solution kit
{: #solution-kit}

The native Agentforce per-user OAuth fix is configuration only. **No Apex files, SFDX deployment or Apex test commands are needed.**

Complete these steps in the target org.

1. **External provider** — Confirm authorization code support and configure the OAuth application.
2. **Setup → Named Credentials → External Credentials → New** — Select OAuth 2.0 and Browser Flow.
3. **External Credential → Principals → New** — Select Per User Principal.
4. **Setup → Permission Sets → External Credential Principal Access** — Enable the principal and assign the permission set.
5. **Setup → Agentforce Registry → New** — Select Use External Credential and the new credential.
6. **Agentforce Registry → Create and Continue** — Validate connectivity, allowlist the required tools and assign access.
7. **Setup → Agentforce Assets → Actions** — Confirm the replacement actions exist.
8. **Agentforce Builder → Employee agent → relevant subagent** — Replace the shared actions and activate the updated version.
9. **Personal Settings → External Credentials → Allow Access** — Have each employee authorize their own account.
10. **External audit logs** — Confirm two employees produce two distinct authenticated account IDs and receive the expected access results.

The fix is complete when the external system identifies each employee correctly and enforces that employee's permissions.
