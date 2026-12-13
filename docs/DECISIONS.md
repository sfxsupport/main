# Decisions log

Why things are the way they are. Newest at the bottom. Each entry: what the founder said (their words, often Hinglish), what we decided, and why. Rules that came out of these are in `docs/RULES.md`.

## Brand and direction

**B-01 · 25 Nov 2026 · Salesforce + AI only, inbound only.**
SFX focuses only on Salesforce + AI and grows through SEO, tools and daily solution posts. No cold outreach.
Why: the founder can't keep up with cold outreach and wants work to come in through authority.

**B-02 · 25 Nov 2026 · Paid business, not a "free community".**
All "free forever", volunteer and non-commercial wording removed; CTAs go to `/services/`. Never claim a partner status.

**B-03 · 25 Nov 2026 · Solve, don't plug tools.**
"Don't write like 'use SFX Debug Log Analyzer'... usse solve thodi hoga." Posts give the full fix. (27 Nov: five old posts still plugged Ask Krrish or the analyzer. They were found by `check-rules` and fixed.)

**B-04 · 25 Nov 2026 · Every change reviewed twice before it goes live.**
Claude (or Gemini) reviews, then ChatGPT confirms. An override is allowed only after 2 to 3 rounds and only when official docs prove ChatGPT wrong.

**B-05 · 27 Nov 2026 · Brand search.**
"sfx and salesforce search kare to hame hi aana chahiye, why SFX Connect?" Added `alternateName` and `sameAs` to the schema. Still to do: AppExchange Consulting listing and a LinkedIn company page (founder).

## Design (how the current theme was chosen)

**D-01 · 27 Nov 2026 · First newsletter layout rejected.**
A light layout with a "30-second version" box. Founder: "padhna nahi... UI bhi achchha nahi hai."

**D-02 · 27 Nov 2026 · Three mockups rejected as dated.**
- A: an Inshorts-style single card.
- B: a group chat where Claude, ChatGPT and Gemini argue.
- C: a printed-magazine brief.
Founder: "theme to achchhi nahi hai... modern dino me kya sach me tum ye use karoge?" Lesson: gimmicks look old; plain and premium looks modern.

**D-03 · 27 Nov 2026 · Chosen: dark minimal, Vercel/Linear style.**
"Jo best lage wo choose karo." We chose black, one clean font, one accent colour, and no gradients or shadows, because our readers are developers and admins who use those products every day.

**D-04 · 27 Nov 2026 · Typography copied from Vercel.**
"Fonts Vercel ke zyada achchhe hai... readability achchhi hai." Geist + Geist Mono, 18px/28px body, #ededed on black, h1 weight 500 with tight letter-spacing.

**D-05 · 27 Nov 2026 · The summary box killed curiosity.**
"Wo 30 second version padhne par main kyun nahi ruka?" Because it answered everything. Replaced it with teasers that withhold the answer, a stakes-driven lead, and the AI debate placed after the story.

**D-06 · 27 Nov 2026 · Blog banner removed.**
"Itni gandi image... review me se kaise pass hui?" The review gate only reads text and never sees images. Hero banners are now opt-in (`show_hero`); the cover stays only as the social (OG) image. Any image shown on a page needs a human or browser look.

**D-07 · 27 Nov 2026 · Pricing calculator rewritten.**
"Readability bahot bekar hai... fonts aur sab kuch... chhota likho, kam likho, par achchha likho." Moved to the clean dark system (`clean.css`) and cut the copy by about half, keeping one honest note. The result is big and sticky, with a sticky result bar on phones.

**D-08 · 27 Nov 2026 · One design system for the whole site.**
The site had three looks (starfield, light blog, dark news). New and reworked pages use `clean.css`; the starfield is being retired page by page.

**D-09 · 28 Nov 2026 · Troubleshooting posts are answer-first.**
The reader review failed the 28 Nov error-fix post for its "Short answer" box under the curiosity rule (D-05). Founder chose "Box rakho": the box stays on error-fix posts, because a reader with an error wants the fix and the box is what search and AI assistants quote. The lead must not repeat it, and the working code comes right after the causes. The curiosity rule still applies to news and long articles. The same day the founder chose to keep the daily pipeline as it is (no reader review or org test-run step yet).

**B-06 · 28 Nov 2026 · Topics come from market research.**
"Your topic should be based on research na.. market me kya chal rha hai.. key important things." Until now the daily topics were a fixed list of 43 generic Apex errors with no demand evidence (the workflow map wrongly said "Google search demand"). Now `topic-research.py` runs every Sunday at 20:00:
- It collects StackExchange questions about AI (views, votes, unanswered ones), Google autocomplete in India and the US, and a Gemini market scan.
- ChatGPT confirms on official pages and scores each topic.
- Topics with evidence go to the front of the queue, and the old list sits behind them.

The first run found the Prompt Builder CombinedAttachments error (334 + 156 views, no complete fix) and the Einstein Search Retriever error (about 2,000 views, known issue).

**B-07 · 28 Nov 2026 · Growth loop and keyword ownership.**
"Mujhe chahiye Salesforce + AI me ham hi ho jo lead kare... un saare questions ke answer dene hai jo bahar hote hai... ek setup banao jo apne aap chalta rahe, khud identify kare, kuch refactor kare." Targets the founder set for Google clicks: month 1: 50, month 2: 200, month 3: 500, month 4: 800, month 5 on: 1,000. Built `~/sfx-daily/growth/`: every Salesforce x AI phrasing from Google autocomplete, mapped to our pages, gaps clustered (Gemini), judged against who ranks now (ChatGPT), kept as a scored backlog. It runs weekly (`com.sfx.growth`, Monday 05:00) and reports to SFX Live. Focus: small, in-demand tools and tested answers, not volume.

**B-08 · 28 Nov 2026 · AI news: weekly only.**
"AI news nahi dalni that is fine, maybe 5 din me ek baar ya 1 week ki sabse badi khabrein." AI Daily stays off; the weekly issues carry the biggest stories. News is for readers who return, not the main source of search traffic.

**B-09 · 28 Nov 2026 · Our name in search results.**
"Site me kabhi recommendation aata hai na to apna naam to aana hi chahiye." Favicons at 48, 96 and 192 px plus `/favicon.ico` (Google needs a multiple of 48 px; the old icon was 64 px). The homepage WebSite and Organization schema carry `alternateName` and `sameAs`, so Google can show "SFX Support" as the site name.

**B-10 · 29 Nov 2026 · Training batch fee ₹7,999 -> ₹1,999 (first batch, test).**
"This is our first time na? let's drop the course price from 7999 to 1999... dekhte hai kitni request aati hai." After 6 days of Google Ads (₹436 spent, 21 clicks, 0 leads), the founder cut the 7 Dec batch fee to ₹1,999. The site, schema, lead payload, ad copy and sitelinks all say ₹1,999.

The same day these Ads changes were made in account 179-693-1578:
- Search partners and Display were turned off.
- 18 negative keywords were added (dumps, free, sfmc, cert maintenance, competitor names...).
- "Free", "community" and "Few Seats Left" were removed from the ad.
- The lead-form conversion now fires from the site.

Review lead count on 6 Dec, when the campaign ends.

## Review

**B-11 · 29 Nov 2026 · Claude does at most 30%; failures fix themselves.**
"Agar kuch bhi failed hota hai to Claude ko apne aap theek karna hai... you'll only consume 30 percent of the session tokens... apne task ko Antigravity ko dene ka plan karo." Gemini (Antigravity) is now the first reviewer for every push (`push-live.sh`), and ChatGPT still confirms. `~/sfx-hq/tools/healthcheck.py` runs hourly. On a failure, `autofix.py` tries a machine fix first, then a Gemini diagnosis, then a Claude fix. Claude runs only while its metered use stays under 30% of an estimated 5-hour session (`~/sfx-hq/budget.json`; the plan's own limit isn't visible to scripts, so the estimate can be changed there).

**B-12 · 29 Nov 2026 · Jobs run when the Mac is on, not at fixed clock times.**
"Jab bhi on ho tab post kar do, tab chalao, jab Mac chal raha ho... 6:30 ka timing zaroori thodi hai." The Mac is shut down or asleep at night. The daily post, both weekly news issues, growth, topic research and the visibility check now run once per day or week, whenever the Mac is on (`~/sfx-daily/catchup.py`, checked every 30 minutes and at login). A run blocked by an AI usage limit is retried up to 3 times, 90 minutes apart. Any other failure waits for the next day or week, so a blocked review never produces a second post the same day.

**B-13 · 29 Nov 2026 · A reviewer must give proof, and all findings at once.**
"Jo review kar raha ho wo proof bhi de... ChatGPT could ask Antigravity to get the proof... baar baar check karne ki zarurat hi na pade." Both reviewers list every issue in one pass. Each blocking finding carries proof: an official URL with a short quote, or the exact file:line with quoted text and the rule it breaks. When ChatGPT blocks, Gemini (Antigravity) checks each blocking finding and searches for proof itself. ChatGPT's FAIL stands only if at least one finding is proven. Unproven findings stay as warnings in `proof.md` in the gate report.

**B-15 · 14 Dec 2026 · The gate blocks only on real problems, and only on new text after round one.**
"Okay then fix that gate... you don't need to verify that much deep i think bro.. you should post them." From 2 to 13 Dec no post went live: PR #11 was blocked 5 times (25 findings fixed) and #12 6 times, because ChatGPT found new points in old text every round, mostly AEO shape, order and quote counts. Now (RULES 2.11) only wrong facts, broken code, steps or pages, SEO regressions, secrets and false SFX claims block; the rest are warnings. The proof check also judges the first reviewer's FAIL. From round two on a branch, it sees the previous report and the diff since that round, and only new lines or unfixed proven findings can block. Config steps for orgs we do not have may be published from official docs when the post says they were not run.

**R-01 · 27 Nov 2026 · Review like a real reader, again and again.**
"Review pe zyada dhyan do, chhoti chhoti cheezon pe... koi insaan kidhar rukta hai... koi book hai to usey refer karlo... fake na lage koi bhi review... har cheez review ho, baar baar."
Built `reader-review.py` and `REVIEW-reader.md`, based on Krug, Heath, Zinsser, Ogilvy, Butterick, *Refactoring UI* and NN/g. It scores 10 things including the exact point where readers stop. Any score under 7 blocks the push. Any fake-looking review or rating is a FAIL.

**R-02 · 27 Nov 2026 · Measure, don't guess.**
The reviewer judged font size from scaled-down screenshots and called 17px text "12px". It now receives the browser's real computed font sizes and contrast ratios.

**R-03 · 27 Nov 2026 · Stop point depends on the page type.**
A calculator succeeds when people get the answer and leave with a next step; an article succeeds when people read to the end. The rubric now says so.

**R-04 · 27 Nov 2026 · Instructions must be enforced, not remembered.**
"Jo bhi main instruction deta hoon kya tum uska check karte ho?" Honest answer: not all of them. They lived in Claude's memory and a few prompts, and ChatGPT and Gemini never saw most of them.
Now:
- They are written in `docs/RULES.md`, which every agent reads (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`).
- The machine-checkable ones run in `scripts/check-rules.py` on every push and in GitHub Actions before every deploy.
- The rest go to the gate and the reader review.

## Site structure

**S-01 · 27 Nov 2026 · `/interview-prep/` retired.**
"Isey hata hi dena chahiye." It had 0 clicks from 17 impressions in 90 days and duplicated `/salesforce-interview-questions/`. It now redirects there.

**S-02 · 27 Nov 2026 · Remove what nobody uses.**
"Jo use ke nahi hai..." Next up:
- `/Second-Generation-Packaging/` → `/salesforce-packaging/`;
- `/resources/` → `/learning/`;
- noindex `/login/`;
- decide on `/contributors/`.

**B-14 · 30 Nov 2026 · Service pages keep real contact buttons.** The founder, on the Jaipur page with plain-text numbers: "ye call to actions are not good". The "CTAs go to `/services/`" rule (2.1) is for posts. Service and landing pages keep clickable WhatsApp, Call and enquiry-form links (the Jaipur page shows them as buttons), never contact details as plain text only.

## Gate findings (kept here so they are not re-litigated)

**G-01 · 28 Nov 2026 · News pages emit no FAQ schema.** FAQ content is not shown on news issues, and Google's guidelines say structured data must describe visible content, so the FAQPage JSON-LD was removed from `news-post`.

**G-02 · 28 Nov 2026 · The 27 Nov AI Weekly keeps its 7 items.** It went live before the 8 to 12 item rule existed; the rule applies to new issues.

**G-03 · 28 Nov 2026 · Campaign and services pages are always dark.** Both layouts load `sfx-dark.css` last, so their text colours live there; `campaign.css` keeps the light defaults.

## AEO

**A-01 · 30 Nov 2026 · AEO rules (RULES section 7).**
The founder shared the Ahrefs AEO course ("jo ek ek point bola hai, usse apne model, pipelines aur checks mein update karo"). Done:
- `docs/RULES.md` section 7 (7.1 to 7.12);
- `scripts/check-rules.py`: R16 (new posts: `answer` 40 to 60 words, `last_modified_at`), R15 (robots.txt must not block AI crawlers), A-S4 (section leans on an earlier one);
- `REVIEW.md` AEO block and `prompt-fix.md` writing rules;
- `visibility/track.py` now also lists the pages AI cites instead of us (mention targets) and share of answers.
Human-only for now: Cloudflare AI-bot setting, GA4 AI channel group, "How did you hear about us" in forms, hallucinated-URL 404s (need analytics access).

**A-02 · 30 Nov 2026 · Checks are code first, AI second; no fake tools.**
"Kuch checks to automated hone chahiye... blog ka intent bata paye... apn kabhi koi tool fake nahi batayenge."
- `scripts/aeo_audit.py` (deterministic, no AI): classifies a post's intent and checks the structure it needs, answer-first openers, official sources, internal links that exist, tested claims, placeholders, staleness. `check-rules.py` runs it on posts dated 30 Nov 2026 or later; FAILs block.
- RULES 7.13 (no fake tools) and 7.14 (code audits before AI).
- 7.1 corrected: the site is on GitHub Pages and Cloudflare is DNS only, so Cloudflare's AI-bot robots feature does not apply.
- `topic-research.py` now asks for business value, difficulty, AI-answerable and format per topic, and sorts down topics an AI already fully answers (RULES 7.8).

### A-03 (2 Dec 2026): on-page basics and steady pace, from a second SEO video
- Took from the video only what a check can enforce: meta description, title length, one H1, internal links, and a steady posting pace (RULES 7.15, check-rules R17, aeo_audit O1-O4).
- Left out: SEMrush-style keyword filters (we have no paid keyword data; topic research keeps its own filter), humour in every post (wrong for technical readers), mass city pages, and the claim that AI SEO is the same as SEO (AI citation data says brand mentions and freshness matter separately, see A-01).
- Lighthouse is not installed here, so there is no Lighthouse check. The site is static on GitHub Pages; that part of the video is already true for us.

### A-04 (2 Dec 2026): a pasted third-party SEO report, checked against the live site
- Confirmed and fixed: homepage claimed "80+ curated questions", the interview page has 48 (index.html now says 48, R18 keeps it honest).
- Confirmed, not changed (they are strategy calls for the founder): the homepage H1 is a slogan; the homepage og:title was 86 characters against a 59-character title (shortened to match on 3 Dec 2026); the same FinalLogo OG image is used on most pages; `/services/` sprints are sections with anchors, not their own URLs; homepage meta keywords are ignored by Google.
- Wrong or already done in the report: robots.txt and sitemap.xml work (71 URLs, AI bots allowed); Organization schema with sameAs exists; the interview, apex-triggers, services and training pages already have FAQPage, TechArticle, BreadcrumbList, ProfessionalService or Course schema.
- Left alone on purpose: Travel Manager stays on this domain (founder decision, see project notes).

### A-05 (2 Dec 2026): Google's own guidance on AI features and on city pages, read from the source
- Sources read: Google Search Central "Optimizing for generative AI features" and "Spam policies" (doorway abuse, scaled content abuse).
- Google says AEO and GEO are SEO, not a separate trick. Its long-term factor is non-commodity content (first-hand, expert, tested). It says llms.txt, special markup, "chunking" and rewriting for AI do not help Google Search, and that manufactured mentions are not useful.
- What stays: 7.2 and 7.3 (answer first, sections that stand alone) stay as readability rules and for other AI engines, not as a claimed Google ranking factor. `llms.txt` stays (it neither helps nor hurts Search). 7.9 means real answers where people already ask, never manufactured mentions.
- City and service pages: Google names region or city pages that funnel to one place and "substantially similar pages" as doorway abuse, and many generated pages as scaled content abuse. So: one page per city or industry only when it has content that is true for that city or industry (real local facts, examples, prices, questions), a browsable hierarchy (services hub linking down), no extra domains or subdomains per city, and no more pages than we can make genuinely different. The Jaipur page is a real local page and stays.
- Found while checking: the Jaipur page was missing from sitemap.xml and not linked from the homepage. Fixed (RULES 7.17, check-rules R19, footer links).


### A-06 (4 Dec 2026): two posts held back from the push, to be restructured
- The reader review failed `/blog/salesforce-integration-retries-idempotency/` (source file `2026-10-28-salesforce-integration-timeout-duplicate-records.md`) and `/blog/salesforce-too-many-soql-queries-101/` because they were in the diff, only for one added related link each. Both have a real structure problem under rule 4.4 and D-09: the working code comes about 1,000 words after the answer, and the SOQL post has no short-answer box.
- Decision: those two files go back to their live text for this push, so the rest ships. The related links to `/governor-limits/` and `/integration-patterns/` come back with the restructure.
- To do (draft with Gemini and ChatGPT per the 30% rule): move the code up right after the causes, add the 40 to 60 word short answer, cut about 25% of the words, split sentences over 25 words, fix the mobile error code block, and check or delete the scheduled-Apex claim against the official limits page.


### A-07 (8 Dec 2026): Travel Manager moves to safarsync.com (founder decision, supersedes the A-04 line "Travel Manager stays on this domain")
- Founder decision, confirmed in chat on 8 Dec 2026: Travel Manager is now its own business at `safarsync.com` (domain bought, site live since 4 Dec). The old pages under `sfxsupport.com/travel-manager/` redirect there.
- Done: 16 old pages are minimal redirect pages (RULES 5.2: `layout: null`, `sitemap: false`, canonical + meta refresh + JS replace; `#demo` goes to `/book-demo/`). They and the stale `travel-manager/sitemap.xml` are out of the sitemap. Site links to Travel Manager (header, home, about, services, training, campaign layout) point at `https://safarsync.com/`; the GA4 `cta_click` event with target `travel_manager` still fires for those links (`assets/js/sfx-track.js`).
- Why: the same pages on two domains were duplicate content, and the older domain was the one Google trusted.
- Not changed: the app host `travel-manager.sfxsupport.com` (rebrand is a separate step), the layout `_layouts/travel-product.html` (no page uses it now), and any wording that still says "SFX Travel Manager".
- Stays on sfxsupport.com on purpose: `travel-manager/privacy.html`, the privacy policy page for the phone app (its URL goes into the Play Store listing, so it must not redirect). `travel-manager/sitemap.xml` now lists only that page.
