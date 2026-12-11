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
answer: "Salesforce published Agentforce Voice deployment guidance on December 9, 2026. In its tests, open calls stayed on their original agent version through activation and rollback. Shared Apex and Flow changes can still affect those calls. Keep action inputs compatible and rehearse restoring the agent and its dependencies in a sandbox."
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

You can fix your voice agent’s instructions while the support line stays open. But a call can stay connected and still leave a customer repeating their story to a rep.

## The story

On December 9, 2026, Salesforce published nine deployment tips after testing live calls. The open test call stayed on its original agent version through activation and rollback. A new version deploys inactive. After activation, it can take a short time to pick up all new calls. [Salesforce’s deployment tests](https://www.salesforce.com/blog/live-voice-agent-deploy-tips/)

Apex and Flow follow a different timetable. Apex changes take effect at deployment. A new Flow version takes effect when it’s active. Both agent versions use those shared actions, so a caller who dialled before the deploy can still hit the new code.

Say your warranty lookup takes a serial number. You add a required purchase date to its Apex action. The old agent still sends only the serial number. Its next lookup can fail while the new agent is still waiting for activation.

Salesforce ran its tests with the Salesforce CLI and Metadata API. The tests left release-management tools untested. There’s also a catch when you roll back. Reactivating the previous agent version leaves the changed Apex or Flow in place.

<!-- ai-panel -->

## Do this

1. **Keep the input optional.** Deploy the Apex change first and preserve the existing lookup when the field is absent. Preview the new version in Agentforce Builder with live actions. Check every path that calls the lookup.
2. **Rehearse with two phones in a sandbox.** Keep one call open and run the lookup again after deployment. Activate the new version. After a few minutes, check a fresh call’s session trace, the record of its turns, for the new version.
3. **Practise both restores.** Rehearse reactivating the previous agent and restoring the shared Apex or Flow independently. Require the new input once older calls have ended and your rollback target can supply it.

**Our read:** Make the two-phone test a release requirement for shared action changes. A deployment can pass while the caller gets stuck at the warranty lookup.

## Quick hits

**Google splits live and recorded transcription.** On December 10, 2026, Google launched Gemini Transcribe Live 1 for streaming and Gemini Transcribe 1 for recordings up to eight hours. Both are available through the Gemini API. Before feeding transcripts into Salesforce cases, test exact serial-number matches on noisy sample calls. [Google’s announcement](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)

**Agentforce 360 heads to AWS Marketplace in Singapore.** On December 10, 2026, Salesforce announced that Singapore customers can buy Agentforce 360 and Data 360 there starting December 14, 2026. If your pilot is waiting on a purchase order, ask procurement to compare the Marketplace offer with your direct quote. [Salesforce’s announcement](https://www.salesforce.com/ap/news/press-releases/2026/12/10/salesforce-products-including-agentforce-now-available-in-aws-marketplace-in-singapore/)

## Sources

- [Salesforce: 9 Ways to Deploy Agentforce Voice Changes Without Skipping a Beat](https://www.salesforce.com/blog/live-voice-agent-deploy-tips/), December 9, 2026
- [Google: Accurate, robust transcription for real-world audio](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/), December 10, 2026
- [Salesforce: Salesforce Products, Including Agentforce, Now Available in AWS Marketplace in Singapore](https://www.salesforce.com/ap/news/press-releases/2026/12/10/salesforce-products-including-agentforce-now-available-in-aws-marketplace-in-singapore/), December 10, 2026
