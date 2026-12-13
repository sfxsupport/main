# SFX rules

The founder's standing instructions for sfxsupport.com, in one place. Every AI agent (Claude, ChatGPT/Codex, Gemini/Antigravity) and every human contributor follows these. When a rule and an older file disagree, this file wins.

**Checked by** says what enforces each rule:
- `check-rules`: `scripts/check-rules.py`, run by `push-live.sh` and by GitHub Actions before every deploy. A FAIL blocks the deploy.
- `gate`: `~/sfx-daily/review-gate.sh`. Claude (or Gemini) reviews the diff, then ChatGPT confirms. This file is part of the gate prompt.
- `reader`: `~/sfx-daily/reader-review.py`. Screenshots plus measured font sizes and contrast, scored with `REVIEW-reader.md`. Any score under 7 blocks the push.
- `human`: no machine can judge it yet. The founder or Claude must look.

## 0. How a new instruction becomes a rule

When the founder gives an instruction that should hold beyond today:
1. Add it to the right section below, with a "Checked by" entry.
2. Add the reason, the date and the founder's words to `docs/DECISIONS.md`.
3. If a machine can check it, add a check to `scripts/check-rules.py`, or a line to `REVIEW.md` or `REVIEW-reader.md`. Then run `python3 scripts/check-rules.py --all` and fix what it finds.
4. Say so in the reply, including which rules can only be checked by a human.

An instruction that lives only in chat or in one agent's memory is not enforced.

## 1. Brand and claims

| # | Rule | Checked by |
|---|------|------------|
| 1.1 | SFX is a paid Salesforce + AI solutions business. No "free", "community", "volunteer", "non-commercial" or "personal capacity" wording about SFX's own offers. (Talking about Salesforce's free credits is fine.) | check-rules R1, gate |
| 1.2 | Never claim SFX is a Salesforce, Anthropic, OpenAI or Google partner. "Independent, not a Salesforce partner" is the honest line. | check-rules R2, gate |
| 1.3 | The public founder and author is **Abhay Nama**. "Ask Krrish" is only a product name. | check-rules R3 |
| 1.4 | Contact: WhatsApp 9414849173, calls 7611896026. No other phone numbers. Every call link (`tel:`) uses 7611896026. | check-rules R11, R12 |
| 1.5 | No personal email addresses, API keys or tokens in the site. | check-rules R7, R8 |
| 1.6 | Truth only: no invented numbers, clients, ratings, savings, testimonials or reviews. Every review, rating or quote must be real, named and checkable, or it does not go on the site. | gate, reader (trust) |
| 1.7 | Focus: Salesforce + AI only (Agentforce, Prompt Builder, Models API, Data Cloud RAG, MCP, LLMs from Apex, AI cost). | gate, human |
| 1.8 | We want to be the first result for "SFX Salesforce". Keep `alternateName` and `sameAs` in the Organization schema. | gate |

## 2. Content

| # | Rule | Checked by |
|---|------|------------|
| 2.1 | Solve the reader's problem on the page: full code, metadata, steps and test commands ("Solution kit"). Never answer with "use SFX Debug Log Analyzer" or "ask Ask Krrish". In posts, CTAs go to `/services/`. Service and landing pages (`/services/` and the pages that include `services-enquire.html`, and `/salesforce-ai-company-jaipur/`) keep clickable contact links: WhatsApp 9414849173, Call `tel:` 7611896026, and the enquiry form. Contact details are never plain text only (B-14). | check-rules R4 (posts), R14 (contact buttons on service pages), gate |
| 2.2 | Code claimed as tested must be tested in the dummy org `khemjiorgs`, recorded in `tested_on`. | human |
| 2.3 | Technical facts are checked against official Salesforce docs. One LLM's word is not enough, especially for prices. | gate |
| 2.4 | Write short. "Chhota likho, kam likho, par achchha likho." Cut repeated caveats; one honest note beats three. | reader (read), gate |
| 2.5 | Sound like a person. No machine tells ("delve", "seamless", "leverage", "unlock", "in today's fast-paced world", "it's not just X, it's Y"). Few em dashes. | check-rules W1/W2 (warn), reader (human) |
| 2.6 | Titles say the specific thing (the news itself, the error itself, the finding). No generic or keyword-stuffed titles. | reader (title) |
| 2.7 | Copyright: own words; at most one quote under 15 words per piece, with attribution. | gate |
| 2.8 | Sources are real pages that were opened, with dates. No `vertexaisearch` redirect links. | check-rules R6, gate |
| 2.9 | Topics come from research, not a fixed list: every daily topic carries evidence of real demand (StackExchange views or unanswered questions, Google autocomplete, an official release or change) and a score for demand, AI fit, gap and timing. At least a third must come from what is new in the market. From 29 Nov 2026 every non-news post carries this in front matter as `topic_research` (source, new_market, the four scores, evidence); `run-fix.sh` stamps it and picks only qualifying topics, and stops rather than fall back to an unresearched one. | check-rules R13; pipeline (`topic-research.py` weekly, `growth.py` weekly, `run-fix.sh` picker) |
| 2.10 | A reviewer's blocking finding needs proof (official URL + quote, or file:line + quoted text + rule), and reviewers list every issue in one pass. Unproven findings are warnings (B-13). | gate (proof check) |
| 2.11 | **What may block (B-15).** The gate blocks only for: a wrong technical fact, code that would not compile or run, a broken step (a reader who follows it fails), broken HTML/Liquid/JS/links/schema, an SEO regression, secrets or personal data, false claims about SFX (1.1, 1.2, 1.6), or copying a substantial passage. Everything else is a WARN and never blocks: AEO shape (7.2 to 7.4), section order (4.4), short quotes of error messages or doc phrases, missing optional steps, scope, wording, taste. Configuration steps that need an org we do not have (Data Cloud, paid licences) may be published from official docs when the post says plainly they were not run; code is still run (2.2). From the second round on the same branch, a finding blocks only if it is about lines changed since the last round, or it is a proven finding from the last round that is still not fixed. | gate (proof check, round memory in `~/sfx-daily/state/gate-rounds/`) |

## 3. News (`/news/`)

| # | Rule | Checked by |
|---|------|------------|
| 3.1 | News lives in `/news/`, not in the blog (`sfx_news: true`, `sfx_blog: false`). | gate |
| 3.2 | Daily format: `today` teasers (curiosity, not summaries) → hook → `## The story` (no verdict) → `<!-- ai-panel -->` → `## Do this` ending in **Our read:** → `## Quick hits` → `## Sources` with dates. No FAQ in the body, and so no FAQPage schema on news pages: Google requires structured data to match visible content (DECISIONS G-01; applies to the 27 Nov weekly too). | check-rules R9/R10, gate (`REVIEW-aidaily.md`) |
| 3.3 | AI panel: real answers from Claude, ChatGPT and Gemini (`make-takes.py`), same facts, same `ai_question`, labelled as AI opinion with the own-company bias note. Never write a model's take by hand. | gate, human |
| 3.4 | AI news is weekly (B-08, 28 Nov 2026): AI Weekly carries the week's biggest stories; AI Daily stays off (launchd job `com.sfx.news-aidaily` unloaded) until the founder restarts it. If it is restarted, it never skips: new story, else trending, else a fresh angle. | pipeline (`run-news.sh`, launchd), SFX Live shows it paused |
| 3.5 | Weekly issues open with `today` teasers (curiosity, not a summary). From 28 Nov 2026 on: 8 to 12 items, 3 short lines each, 500 to 800 words. (The first issue, 27 Nov, was published with 7 items before this rule and is left as published.) | gate (`REVIEW-news.md`) |

## 4. Design and readability (details in `docs/DESIGN.md`)

| # | Rule | Checked by |
|---|------|------------|
| 4.1 | One look: dark, Vercel/Linear style, Geist, bright text on black. New and reworked pages use `layout: default` + `body_class: sfx-clean` + `/assets/css/clean.css`. News uses `news.css`. The old starfield (`HomePageFinalTest`) is being retired. | check-rules D3 (warn), reader (ui) |
| 4.2 | Body text 16 to 18px. Nothing under 14px except icons. Text contrast at least 4.5:1, aim for 7:1. No dark-grey text on black. | check-rules D1/D2 (warn), reader (measured) |
| 4.3 | First screen says what this is, who it is for and why to stay. The answer or the hook comes first. | reader (first, lead) |
| 4.4 | Readers must have a reason to keep going: no summary that answers everything up front, no repeated example. Tools: answer fast, then one obvious next step. Troubleshooting posts are answer-first (founder, 28 Nov 2026): keep the "Short answer" box, the lead must not repeat it, and the working code comes right after the causes (D-09). | reader (stop) |
| 4.5 | Works on a 390px phone: no tiny text, no sideways scroll, results visible without hunting. | reader (mobile, measured) |
| 4.6 | Images: the gate never sees images. Blog hero banners are off (`show_hero` opt-in). Any image shown on a page must be looked at by a human or Claude in the browser before push. | check-rules D4 (warn), human |
| 4.7 | Show the founder locally before anything visual goes live (`http://127.0.0.1:8766`). | human |

## 5. Site structure

| # | Rule | Checked by |
|---|------|------------|
| 5.1 | Remove pages that nobody uses, and redirect them to the page that replaced them. `/interview-prep/` → `/salesforce-interview-questions/` (retired 27 Nov 2026). | check-rules R5 |
| 5.2 | Redirect pages: `layout: null`, `sitemap: false`, canonical + meta refresh + JS redirect. Remove them from `sitemap.xml` and from navigation. | gate |
| 5.3 | No empty, "coming soon" or placeholder sections on live pages. | reader (ui) |
| 5.4 | Pages kept out of search on purpose (founder, 27 Nov 2026): `/login/` (`noindex, follow`). Any other new `noindex` is an SEO regression. | gate |

## 6. Process and safety

| # | Rule | Checked by |
|---|------|------------|
| 6.1 | Push only with `~/sfx-daily/push-live.sh` (rules check → gate → reader review → push). Never `git push` straight. | process |
| 6.2 | A ChatGPT FAIL can be overridden only after 2 to 3 fix rounds, only when official docs prove it wrong, and it must be logged in `~/sfx-daily/logs/overrides.md`. | human |
| 6.3 | Never touch `~/sfx-client-launch` or `~/Downloads/SFXSupportProdcutionV4` (including its `.git`). | human |
| 6.4 | Never enter passwords, payment details or Ads budgets; never accept terms; never post outside the site without the founder's yes. No fake test leads. | human |
| 6.5 | Never edit a shell script while it is running; run a copy. | human |
| 6.6 | Save Claude usage: research, drafts and first reviews go to Gemini (Antigravity) and ChatGPT (Codex). Claude settles disputes and does final checks. | process |
| 6.7 | Install no third-party skills or scripts. | human |

## 7. AEO: being found and cited by AI answer engines (founder, 30 Nov 2026, from the Ahrefs AEO course)

SEO is the foundation; AEO is a layer on top. AI engines pick pages by consensus (many sources saying the same thing), freshness and authority, and they answer in chunks. These rules apply to every new post and every page rewrite.

| # | Rule | Checked by |
|---|------|------------|
| 7.1 | AI crawlers must be able to read the site: `robots.txt` never blocks GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, PerplexityBot or Google-Extended. Content is in the served HTML (no JavaScript-only content; ChatGPT's crawler runs no JS). The site is on GitHub Pages (Cloudflare is DNS only, not a proxy), so our own `robots.txt` is the only one that counts; if the site is ever proxied through Cloudflare, switch off its "instruct AI bot traffic with robots.txt" feature. | check-rules R15 (robots.txt), human (`curl -A GPTBot https://sfxsupport.com/blog/` must return 200) |
| 7.2 | Answer first (BLUF). `answer` front matter is 40 to 60 words and stands alone. Every H2 opens with the answer in 1 to 2 sentences, then the detail. Never open a section with backstory. | check-rules R16 (answer length), gate |
| 7.3 | Atomic sections. Any H2 must make sense read alone: no "as above", "as mentioned earlier", "see the previous section"; name the thing in full instead of "it" or "this". AI chunks pages anywhere. | check-rules A-S4 (warn), gate |
| 7.4 | Entity-rich, simple sentences. Name products, objects and limits in full ("Agentforce Flex Credits", "Named Credential", "heap size limit 6 MB synchronous"). One idea per sentence; if it needs two reads, split it. | gate |
| 7.5 | Freshness. A refresh means real changes (new facts, current limits, new examples) plus a new `last_modified_at`; never change only the date. Review the top pages and any "sleeper" page (old, has links, traffic falling) at least every 30 days. | gate (diff), pipeline (orchestrator audit), human |
| 7.6 | Formats AI cites: "best X", "X vs Y" comparison tables, listicles, and posts with our own tested numbers. Length does not matter (cited pages are mostly under 1,000 words): answer the question and stop. No padding to hit a word count. | gate |
| 7.7 | Name our own ideas. A framework, checklist or metric we invent carries the SFX name ("SFX Governor Limit Checklist"), is defined once in plain words, and is reused across posts, so AI credits us instead of absorbing it. | gate, human |
| 7.8 | Topic filter before every new topic, in addition to 2.9. Business potential: would ranking help a paid SFX offer? Intent: does the search result type match what we will publish? Difficulty: are low-authority pages in the top 10? AI filter: does an AI answer already fully satisfy the query? If yes, do not chase the click; aim for a mention (see 7.9) or choose an action query (calculator, checker, generator, template, tool) that AI cannot replace. | topic research (`topic-research.py`, `growth.py`), gate |
| 7.9 | Mentions beat links. Third-party listicles and comparison pages, then Reddit, Quora and forums, then our own channels (YouTube, LinkedIn). Genuine answers only, no spam. Any posting outside sfxsupport.com still needs the founder's yes (6.4). | visibility report (mention-gap list), human |
| 7.10 | Measure AI visibility every week: mentions, citations, share of answers per engine and which pages are cited instead of us. Also measure AI referral traffic (a GA4 channel group for chatgpt.com, perplexity, gemini, copilot, claude.ai, deepseek) and add "How did you hear about us?" with an AI option to SFX forms. Monthly check, quarterly competitor audit. | pipeline (`visibility/track.py`), human (GA4, forms) |
| 7.11 | Facts about SFX are official and specific: one FAQ/About page with exact numbers, dates, services and contacts. When an AI says something wrong about SFX, fix our own content first, then ask the source to correct it. | human, gate |
| 7.12 | Hallucinated URLs: when AI referrals land on a 404, add a redirect to the closest real page. | human (needs analytics) |
| 7.13 | **No fake tools.** Never describe, link or promise a tool, calculator, repo, kit or feature that does not exist and run today. No "coming soon", no screenshots of things that are not built, no invented capabilities. Code we publish is code we ran (2.2). When we offer ready-made code it lives in a real repo whose contents are tested, so readers and AI engines can copy it without breaking a site. | check-rules (`aeo_audit` T3 tested claim, T4 placeholder, L1 broken internal link), gate, human |
| 7.14 | Content is audited by code before AI: `scripts/aeo_audit.py` classifies each post's intent (error-fix, how-to, comparison, listicle, explainer, interview, checklist) and checks the structure that intent needs (comparison needs a table, error post needs the exact error block and working code, how-to needs numbered steps), answer-first openers, official source links, internal links that exist, and stale pages. Its FAILs block a push for posts dated 30 Nov 2026 or later; the same code reports on old posts without blocking (`python3 scripts/aeo_audit.py --all`). | check-rules R16/A-* |
| 7.15 | **On-page basics and steady pace.** Every post has a `description` of 70 to 160 characters, a search title near 60 characters, no second H1 in the body (the layout renders the title), and 3 or more links to related pages on this site. Publish at a steady pace: at most 3 posts dated the same day (a warning), never more than 5. A burst of posts reads as a spike. From the technical-SEO and posting-pace parts of the 4IyJm1i__ag video; his own ranking numbers are unverified and not used. | check-rules R17, `aeo_audit` O1-O4 (O1 and O3 fail for posts dated 2026-11-30 or later) |
| 7.16 | **A number we claim must be a number we have.** If the homepage says "N curated questions", the interview page must have N (or the claim uses N+ with N at or below the real count). index.html is not processed by Jekyll, so it is written by hand and checked. Found by checking a third-party SEO report against the live site (80+ claimed, 48 real). | check-rules R18 |
| 7.17 | **Money pages are in the sitemap and linked from every page.** `/services/`, `/salesforce-ai-company-jaipur/`, the interview page, the pricing calculator and the training page must be listed in `sitemap.xml`. The Jaipur page is linked from the homepage footer and the shared footer (`_includes/footer.html`, used by every default-layout page: blog, services, learning, tools), so "Salesforce AI company in Jaipur" is a real, site-wide internal link. The campaign landing, Travel Manager and news layouts keep their own footers and do not carry it on purpose (different audience). Found 2 Dec 2026: the Jaipur page was live but missing from the sitemap and not linked from the homepage. | check-rules R19, human |
