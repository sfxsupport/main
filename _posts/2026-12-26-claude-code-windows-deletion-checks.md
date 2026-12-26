---
layout: news-post
sfx_blog: false
sfx_news: true
featured: false
title: "Claude Code Checks Git Bash Wildcard Deletes on Windows"
seo_title: "Claude Code Checks Git Bash Wildcard Deletes on Windows"
description: "Anthropic updated Claude Code’s Windows auto mode. Here’s how Salesforce developers can keep project cleanup from wiping out local Flow files."
date: 2026-12-26 14:32:00 +0530
last_modified_at: 2026-12-26 14:32:00 +0530
permalink: /news/claude-code-windows-deletion-checks/
primary_category: "AI News"
series: "SFX AI Daily"
tags:
  - ai news
  - Anthropic
  - Claude Code
  - Git Bash
  - Salesforce DX
reading_time: "2 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/claude-code-windows-deletion-checks.jpg
image_alt: "SFX AI Daily banner, 26 December 2026: What it means for teams building on Salesforce"
today:
  - "**Claude Code**: What happens when the approval prompt you counted on disappears?"
  - "**Claude 5.6**: Your Apex integration has a new failure case to catch."
  - "**Salesforce**: How much are you paying for coding agents to duplicate each other’s work?"
ai_question: "Would you let Claude Code delete files without approval inside your Salesforce project?"
answer: "On December 24, 2026, Anthropic released Claude Code 2.1.358. Windows auto mode can now evaluate Git Bash deletion commands with implicit targets, including wildcards. Salesforce developers should protect uncommitted metadata, test cleanup commands in disposable folders and configure explicit approval rules for deletions."
faq:
  - q: "What changed in Claude Code 2.1.358 on Windows?"
    a: "Auto mode can now evaluate Git Bash rm commands whose targets are implicit, instead of asking for permission or refusing them outright."
  - q: "Can Claude Code rewind files deleted through Git Bash?"
    a: "Files changed only through Bash are outside Claude Code’s checkpoint history. Files previously edited through Claude’s file editing tools in the same conversation can be recoverable."
  - q: "How do I make Claude Code ask before deleting files?"
    a: "Add Bash(rm *) to the permissions.ask list in your Claude Code settings. This requires approval for matching commands, including in auto mode."
extra_css:
  - /assets/css/news.css
ai_takes:
  - model: "Claude (Anthropic)"
    key: claude
    stance: "Not-yet"
    verdict: "Deletion you can't rewind deserves a human yes, especially when one wildcard can catch real Flows."
    missed: "Claude Code is my own company's product, but its wildcard evaluation could reduce prompt fatigue, keeping reviewers sharper for deletions that actually matter."
  - model: "ChatGPT (OpenAI)"
    key: chatgpt
    stance: "No"
    verdict: "Claude can evaluate a deletion command, but I wouldn\u2019t trust it to judge which Flow is disposable."
    missed: "A wildcard can erase both the draft and the very Flow you\u2019d use to reconstruct it."
---

Letting Claude tidy your Salesforce project after a deployment sounds lovely. Until the cleanup takes your afternoon’s unfinished Flow changes with it.

## The story

On December 24, 2026, Anthropic released **Claude Code 2.1.358**. The update changes how auto mode handles certain deletion commands in Git Bash, a command-line shell available on Windows.

Auto mode uses a background check to decide whether commands should run. Previously, a command like `cd out && rm -rf *` could trigger a permission request or refusal. Claude Code can now evaluate it. The `*` is a wildcard that matches filenames in the current directory.

Consider two files in your Salesforce project's `flows` folder. One is `Case_Routing_Draft.flow-meta.xml`. The other is `Case_Routing.flow-meta.xml`. A cleanup targeting `Case_Routing*.flow-meta.xml` matches **both files**. Your org stays untouched by that local deletion, but your uncommitted edits could disappear.

Here’s the catch. Anthropic’s [checkpoint documentation](https://code.claude.com/docs/en/checkpointing) says `/rewind` cannot restore files changed exclusively through Bash. That matters when you edited a Flow manually and Claude never touched it through its file editor.

<!-- ai-panel -->

## Do this

1. Run `claude --version` on your Windows machine. Check whether you have 2.1.358 or later.
2. Create two dummy files with the Flow names above in an empty test folder. Preview the matches in Git Bash without deleting anything.

   ```bash
   printf '%s\n' Case_Routing*.flow-meta.xml
   ```

3. Add `Bash(rm *)` to `permissions.ask` in `.claude/settings.json`. Anthropic’s [permission rules](https://code.claude.com/docs/en/permissions) support approval prompts for matching commands even in auto mode.

**Our read:** Let agents clean up disposable test reports. Keep human approval for source deletions. An extra click is a pretty good deal compared with rebuilding a Flow from memory.

## Quick hits

**Claude 5.6 adds a failure your Apex code needs to catch.** On December 21, 2026, Anthropic documented a rare `schema_enforcement_failed` response on models newer than Claude 5.5. It means the output missed your required data format. Check `stop_reason` before parsing a Case summary in Apex, and discard failed responses before updating records.

**Salesforce cut token use by roughly 33% to 45% in coding agent tests.** On December 22, 2026, Salesforce reported similar success rates after assigning each task one owner and requiring agreement on when to stop. Try giving one agent ownership of an Apex trigger and another its tests. Measure token consumption before adding a third.

## Sources

- [Anthropic: Claude Code changelog, 2.1.358](https://code.claude.com/docs/en/changelog), December 24, 2026
- [Anthropic: Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview), December 21, 2026
- [Salesforce: More Agents, Better Results? What Makes AI Agent Teams Effective](https://www.salesforce.com/blog/agent-swarm/), December 22, 2026
