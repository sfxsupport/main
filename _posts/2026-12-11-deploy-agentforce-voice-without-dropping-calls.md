---
layout: news-post
sfx_blog: false
sfx_news: true
featured: false
title: "Salesforce Finds Apex and Flow Edits Reach Live Agentforce Voice Calls"
seo_title: "Salesforce Finds Apex and Flow Edits Reach Live Agentforce Voice Calls"
description: "Salesforce’s Agentforce Voice tests show how shared Apex and Flow changes reach calls in progress and what teams need to restore during a rollback."
date: 2026-12-11 08:05:00 +0530
last_modified_at: 2026-12-11 08:05:00 +0530
permalink: /news/deploy-agentforce-voice-without-dropping-calls/
primary_category: "AI News"
series: "SFX AI Daily"
tags:
  - ai news
  - salesforce
  - agentforce voice
  - apex
  - salesforce flow
reading_time: "3 min read"
og_type: article
author_name: "Abhay Nama"
author_url: "https://www.linkedin.com/in/abhay-nama-0739793a7/"
image: /assets/images/blog/deploy-agentforce-voice-without-dropping-calls.jpg
image_alt: "SFX AI Daily banner for Salesforce’s Agentforce Voice deployment tests"
today:
  - "**Agentforce Voice**: What would your team actually restore at 2 a.m.?"
  - "**Gemini Transcribe**: How well does it hear a serial number over speakerphone?"
  - "**AWS Marketplace**: Your Singapore pilot may hinge on who sends the invoice."
ai_question: "Would you keep a legacy Apex action callable for another release cycle to preserve your Agentforce Voice rollback?"
answer: "Salesforce published Agentforce Voice deployment guidance on 9 December 2026. In its tests, open calls stayed on their original agent version through activation and rollback. Shared Apex and Flow changes can still affect those calls. Keep action inputs compatible and rehearse restoring the agent and its dependencies in a sandbox."
faq:
  - q: "Does activating a new Agentforce Voice version drop live calls?"
    a: "In Salesforce’s tests, open calls stayed connected on the version they started with. New calls may briefly reach the old version after activation."
  - q: "How do I add a required Apex input to a live Agentforce Voice agent?"
    a: "Add the input as optional in the Apex class and leave Require input off on the custom action. Activate an agent version that always sends it. Make it required after older calls end and your rollback target can send it."
  - q: "Does rolling back an Agentforce Voice version also roll back Apex and Flow?"
    a: "Agent rollback switches the active agent version only. If Apex or Flow caused the failure, restore a version of that dependency that works with calls on both agent versions."
extra_css:
  - /assets/css/news.css
ai_takes:
  - model: "Claude (Anthropic)"
    key: claude
    stance: "Yes"
    verdict: "A rollback that restores the old agent but breaks its shared action isn't a rollback, so keep the old path callable."
    missed: "Teams treat the legacy action as free insurance, but it quietly becomes permanent. Without a removal date and an owner, the \"temporary\" path outlives the release it protected."
  - model: "ChatGPT (OpenAI)"
    key: chatgpt
    stance: "Yes"
    verdict: "An agent rollback is hollow if the previous version can no longer call the warranty lookup."
    missed: "A callable legacy action can still break rollback if it delegates to code that assumes a purchase date."
  - model: "Gemini (Google)"
    key: gemini
    stance: "Yes"
    verdict: "Agent rollbacks leave new Apex intact, so preserving old call paths beats risky emergency code reverts."
    missed: "Keeping legacy Apex callable gives false confidence if an untested release-management tool pushes an active Flow change that still breaks prior agent calls."
---

A caller can stay connected through a software release and still have to repeat their story to a support rep.

## The story

On 9 December 2026, Salesforce published nine deployment tips based on Agentforce Voice tests. The open test call stayed on its starting version through activation and rollback. A deployed version starts inactive. Once it’s activated, some new calls may still briefly reach the previous version. [Salesforce’s deployment tests](https://www.salesforce.com/blog/live-voice-agent-deploy-tips/)

Agent versions share Apex classes and flows. Deploying an Apex change or activating a Flow version can change what happens on a call already in progress. Reactivating the previous agent version leaves those changes in place. [Salesforce’s rollback results](https://www.salesforce.com/blog/live-voice-agent-deploy-tips/), [Salesforce Flow guide](/flows-process-builder/)

Say the old agent looks up warranties by serial number. Its lookup can fail even if the original action stays callable, because that action can still pass the request to updated Apex that requires a purchase date.

Salesforce tested with the Salesforce CLI and Metadata API. The tests did not cover release-management tools or the order in which they apply changes. [Salesforce’s test scope](https://www.salesforce.com/blog/live-voice-agent-deploy-tips/)

<!-- ai-panel -->

## Do this

Rehearse the Agentforce Voice warranty lookup with two phones and your deployment tools in a sandbox.

1. **Keep the purchase date optional.** Start a call on the active version. Add the field as optional in Apex and expose it on the custom action with **Require input** off. Repeat the lookup on that call using only the serial number. [Salesforce Help on required inputs](https://help.salesforce.com/s/articleView?id=ai.agent_add_required_input_voice.htm&language=en_US&type=5)
2. **Deploy, preview, then activate.** Package only the new agent version’s files. Including the active version’s files causes the package to fail. Preview with live actions in Agentforce Builder and verify that every lookup sends the purchase date. Activate separately. For example, `sf agent activate --api-name Warranty_Agent --version 2 --target-org voice-sandbox`. [Salesforce Help on deployment order](https://help.salesforce.com/s/articleView?id=ai.agent_update_live_voice_agent.htm&language=en_US&type=5), [Salesforce CLI reference](https://developer.salesforce.com/docs/platform/salesforce-cli-reference/guide/cli_reference_agent_activate.html)
3. **Rehearse recovery.** After a few minutes, use a fresh call’s session trace to confirm the new version is serving calls. Keep that call open. Reactivate the previous agent version for an agent fault. If shared Apex or Flow caused the failure, redeploy a compatible Apex revision or reactivate a compatible Flow version. Verify the restored lookup on the open call and a fresh call. Require the purchase date only after older calls end and your rollback target can send it. [Salesforce Help on deployment order](https://help.salesforce.com/s/articleView?id=ai.agent_update_live_voice_agent.htm&language=en_US&type=5), [Salesforce Help on required inputs](https://help.salesforce.com/s/articleView?id=ai.agent_add_required_input_voice.htm&language=en_US&type=5)

**Our read:** Make the two-phone rehearsal a release requirement for shared action changes. Record the last compatible Apex revision and Flow version where the on-call team can find them.

## Quick hits

**Google splits live and recorded transcription.** On 10 December 2026, Google launched Gemini Transcribe Live 1 for streaming and Gemini Transcribe 1 for recordings up to eight hours. Both are available through the Gemini API. Check serial-number accuracy on noisy calls before writing transcripts to Salesforce cases. [Google’s announcement](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/), [Gemini credentials for Apex callouts](/blog/call-claude-openai-gemini-from-apex/)

**Agentforce 360 heads to AWS Marketplace in Singapore.** On 10 December 2026, Salesforce announced that Singapore customers can buy Agentforce 360 and Data 360 through AWS Marketplace from 14 December 2026. Ask procurement to compare the Marketplace offer with your direct quote for the same pilot scope. [Salesforce’s announcement](https://www.salesforce.com/ap/news/press-releases/2026/12/10/salesforce-products-including-agentforce-now-available-in-aws-marketplace-in-singapore/), [Data 360 guide](/blog/salesforce-data-cloud-interview-questions-answers/)

## Sources

- [Salesforce: 9 Ways to Deploy Agentforce Voice Changes Without Skipping a Beat](https://www.salesforce.com/blog/live-voice-agent-deploy-tips/), 9 December 2026
- [Salesforce Help: Deploy Changes to a Live Voice Agent in Order](https://help.salesforce.com/s/articleView?id=ai.agent_update_live_voice_agent.htm&language=en_US&type=5), undated, accessed 11 December 2026
- [Salesforce Help: Add a Required Input to a Live Voice Agent Action](https://help.salesforce.com/s/articleView?id=ai.agent_add_required_input_voice.htm&language=en_US&type=5), undated, accessed 11 December 2026
- [Salesforce CLI Command Reference: agent activate](https://developer.salesforce.com/docs/platform/salesforce-cli-reference/guide/cli_reference_agent_activate.html), undated, accessed 11 December 2026
- [Google: Accurate, robust transcription for real-world audio](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/), 10 December 2026
- [Salesforce: Salesforce Products, Including Agentforce, Now Available in AWS Marketplace in Singapore](https://www.salesforce.com/ap/news/press-releases/2026/12/10/salesforce-products-including-agentforce-now-available-in-aws-marketplace-in-singapore/), 10 December 2026
