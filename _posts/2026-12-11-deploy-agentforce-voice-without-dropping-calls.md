---
layout: news-post
sfx_blog: false
sfx_news: true
featured: false
title: "Salesforce Shows How to Deploy Agentforce Voice Safely"
seo_title: "Salesforce Shows How to Deploy Agentforce Voice Safely"
description: "Salesforce tested live Agentforce Voice releases and showed how teams can keep shared Apex and Flow changes from breaking calls in progress."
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
image_alt: "SFX AI Daily banner, 11 December 2026: What it means for teams building on Salesforce"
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
    a: "Deploy the input as optional first, then activate an agent version that sends it every time. Make it required after older calls end and your rollback target can send it."
  - q: "Does rolling back an Agentforce Voice version also roll back Apex and Flow?"
    a: "Agent rollback switches the active agent version only. Redeploy the previous Apex class or reactivate the previous Flow version if that change caused the failure."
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

On 9 December 2026, Salesforce published nine deployment tips after testing live calls. The open test call stayed on its original agent version through activation and rollback. A new version deploys inactive. After activation, some new calls may briefly still reach the previous version. [Salesforce’s deployment tests](https://www.salesforce.com/blog/live-voice-agent-deploy-tips/)

Apex changes take effect at deployment. A Flow version takes effect when it becomes active. Both agent versions share those actions, so callers already on the line can hit the new logic. [Salesforce Flow guide](/flows-process-builder/)

Say your warranty lookup takes a serial number. If its Apex action starts requiring a purchase date, the old agent’s next lookup can fail before the new version is even active.

Salesforce tested with the Salesforce CLI and Metadata API and left release-management tools untested. Reactivating the previous agent version leaves the deployed Apex and active Flow in place. [Salesforce’s test scope and rollback results](https://www.salesforce.com/blog/live-voice-agent-deploy-tips/)

<!-- ai-panel -->

## Do this

Rehearse the Agentforce Voice release with your deployment tools and two phones in a sandbox. Check that shared Apex and Flow actions work for both agent versions.

1. **Keep the purchase date optional.** Start a call on the active version. Deploy the Apex change and repeat the warranty lookup on that call without a purchase date.
2. **Deploy and preview the new agent version.** Package only the new version’s agent files. Including the active version’s files causes the whole deployment to fail. Preview with live actions in Agentforce Builder and verify that every lookup invocation sends the purchase date. Then activate the new version separately. [Salesforce Help on deployment order](https://help.salesforce.com/s/articleView?id=ai.agent_update_live_voice_agent.htm&language=en_US&type=5), [Salesforce Help on required inputs](https://help.salesforce.com/s/articleView?id=ai.agent_add_required_input_voice.htm&language=en_US&type=5)
3. **Verify the switch and rehearse recovery.** After a few minutes, place a fresh call and check which version handled it in the session trace. Practise reactivating the previous agent version, redeploying the prior Apex class and reactivating the prior Flow version as separate operations. Require the purchase date only after all calls on older versions end and your rollback target can supply it.

**Our read** is that the two-phone test should be a release requirement for shared action changes. A legacy lookup can still fail if the code it calls assumes a purchase date.

## Quick hits

**Google splits live and recorded transcription.** On 10 December 2026, Google launched Gemini Transcribe Live 1 for streaming and Gemini Transcribe 1 for recordings up to eight hours. Both are available through the Gemini API. Test serial-number accuracy on noisy calls before writing transcripts to Salesforce cases. [Google’s announcement](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/), [Gemini credentials for Apex callouts](/blog/call-claude-openai-gemini-from-apex/)

**Agentforce 360 heads to AWS Marketplace in Singapore.** On 10 December 2026, Salesforce announced that Singapore customers can buy Agentforce 360 and Data 360 there from 14 December 2026. Ask procurement to compare the Marketplace offer with your direct quote for the same pilot scope. [Salesforce’s announcement](https://www.salesforce.com/ap/news/press-releases/2026/12/10/salesforce-products-including-agentforce-now-available-in-aws-marketplace-in-singapore/), [Data 360 guide](/blog/salesforce-data-cloud-interview-questions-answers/)

## Sources

- [Salesforce: 9 Ways to Deploy Agentforce Voice Changes Without Skipping a Beat](https://www.salesforce.com/blog/live-voice-agent-deploy-tips/), 9 December 2026
- [Google: Accurate, robust transcription for real-world audio](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/), 10 December 2026
- [Salesforce: Salesforce Products, Including Agentforce, Now Available in AWS Marketplace in Singapore](https://www.salesforce.com/ap/news/press-releases/2026/12/10/salesforce-products-including-agentforce-now-available-in-aws-marketplace-in-singapore/), 10 December 2026
