---
topic_research:
  source: "research"
  new_market: true
  scores: {"demand": 2, "ai_fit": 3, "gap": 2, "timely": 3}
  evidence:
    - "https://salesforce.stackexchange.com/questions/440061/atlassian-mcp-search-failing-through-agentforce-bot"
    - "https://community.atlassian.com/forums/discussion/3267864/our-mcp-agent-is-failing"
    - "https://www.reddit.com/r/atlassian/comments/1rfj4bt/atlassian_mcp_server_always_just_429s/"
layout: blog-post
sfx_blog: true
featured: false
title: "Fix Atlassian Search in an Agentforce MCP Action"
seo_title: "Atlassian MCP Search Failing in Agentforce? Fix It"
description: "Atlassian MCP search failing in Agentforce? Fix Jira and Confluence searches by checking OAuth scopes, tool registration, access and query filters."
date: 2026-12-19 06:26:00 +0530
last_modified_at: 2026-12-19 06:26:00 +0530
permalink: /blog/agentforce-atlassian-mcp-search-failure/
primary_category: "Salesforce Troubleshooting"
series: "MCP"
categories:
  - salesforce-ai
tags:
  - "Atlassian MCP search failing Agentforce"
  - "Agentforce MCP Registry"
  - "Atlassian Rovo MCP"
  - "Jira JQL"
  - "Confluence CQL"
  - "Salesforce Named Credentials"
  - "MCP authentication"
reading_time: "9 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/agentforce-atlassian-mcp-search-failure.jpg
image_alt: "SFX Salesforce Troubleshooting banner showing the error: Atlassian MCP search returns no Jira or Confluence results when invoked through an Agentforce bot."
proficiency: "Intermediate"
answer: "Atlassian MCP search can fail in Agentforce when the connected identity lacks search scopes, content access or an available search action. Open Plan Tracer and inspect the tool response. For a 401, verify authentication and scopes. For an empty result, test a known Jira issue or Confluence page with the same identity."
faq:
  - q: "Why does general Atlassian search work but Jira ticket search fails in Agentforce?"
    a: "General search and Jira JQL search can use different MCP tools with different scope requirements. Check whether the connected credential exposes searchJiraIssuesUsingJql and includes search:jira:agent-interface."
  - q: "How do I fix MCP Client Errors TypeError with status 401 in Agentforce?"
    a: "Verify the external credential, authentication endpoint and Atlassian OAuth scopes. Renew the authorization or replace an incorrectly scoped service account credential, then sync the registered tools. The TypeError alone does not establish the root cause."
  - q: "Why does Atlassian MCP return an empty responses array?"
    a: "Check the accompanying protocol error before changing the query. An empty responses array accompanied by MethodNotFound indicates a failed invocation. A successful search with zero matches requires separate checks for site selection, permissions, policies and filters."
  - q: "Which OAuth scopes does Atlassian MCP need for Jira and Confluence search?"
    a: "For OAuth client credentials, include read:me and read:account. Add search:jira:agent-interface for Jira and search:confluence:agent-interface for Confluence. Add the corresponding read scopes when the agent also fetches individual items."
  - q: "Can Atlassian policies hide Jira issues that an Agentforce user can see?"
    a: "Yes. Atlassian MCP data security policies can exclude protected Jira work items from JQL results even when the underlying user can open those items directly in Jira."
extra_css:
  - /assets/css/blog.css
toc:
  - id: what-search-failure-means
    label: "What the failure means"
  - id: why-atlassian-search-fails
    label: "Common causes"
  - id: fix-atlassian-search
    label: "Working search examples"
  - id: diagnose-agentforce-mcp
    label: "Step-by-step diagnosis"
  - id: reproduce-search-failure
    label: "Reproduce safely"
  - id: prevent-search-failures
    label: "Prevent failures"
  - id: related-errors
    label: "Related errors"
  - id: official-sources
    label: "Official sources"
  - id: solution-kit
    label: "Solution kit"
---

An Agentforce bot connects to Atlassian MCP but fails to retrieve Jira tickets or Confluence pages that users expect to find.

You have registered the Atlassian server in Agentforce Registry. The agent can answer a general question about Atlassian, yet a request for a specific ticket produces an execution error or an empty answer.

One [Salesforce Stack Exchange report](https://salesforce.stackexchange.com/questions/440061/atlassian-mcp-search-failing-through-agentforce-bot) describes this exact ticket-search failure.

```text
Execution Error: {"error_context":"Hard error during tool call","is_auth_refresh_request":false,"status_codes":[401],"error_message":"MCP Client Errors: TypeError"}
```

**Start in Agentforce Builder → Conversation Preview → Plan Tracer.** Find the search action and inspect its result before changing the connection.

- **401** — Check authentication, OAuth scopes and the connected identity.
- **Successful call with zero matches** — Check the Atlassian site, content permissions, security policies and query.
- **No search action executed** — Check tool registration and subagent configuration.
- **429** — Stop repeated calls and investigate rate limiting.
- **Results returned but the bot says nothing** — Check the action output and response mapping.

## What does an Atlassian MCP search failure in Agentforce mean?
{: #what-search-failure-means}

An Atlassian MCP search failure means Agentforce could not produce a usable search result from the connected Atlassian server. The failure can occur before the search runs, during execution or while Agentforce processes the response.

The reported `401` indicates an authentication-related failure. The accompanying `TypeError` does not prove that Salesforce failed to parse JSON.

The reported incident has no confirmed root cause. Missing OAuth scopes are a reasonable first check.

A separate [Atlassian discussion about Jira search](https://community.atlassian.com/forums/discussion/3267864/our-mcp-agent-is-failing) includes both of these symptoms.

```text
MCP server protocol error: MethodNotFound
```

```json
{
  "responses": []
}
```

The empty array alone cannot establish that Jira found no matching issues. The protocol error shows that the invocation failed.

Salesforce also does not document a universal bot reply for an empty Atlassian search. Inspect the action trace before treating a conversational answer as evidence.

## Why does Atlassian MCP search fail in Agentforce?
{: #why-atlassian-search-fails}

Start with the credential and the actual tool invocation. A successful connection proves that some communication works. Each search tool still requires the correct authorization, inputs and content access.

The following checks appear in diagnostic priority order. Published incident data does not establish their relative frequency.

| Cause | How to confirm | Fix |
|---|---|---|
| Missing OAuth scopes or expired authorization | The trace shows `401`, or the expected tool is absent from discovery. | Renew authorization or issue a correctly scoped credential. |
| Wrong Atlassian site | The traced `cloudId` belongs to another site. | Use the site identifier returned by resource discovery. |
| Insufficient Jira or Confluence access | The connected identity cannot open a known issue or page. | Grant the required app role and content permissions. |
| Missing or outdated MCP action | The tool exists upstream but is missing from the subagent or marked `Out of Sync`. | Sync the registration and add or replace the action. |
| Atlassian policy restriction | The identity has direct access, but MCP excludes the content. | Review app-level Search permissions and content policies. |
| Incorrect JQL, CQL or tool selection | A simple query succeeds while the generated query returns nothing. | Correct the query and action instructions. |
| Unsupported output mapping | The server returns matches, but Agentforce exposes no useful fields. | Check the response schema and simplify the output where possible. |
| Rate limiting | The server or gateway returns `429`. | Reduce repeated calls and respect the retry guidance. |

## How do I fix Atlassian MCP search in Agentforce?
{: #fix-atlassian-search}

Use a search tool that the connected credential actually exposes. Run a query for one known item before restoring the agent's full search instructions.

The native Agentforce MCP integration requires configuration and query changes. An Apex class, HTTP wrapper and Apex test class are unnecessary for this fix.

### Bad pattern — Start with a heavily filtered Jira query

The reported Jira invocation used a query equivalent to the following.

```sql
project = PRM
AND issuetype = Bug
AND resolution IS NOT EMPTY
ORDER BY priority DESC
```

This is valid JQL. It only matches resolved bugs in the selected project.

An unresolved bug or a resolved task will fail the filters. The query also makes a poor diagnostic test because several conditions can independently remove the expected ticket.

### Fixed pattern — Search for one known Jira issue

Choose a ticket that the connected Atlassian identity can access. Replace `PRM-123` with its actual key.

```sql
key = PRM-123
```

Use the registered `searchJiraIssuesUsingJql` action.

The following example shows the tool arguments for a narrow diagnostic request. Replace the site identifier and issue key before use. Check the registered input schema for the current parameter names.

```json
{
  "cloudId": "YOUR_ATLASSIAN_CLOUD_ID",
  "jql": "key = PRM-123",
  "maxResults": 1,
  "fields": [
    "summary",
    "status",
    "priority"
  ]
}
```

Enter these values through the action inputs or test through Conversation Preview. The JSON represents arguments for the tool, not a complete MCP transport request.

Once the known issue appears, widen the query gradually.

```sql
project = PRM
AND issuetype = Bug
ORDER BY priority DESC
```

Restore the resolution condition only when the requirement is to find resolved bugs.

### Fixed pattern — Search for one known Confluence page

Use the registered `searchConfluence` tool for a CQL search. Replace the example space key and title with a page that the connected identity can read.

```sql
type = page
AND space = "ENG"
AND title = "Release Checklist"
```

If the search returns nothing, remove the title condition.

```sql
type = page AND space = "ENG"
```

A successful space-wide search narrows the investigation to the title, page visibility or original query.

### Copy-paste Agentforce instructions

Add the following instructions to the subagent responsible for Atlassian searches. Keep the tool names aligned with the actions available in your registration.

```text
Use getAccessibleAtlassianResources to identify the
Atlassian site available to the connected identity.

Use the cloudId returned for the requested site.
If multiple sites match, ask the user to select one.

For a Jira issue key, use searchJiraIssuesUsingJql
with a JQL condition matching that key.

For a Confluence page search, use searchConfluence
with the requested space and title when available.

Do not add issue type, resolution, status or date
filters unless the user requests them.

Return the matching issue key or page title and
its link when the action supplies a link.

If the action fails, explain that the search could
not be completed. Do not report zero matches.

If the action succeeds with no matching items,
say that no accessible matches were returned.

Do not repeat an unchanged failed search.
```

These instructions cannot grant missing permissions. They help the agent select the correct action and distinguish execution failures from empty results.

## How do I diagnose Atlassian MCP search failures step by step?
{: #diagnose-agentforce-mcp}

Trace one failing request from the agent through the registered MCP action to Atlassian. Keep the identity, site and target item consistent throughout the investigation.

### 1. Confirm which action Agentforce executed

Open **Setup → Agentforce Agents** and open the affected agent in Agentforce Builder.

In **Conversation Preview**, submit a specific request.

```text
Find Jira issue PRM-123 and return its summary.
```

Open **Plan Tracer** and inspect the selected subagent, available actions, executed action, arguments and output.

Record the following details.

- Tool name.
- Atlassian site identifier.
- Generated JQL or CQL.
- HTTP status or MCP protocol error.
- Returned fields and matching records.

If the agent never calls a search tool, investigate action availability before changing Atlassian permissions.

[Salesforce's MCP troubleshooting guide](https://help.salesforce.com/s/articleView?id=ai.agent_mcp_troubleshoot.htm&language=en_US&type=5) recommends Plan Tracer for isolating MCP communication errors.

### 2. Check the Salesforce credential and Atlassian scopes

Open **Setup → Named Credentials**. Inspect the named credential associated with the Atlassian registration and its linked external credential.

Determine whether the connection uses a service account or per-user authorization.

For OAuth client credentials, Atlassian documents the following endpoint.

```text
https://mcp.atlassian.com/v2/mcp
```

Check the credential against the [Atlassian service account documentation](https://support.atlassian.com/atlassian-ai-gateway/docs/authenticate-with-a-service-account/) and [supported tool catalog](https://support.atlassian.com/atlassian-ai-gateway/docs/supported-tools/).

| Required operation | OAuth scope |
|---|---|
| Base identity access | `read:me` |
| Base account access | `read:account` |
| Search Jira | `search:jira:agent-interface` |
| Read Jira issues | `read:jira:agent-interface` |
| Search Confluence | `search:confluence:agent-interface` |
| Read Confluence content | `read:confluence:agent-interface` |

For a service account with missing scopes, follow these steps.

1. Open **Atlassian Administration → Directory → Service accounts**.
2. Select the service account.
3. Open **Credentials → Create credentials**.
4. Select **OAuth 2.0 → Client secret**.
5. Filter the app types to **Rovo MCP**.
6. Select the base scopes and required product scopes.
7. Create the replacement credential.
8. Update the associated Salesforce external credential principal.
9. Verify the new connection before revoking the old credential.

Atlassian does not allow changes to the scopes of an existing service account credential.

For per-user authentication, check **Setup → Permission Sets → [permission set] → External Credential Principal Access**.

The affected user can authorize the connection through **Profile icon → Settings → External Credentials → Allow Access**.

Test with the affected user. An administrator's successful preview cannot establish another user's access.

For more background on Salesforce credential configuration, read [Call the Claude API from Apex with Named Credentials](/blog/call-claude-api-from-apex/).

### 3. Verify the Atlassian site and content permissions

Use `getAccessibleAtlassianResources` to discover the sites available to the connected identity.

Compare the returned `cloudId` with the value used by the search action.

Avoid assuming that an Atlassian hostname is interchangeable with the identifier expected by the registered tool.

For Jira, check the following.

- The service account has a Jira app role on the correct site.
- The identity can browse the target project.
- Issue security allows the identity to view the specific ticket.

For Confluence, verify app access, space permissions and individual page restrictions.

If available, use `getJiraIssue` to fetch the known ticket directly. A successful fetch alongside a failed search helps isolate search-specific scopes, policies or query problems.

### 4. Sync the registered MCP tools

Open **Setup → Agentforce Registry → Go to MCP Server Registration**.

Select the Atlassian registration and open **Tools**.

Confirm that the intended tools appear in the server's current tool list and are allowlisted.

- `getAccessibleAtlassianResources`
- `searchJiraIssuesUsingJql`
- `searchConfluence`

Edit the registered tools and sync changed definitions. Save the registration.

Return to Agentforce Builder. Open the relevant subagent and add the required action from the available assets.

Replace obsolete action references when an upstream tool has changed or disappeared.

Salesforce documents this process in [Resolve Out-of-Sync MCP Server Issues](https://help.salesforce.com/s/articleView?id=ai.agent_mcp_registration_manage_update.htm&language=en_US&type=5).

For a `MethodNotFound` response, compare the exact advertised tool name and server endpoint with the failing invocation. A protocol mismatch remains possible even when authentication succeeds.

### 5. Check Atlassian MCP security policies

Open **Atlassian Administration → Connectors → Atlassian MCP server → Permissions**.

Review **Search** for Jira and Confluence separately. Use **Edit details** to inspect app-specific settings.

Then ask the Atlassian organisation administrator to review applicable data security policies for the affected content.

Atlassian explicitly documents that protected Jira work items can disappear from MCP searches, including JQL searches. A direct request for a protected item can also return a permission or missing-item response.

This explains why a user can open a ticket in Jira while an agent cannot retrieve it.

Review [Atlassian MCP permissions](https://support.atlassian.com/security-and-access-policies/docs/configure-atlassian-mcp-server-permissions/) and [content-level MCP access controls](https://support.atlassian.com/security-and-access-policies/docs/prevent-atlassian-mcp-server-access/).

Keep intentional restrictions in place. Request a policy change only when the business requirement permits the agent to access that content.

### 6. Check the action output when Atlassian returns matches

Open **Setup → Agentforce Registry → [Atlassian server] → Tools** and inspect the search tool's output schema.

Compare the schema with the values exposed in the action trace.

Salesforce documents limitations around deeply nested objects, arrays and dynamic response properties. Agentforce Builder has stronger support for primitive values and shallow fields.

If you control an intermediary MCP server, expose important values such as issue key, summary and URL as simple fields.

For an Atlassian-managed tool, use the available output fields. If Salesforce cannot resolve the response schema, preserve a redacted example for the support case.

Read [MCP Tool Response Schemas and Agent Design](https://help.salesforce.com/s/articleView?id=ai.agent_mcp_tool_action_design.htm&language=en_US&type=5).

### 7. Separate rate limiting from empty search results

A `429` response means the request was rate limited. Changing JQL will rarely resolve a quota problem by itself.

Multiple users have [reported Atlassian MCP 429 failures](https://www.reddit.com/r/atlassian/comments/1rfj4bt/atlassian_mcp_server_always_just_429s/), including cases where an identity lookup continued to work.

Check whether the response originates from Atlassian or an intermediate gateway.

Respect `Retry-After` when supplied. Stop automatic repetition of unchanged requests. Review concurrent agent sessions and repeated tool calls within a single conversation.

A universal Atlassian MCP request quota could not be confirmed for every authentication method and plan.

For retry design considerations, read [Why Salesforce Integration Retries Create Duplicate Records](/blog/salesforce-integration-retries-idempotency/).

## How do I reproduce an Atlassian MCP search failure safely in Developer Edition?
{: #reproduce-search-failure}

Use a Developer Edition org with the required Agentforce capabilities and a separate Atlassian test site. Create synthetic content so the investigation cannot expose production tickets or documents.

Salesforce lists Developer Edition among the supported editions for MCP registration management. Required licenses vary by agent type.

1. Create a test Jira project and a Confluence test space.
2. Create a sample issue and a page with a unique title.
3. Grant a dedicated test identity access to both items.
4. Register the Atlassian MCP server in Agentforce Registry.
5. Add the search actions to a test subagent.
6. Run the known-issue and known-page searches.
7. Save the successful trace as a baseline.

Next, test each condition independently.

| Test | Expected observation |
|---|---|
| Search for a nonexistent issue key | A successful search can return zero matches. |
| Add an incompatible resolution filter | The known issue disappears from the results. |
| Remove the search action from the test subagent | The intended action is unavailable to that subagent. |
| Use a separate credential without Jira search scope | Jira search can disappear from tool discovery. |
| Restrict the test page for the connected identity | The agent cannot retrieve the restricted content. |

Restore each setting before starting the next experiment.

Avoid generating deliberate rate-limit failures against a shared Atlassian tenant. Use existing traces to investigate `429` responses.

## How do I prevent Atlassian MCP search failures in Agentforce?
{: #prevent-search-failures}

Maintain a small set of known Jira and Confluence searches. Run them whenever credentials, tool schemas, permissions or agent instructions change.

Include these checks in the release process.

- Verify the connected identity and expected site.
- Confirm that required tools remain available after synchronization.
- Search for an accessible issue and an accessible page.
- Verify that restricted content stays hidden.
- Confirm that an empty search produces an accurate answer.
- Confirm that an authentication failure produces a failure message.
- Review action traces for unnecessary repeated searches.

Keep OAuth tokens, client secrets and confidential issue descriptions out of troubleshooting screenshots.

Record the tool name, timestamp, status code and a redacted request instead.

Need this fixed in your org? [SFX can build it](/services/) with a written scope and fixed quote.

## Related errors
{: #related-errors}

Related MCP errors point to different stages of the connection. Use the exact status or protocol message to select the next check.

- **`Out of Sync`** — Review changed server tools and replace obsolete Agentforce action references.
- **`MethodNotFound`** — Verify the server endpoint, advertised tools and requested method.
- **`401 Unauthorized`** — Check credential validity, authorization and required scopes.
- **`429 Too Many Requests`** — Investigate quotas and repeated calls before retrying.
- **`MCP Client Errors: TypeError`** — Inspect the accompanying status code and response. The JavaScript error name alone provides insufficient evidence.

## Official sources
{: #official-sources}

Salesforce documents Agentforce registration, authentication and response handling. Atlassian documents the available tools, OAuth scopes and content restrictions.

Documentation reviewed on 19 December 2026.

| Official documentation | What to verify |
|---|---|
| [Salesforce — MCP for Agentforce Troubleshooting](https://help.salesforce.com/s/articleView?id=ai.agent_mcp_troubleshoot.htm&language=en_US&type=5) | Plan Tracer and MCP execution diagnostics |
| [Salesforce — Register a Third-Party MCP Server](https://help.salesforce.com/s/articleView?id=ai.agent_mcp_connect_register.htm&language=en_US&type=5) | Registry setup, tool access and per-user authentication |
| [Salesforce — Resolve Out-of-Sync MCP Server Issues](https://help.salesforce.com/s/articleView?id=ai.agent_mcp_registration_manage_update.htm&language=en_US&type=5) | Tool synchronization and action replacement |
| [Salesforce — MCP Tool Response Schemas](https://help.salesforce.com/s/articleView?id=ai.agent_mcp_tool_action_design.htm&language=en_US&type=5) | Lightning types and output mapping |
| [Atlassian — Authenticate with a service account](https://support.atlassian.com/atlassian-ai-gateway/docs/authenticate-with-a-service-account/) | Client credentials, required scopes and endpoint |
| [Atlassian — Supported tools](https://support.atlassian.com/atlassian-ai-gateway/docs/supported-tools/) | Jira and Confluence search actions |
| [Atlassian — Configure MCP server permissions](https://support.atlassian.com/security-and-access-policies/docs/configure-atlassian-mcp-server-permissions/) | App-specific Search permissions |
| [Atlassian — Prevent MCP server access](https://support.atlassian.com/security-and-access-policies/docs/prevent-atlassian-mcp-server-access/) | Content exclusions and Jira search filtering |

## Solution kit
{: #solution-kit}

The native Atlassian MCP search fix requires configuration changes. No Apex deployment, Salesforce DX source files or Apex test commands are needed.

Apply the following changes in a test environment first.

| Location | Required action |
|---|---|
| Atlassian Administration → Directory → Service accounts | Verify app roles and credential scopes. |
| Setup → Named Credentials → External Credentials | Update the relevant principal and authentication configuration. |
| Setup → Permission Sets → External Credential Principal Access | Confirm that the required Salesforce identity can use the principal. |
| Setup → Agentforce Registry → Go to MCP Server Registration → Tools | Allowlist the required search tools and sync changed definitions. |
| Agentforce Builder → Relevant subagent | Add the search actions and apply the search instructions. |
| Atlassian Administration → Connectors → Atlassian MCP server → Permissions | Confirm authorised Search access for each product. |
| Agentforce Builder → Conversation Preview → Plan Tracer | Verify the tool, site identifier, query, response and final answer. |

**Acceptance criteria:** The agent retrieves a known Jira issue and a known Confluence page under the intended identity. Restricted content remains inaccessible. A genuine empty search produces an accurate answer, and a failed tool call produces an explicit failure message.

The query examples and configuration procedure follow the documented interfaces. They have not been executed against a live Salesforce and Atlassian tenant.
