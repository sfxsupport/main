---
layout: news-post
sfx_blog: false
sfx_news: true
featured: false
title: "Anthropic Warns of Missing or Damaged Files in Claude Code"
seo_title: "Anthropic Warns of Missing or Damaged Files in Claude Code"
description: "Anthropic says some Claude Code cloud files may be missing or damaged, so check your Apex changes and tests before you merge."
date: 2026-12-28 08:03:00 +0530
last_modified_at: 2026-12-28 08:03:00 +0530
permalink: /news/claude-code-missing-damaged-files/
primary_category: "AI News"
series: "SFX AI Daily"
tags:
  - ai news
  - Anthropic
  - Claude Code
  - Claude Cowork
  - Salesforce Apex
reading_time: "3 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/claude-code-missing-damaged-files.jpg
image_alt: "SFX AI Daily banner, 28 December 2026: What it means for teams building on Salesforce"
today:
  - "**Claude Code**: A 50-minute incident could affect files you edited hours later."
  - "**Salesforce**: What happens when eight coding agents all want to fix the same bug?"
  - "**Claude API**: Finishing a long response could put an unexpected charge on your bill."
ai_question: "Would you let a developer merge AI-generated Apex without an independent check of the changed files?"
answer: "On December 27, 2026, Anthropic warned that some Claude Code on the web and Claude Cowork sessions could contain missing or damaged files. Salesforce developers should check work from 10:40 to 11:30 UTC, preserve affected sessions and verify Apex and metadata changes against Git before deploying."
faq:
  - q: "Which Claude Code sessions could have missing files?"
    a: "Anthropic recommends checking cloud sessions, chats and project threads used between 10:40 and 11:30 UTC on December 27, 2026. The incident affected Claude Code on the web and Claude Cowork."
  - q: "Should I delete a damaged Claude Code session?"
    a: "No. Anthropic advises keeping the old session without deleting or archiving it. Continue working in a new session if files appear missing or damaged."
  - q: "Did the Claude Code incident affect Salesforce production data?"
    a: "Anthropic's incident report describes cloud session files. It reports no damage to Salesforce orgs or production records. Check any deployment that used files from an affected session."
extra_css:
  - /assets/css/news.css
ai_takes:
  - model: "Claude (Anthropic)"
    key: claude
    stance: "No"
    verdict: "A green test run only grades the tests still there, so someone else must read the diff."
    missed: "It's our own product, and the trap is trusting a reopened session: ask a reviewer to check for what's absent, not only what looks wrong."
  - model: "ChatGPT (OpenAI)"
    key: chatgpt
    stance: "No"
    verdict: "I wouldn\u2019t let Claude sign off on its own Apex."
    missed: "The test could survive but lose the line that checks whether the Case stayed closed."
---

Claude can write your Apex fix and its tests while you finish your chai. But what if the fix makes it into Git and the new test never does?

## The story

On December 27, an upstream cloud provider issue left some Claude Code on the web and Claude Cowork sessions unresponsive. Anthropic marked the incident resolved at 13:14 UTC.

The company wants you to check sessions, chats and project threads used between **10:40 and 11:30 UTC**. That's **4:10 to 5:00 pm IST** on December 27. Some cloud files may be missing or damaged.

Here's the catch. Anthropic says affected sessions could also have problems with files written **after the incident window**. Getting back into your session doesn't settle the question.

Imagine you asked Claude to stop an Apex trigger from reopening closed Cases. It updated the trigger and added a test for closed Cases. If that new test disappears, every remaining test could still pass.

<!-- ai-panel -->

## Do this

1. **Find the affected sessions.** Check the December 27 window and list the changes you requested. Include work you continued in those sessions later.
2. **Compare the files with Git.** Open the Changes card and click the line counts. Anthropic's [review guide](https://code.claude.com/docs/en/claude-code-on-the-web) says edits after the last push can be absent from this view. Check the actual files too.
3. **Keep the old session.** If anything looks wrong, don't delete or archive it. Start a new session from a trusted copy. Restore missing work and run the relevant Apex tests in a sandbox.

**Our read:** Hold any deployment from an affected session until someone checks the original request against the files going out. A passing test suite can't tell you which tests went missing.

## Quick hits

**Salesforce cut coding agent token use by 33–45%.** On December 22, Salesforce reported that assigning each task to one agent and agreeing when to stop saved roughly 33–45% of tokens, with similar success rates. Try giving one agent the Apex implementation and another the tests. Give each file a clear owner.

**Anthropic lets Claude pick up unfinished API responses.** On December 22, Anthropic launched Resumable Messages in beta. Your Apex integration can continue a long response, but [earlier output counts as billable input](https://platform.claude.com/docs/en/build-with-claude/resumption-pricing) when Claude resumes. Cap the number of follow-up requests before enabling this for lengthy Case histories.

## Sources

- [Anthropic: Some Claude Code on the web and Claude Cowork sessions unresponsive](https://status.claude.com/incidents/vvbkfxvwkx5m), December 27, 2026
- [Salesforce: More Agents, Better Results? What Makes AI Agent Teams Effective](https://www.salesforce.com/blog/agent-swarm/), December 22, 2026
- [Anthropic: Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview#december-22-2026), December 22, 2026
