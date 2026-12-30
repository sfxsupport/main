---
layout: news-post
sfx_blog: false
sfx_news: true
featured: false
title: "Omitly Lets Claude Code Detect Changes to Sealed PDFs"
seo_title: "Omitly Lets Claude Code Detect Changes to Sealed PDFs"
description: "Omitly adds PDF seal verification to Claude Code, giving Salesforce teams another check before customer documents reach Agentforce."
date: 2026-12-30 08:01:00 +0530
last_modified_at: 2026-12-30 08:01:00 +0530
permalink: /news/claude-omitly-pdf-redaction-checks/
primary_category: "AI News"
series: "SFX AI Daily"
tags:
  - ai news
  - Omitly
  - Claude Code
  - Anthropic
  - Agentforce
  - PDF redaction
reading_time: "3 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/claude-omitly-pdf-redaction-checks.jpg
image_alt: "SFX AI Daily banner, 30 December 2026: What it means for teams building on Salesforce"
today:
  - "**Omitly**: Your PDF passed its privacy review. Did someone edit it afterwards?"
  - "**GitHub**: An innocent-looking Salesforce test fixture could stop your next push."
  - "**Codex**: Who approves commands when your coding agent needs permission?"
ai_question: "Would you let a PDF enter an Agentforce Data Library without human review if it passed both automated checks?"
answer: "On 29 December 2026, Omitly released Claude plugin v5.7.7 with PDF seal verification in Claude Code. Salesforce teams can check whether a sealed document changed and separately scan for exposed text before uploading it to Agentforce. Neither check guarantees that every sensitive detail was removed."
faq:
  - q: "How do I check a redacted PDF in Claude Code?"
    a: "Install the Omitly plugin, configure its permitted folder and run /omitly:check on a local PDF. Review any findings and incomplete scan warnings."
  - q: "Does Omitly upload confidential PDFs to Claude?"
    a: "Omitly processes the PDF locally, but tool results reach Claude. Attaching the PDF directly to a chat also sends Claude a copy."
  - q: "How much does Omitly charge for PDF redaction checks?"
    a: "Leak scans and seal verification cost nothing. Removing sensitive data and sealing documents requires the Omitly desktop app, which costs A$199 after its trial."
extra_css:
  - /assets/css/news.css
ai_takes:
  - model: "Claude (Anthropic)"
    key: claude
    stance: "No"
    verdict: "One check hunts surviving text and the other spots changes; neither decides what belongs there."
    missed: "A redaction check may miss details nobody tried to hide, even when run through Claude, which is my own company's product, so read every page."
  - model: "ChatGPT (OpenAI)"
    key: chatgpt
    stance: "No"
    verdict: "Neither check decides whether a customer's details belong in a searchable refund guide."
    missed: "A failed redaction can expose a customer's address to Claude even if you block the upload."
---

Your support team wants Agentforce to learn from resolved customer cases. Great idea, until someone discovers that the black rectangle covering a customer's bank details still lets you copy the numbers underneath.

## The story

On 29 December 2026, Omitly released **v5.7.7** of its Claude plugin. Claude Code can now verify whether an Omitly-sealed PDF changed after sealing. Think of the seal as a tamper check for the document.

The existing `/omitly:check` command looks for sensitive text that survived redaction. The new `verify_seal` tool answers a different question. Did anyone change the file? Both checks cost nothing, although seal verification supports files up to **64 MiB** and excludes older seal formats.

Here's where Salesforce teams should pay attention. An [Agentforce Data Library](https://help.salesforce.com/s/articleView?id=ai.data_library_file_upload.htm&language=en_US&type=5) breaks uploaded documents into searchable pieces. If a refund guide contains a real customer's account details beneath a black box, that text could become searchable too.

There's another catch. [Omitly's documentation](https://omitly.app/mcp/) says the PDF stays on your computer, but findings go back to Claude. Names and addresses that escape its masking rules can appear in plain text.

<!-- ai-panel -->

## Do this

1. **Test a deliberately bad redaction.** Put a fictional payment card number beneath a black rectangle in a sample PDF. Run `/omitly:check` and inspect the result.
2. **Check whether the scan finished.** Omitly's [technical documentation](https://github.com/omitly/omitly-mcp) shows that `clean: true` can accompany `scanComplete: false`. Send image-only pages for manual review.
3. **Verify the final copy.** Ask Claude Code to run `verify_seal` on the approved, sealed PDF immediately before uploading it. Investigate any unexpected changes.

**Our read:** Make an incomplete scan a reason to stop the upload. A valid seal can preserve a perfectly intact mistake. Someone still needs to read the document.

## Quick hits

**GitHub adds protection for Anthropic credentials.** On 26 December 2026, GitHub added detectors for Anthropic OAuth access tokens, refresh tokens and client secrets. Repositories with push protection enabled now block these by default. Check your Salesforce repository for real credentials hiding in Apex test fixtures.

**OpenAI changes who reviews Codex commands.** On 23 December 2026, Codex CLI 0.180.0 made automatic approval review the default for eligible `workspace-write` sessions. Explicit reviewer choices and managed policies still apply. Check your team's approval settings before letting Codex run Salesforce deployment scripts.

## Sources

- [Anthropic: Omitly](https://claude.com/marketplace/plugins/omitly), 29 December 2026
- [Omitly: Install and update the Omitly extension in Claude Desktop](https://omitly.app/help/claude-desktop-extension/), 24 December 2026
- [Salesforce: Data 360 – Agentforce Data Library Best Practices](https://help.salesforce.com/s/articleView?id=004980107&language=en_US&type=1), 31 December 2025
- [GitHub: Secret scanning adds Anthropic and Baseten detectors](https://blog.github.com/changelog/2026-12-26-secret-scanning-adds-anthropic-and-baseten-detectors/), 26 December 2026
- [OpenAI: Codex CLI 0.180.0](https://github.com/openai/codex/releases/tag/rust-v0.180.0), 23 December 2026
