#!/usr/bin/env python3
"""SFX rules check: the founder's standing instructions as machine checks.

Every rule here is written down in docs/RULES.md (the "Checked by" column says check-rules).
Rules that need judgement (tone, readability, facts) are left to the review gate and the reader review.

  python3 scripts/check-rules.py --all            # whole site (GitHub Actions runs this before every deploy)
  python3 scripts/check-rules.py --diff BASE      # only lines added since BASE, plus WARN-level style checks

Exit 1 if any FAIL. WARNs are printed but do not block.
"""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "node_modules", "_site", ".jekyll-cache", "vendor", "scripts", "docs", "_drafts", ".github", "src"}
SKIP_FILES = {"AGENTS.md", "CLAUDE.md", "GEMINI.md", "README.md", "package-lock.json", "Gemfile.lock"}  # rule docs quote the banned words
TEXT_EXT = (".html", ".md", ".yml", ".yaml", ".txt", ".xml", ".json")
OK_PHONES = {"9414849173", "7611896026"}  # WhatsApp, calls

# (id, level, pattern, message, path filter)
RULES = [
    ("R1-no-free", "FAIL", r"(?i)\b(free forever|free community|community[- ]driven initiative|community initiative|non[- ]commercial|volunteer[- ]run|run by volunteers|in (my|our) personal capacity|100% free|always free)\b",
     "SFX is a paid business: no free/community/volunteer wording about SFX", None),
    ("R2-no-partner", "FAIL", r"(?i)(\b(SFX|SFX Support) (is|are) (an? )?(official |certified |registered )?(salesforce|anthropic|openai|google)[\w ]{0,20}partner|\b(official|certified|registered|authorised|authorized) (salesforce|anthropic|openai|google) (consulting )?partner\b(?! tier)|\bpartnered with (salesforce|anthropic|openai|google)\b)",
     "never claim to be a Salesforce/Anthropic/OpenAI/Google partner (saying 'not a ... partner' is fine)", None),
    ("R3-founder", "FAIL", r"Krrish Joshi", "the public founder/author is Abhay Nama", None),
    ("R4-no-tool-plug", "FAIL", r"(?i)(debug log analyzer|ask krrish)", "posts must solve the problem themselves, not point to SFX tools", r"^_posts/"),
    ("R5-retired-url", "FAIL", r"/interview-prep/", "/interview-prep/ is retired; link /salesforce-interview-questions/", r"^(?!interview-prep/)"),
    ("R6-no-vertex-links", "FAIL", r"vertexaisearch\.cloud\.google\.com", "Gemini grounding redirect links are not real sources", None),
    ("R7-personal-email", "FAIL", r"[A-Za-z0-9._%+-]+@(gmail|yahoo|hotmail|outlook)\.com", "no personal email addresses on the site", None),
    ("R8-secrets", "FAIL", r"(sk-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{35}|gh[pous]_[A-Za-z0-9]{30,}|xox[bp]-[A-Za-z0-9-]{20,})", "looks like an API key or token", None),
]
PARTNER_OK = re.compile(r"(?i)(not|isn't|is not|never|no)\b[^.]{0,40}partner|independent")
PHONE = re.compile(r"(?:tel:\+?(?:91)?|wa\.me/(?:91)?|api\.whatsapp\.com/send\?phone=(?:91)?)([6-9]\d{9})")

# WARN-level: style rules, checked on new lines only (--diff)
TELLS = ["delve", "paradigm shift", "unprecedented", "seamless", "robust", "leverage", "fast-paced", "game-changer",
         "game changer", "unlock the", "elevate", "empower", "cutting-edge", "revolutioniz", "in today's fast", "in today's world", "in today's digital", "it's not just",
         "harness the", "tapestry", "embark", "realm of", "pivotal", "synergy", "holistic", "transformative", "ever-evolving"]

def files_all():
    for d, dirs, fs in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith(".")]
        for f in fs:
            if f.endswith(TEXT_EXT) and f not in SKIP_FILES:
                p = os.path.join(d, f)
                yield os.path.relpath(p, ROOT), open(p, errors="ignore").read().split("\n")

def added_lines(base):
    out = subprocess.run(["git", "-C", ROOT, "diff", "-U0", f"{base}...HEAD"], capture_output=True, text=True).stdout
    cur, res = None, {}
    for line in out.split("\n"):
        if line.startswith("+++ "):
            cur = line[6:] if line.startswith("+++ b/") else None
        elif line.startswith("+") and cur and not line.startswith("+++"):
            res.setdefault(cur, []).append(line[1:])
    return res

def skip(path):
    parts = path.split("/")
    return any(p in SKIP_DIRS for p in parts[:-1]) or parts[-1] in SKIP_FILES or not path.endswith(TEXT_EXT + (".css",))

def front_matter(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    return (m.group(1), m.group(2)) if m else ("", text)

def check_news(path, text, issues):
    fm, body = front_matter(text)
    if "sfx_news: true" not in fm:
        return
    if "## Sources" not in body and len(re.findall(r"\]\(https?://(?!sfxsupport\.com)", body)) < 5:
        issues.append(("FAIL", path, 0, "R9-news-sources", "news posts end with a dated ## Sources list"))
    if re.search(r"^today:", fm, re.M) and not re.search(r"^series:.*Weekly", fm, re.M):
        for need, why in (("<!-- ai-panel -->", "daily issue needs the <!-- ai-panel --> marker after The story"),
                          ("## Do this", "daily issue needs a ## Do this section"),
                          ("## Quick hits", "daily issue needs ## Quick hits")):
            if need not in body:
                issues.append(("FAIL", path, 0, "R10-daily-format", why))
        if not re.search(r"^ai_question:", fm, re.M):
            issues.append(("FAIL", path, 0, "R10-daily-format", "daily issue needs an ai_question"))
        if re.search(r"(?im)^##\s*(faq|frequently asked)", body):
            issues.append(("FAIL", path, 0, "R10-daily-format", "no FAQ section in the body of a daily issue (FAQ lives in front matter only)"))

R13_FROM = "2026-11-29"

def check_topics(issues):
    """R13 (RULES 2.9): non-news posts from 29 Nov 2026 carry topic_research (evidence + 4 scores);
    of the latest three, at least one is new in the market."""
    posts = sorted(f for f in os.listdir(os.path.join(ROOT, "_posts")) if f.endswith(".md") and f[:10] >= R13_FROM)
    stamped = []
    for f in posts:
        fm, _ = front_matter(open(os.path.join(ROOT, "_posts", f)).read())
        if "sfx_news: true" in fm:
            continue
        path = "_posts/" + f
        m = re.search(r"^topic_research:\n((?:  .*\n?)+)", fm + "\n", re.M)
        if not m:
            issues.append(("FAIL", path, 0, "R13-topic-research", "post needs topic_research (evidence + demand/ai_fit/gap/timely scores), RULES 2.9"))
            continue
        blk = m.group(1)
        src = re.search(r'^  source:\s*"?([A-Za-z][\w-]*)"?\s*$', blk, re.M)
        nm = re.search(r"^  new_market:\s*(true|false)\s*$", blk, re.M)
        scores_ok = all(re.search(r'"?%s"?:\s*\d' % k, blk) for k in ("demand", "ai_fit", "gap", "timely"))
        ev_items = re.findall(r'^    - \s*"?(.*?)"?\s*$', blk, re.M)
        ev_ok = bool(ev_items) and all(len(x.strip()) >= 8 for x in ev_items)
        missing = [n for n, ok in (("source", src), ("new_market (true/false)", nm), ("all four scores", scores_ok),
                                   ("non-empty evidence items", ev_ok)) if not ok]
        if missing:
            issues.append(("FAIL", path, 0, "R13-topic-research", "topic_research is missing: " + ", ".join(missing)))
            continue
        stamped.append((path, nm.group(1) == "true"))
    if len(stamped) >= 3:
        new = sum(1 for _, n in stamped if n)
        if new * 3 < len(stamped):
            issues.append(("FAIL", stamped[-1][0], 0, "R13-topic-research",
                           f"only {new} of {len(stamped)} posts since {R13_FROM} are new in the market; at least a third must be (RULES 2.9)"))
        if not any(n for _, n in stamped[-3:]):
            issues.append(("FAIL", stamped[-1][0], 0, "R13-topic-research", "of the latest three posts, at least one must be new in the market (RULES 2.9)"))

def scan(path, lines, issues):
    for rid, lvl, pat, msg, pfilter in RULES:
        if pfilter and not re.search(pfilter, path):
            continue
        rx = re.compile(pat)
        for i, l in enumerate(lines, 1):
            if rx.search(l):
                if rid == "R2-no-partner" and PARTNER_OK.search(l):
                    continue
                if rid == "R8-secrets" and re.search(r"apiKey:\s*\"AIza", l) and "firebase" in "\n".join(lines).lower():
                    continue  # Firebase web config keys are public by design (access is enforced by Firebase rules)
                issues.append((lvl, path, i, rid, msg + f"  | {l.strip()[:110]}"))
    for i, l in enumerate(lines, 1):
        if re.search(r"tel:\+?(91)?-?9414849173", l) or re.search(r'tel:\+?917611896026"[^>]*>(?:(?!</a>).)*9414849173', l):
            issues.append(("FAIL", path, i, "R12-call-number", "call links (tel:) must use 7611896026; 9414849173 is WhatsApp only"))
        for num in PHONE.findall(l):
            if num not in OK_PHONES:
                issues.append(("FAIL", path, i, "R11-phone", f"phone {num} is not SFX's (WhatsApp 9414849173, calls 7611896026)"))

def style_warns(path, lines, issues):
    joined = "\n".join(lines)
    if path.endswith(".css"):
        for i, l in enumerate(lines, 1):
            sel = l.split("{")[0]
            for px in ([] if re.search(r"(\bi\b|code|::?before|::?after)", sel) and "content:\"0\"" not in l else re.findall(r"font(?:-size)?\s*:[^;]*?\b(\d+(?:\.\d+)?)px", l)):
                if float(px) < 14:
                    issues.append(("WARN", path, i, "D1-min-font", f"{px}px text; minimum is 14px (body 16-18px)"))
            if re.search(r"(^|[;{\s])color\s*:\s*#[3-6][0-9a-f]{2}([0-9a-f]{3})?\b", l, re.I):
                issues.append(("WARN", path, i, "D2-contrast", "dark-grey text colour; on black it fails contrast (use #a1a1a1 or lighter)"))
        return
    low = joined.lower()
    for t in TELLS:
        if t in low:
            issues.append(("WARN", path, 0, "W1-machine-tell", f"'{t}' reads like machine writing"))
    if "—" in joined:
        issues.append(("WARN", path, 0, "W2-em-dash", f"{joined.count('—')} em dashes; use a comma, colon or full stop"))
    if re.search(r"^layout:\s*HomePageFinalTest", joined, re.M):
        issues.append(("WARN", path, 0, "D3-old-theme", "new/changed page on the starfield layout; use layout: default + body_class: sfx-clean"))
    if re.search(r"^show_hero:\s*true", joined, re.M):
        issues.append(("WARN", path, 0, "D4-hero", "hero banner on: the gate never sees images, so a human must look at it"))

# R14 (B-14, RULES 2.1): service and landing pages keep real contact buttons, never plain-text-only contacts.
CONTACT_PAGES = ["salesforce-ai-company-jaipur/index.html", "_includes/services-enquire.html"]  # the include is on /services/ and every service page
CONTACT_NEEDS = [(r'href="https://wa\.me/919414849173', "a WhatsApp button (wa.me/919414849173)"),
                 (r'href="tel:\+917611896026"', "a Call button (tel:+917611896026)"),
                 (r'(href="[^"]*#enquire"|services-enquire\.html|<form)', "an enquiry-form link or the form")]

def check_contact(issues):
    for path in CONTACT_PAGES:
        if not os.path.exists(path):
            continue
        text = open(path, encoding="utf-8").read()
        for pat, what in CONTACT_NEEDS:
            if not re.search(pat, text):
                issues.append(("FAIL", path, 0, "R14-contact-buttons", f"service page is missing {what} (RULES 2.1, B-14)"))

AEO_FROM = "2026-11-30"  # RULES section 7: posts dated on/after this carry the AEO structure
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended"]
BACK_REF = re.compile(r"(?i)\b(as (mentioned|discussed|described|shown|noted) (above|earlier|before|previously)|see the (previous|above|earlier) section|in the previous section|as we saw (above|earlier))\b")

def check_aeo(issues):
    """R15 (RULES 7.1): robots.txt must not block AI crawlers (FAIL).
    R16 (RULES 7.2): new posts need a 40-60 word `answer` (FAIL); sections must not lean on earlier ones (WARN)."""
    rp = os.path.join(ROOT, "robots.txt")
    if os.path.exists(rp):
        groups, agents, rules = [], [], []
        for raw in open(rp, errors="ignore").read().split("\n"):
            line = raw.split("#")[0].strip()
            if not line:
                continue
            k, _, v = line.partition(":")
            k, v = k.strip().lower(), v.strip()
            if k == "user-agent":
                if rules:
                    groups.append((agents, rules)); agents, rules = [], []
                agents.append(v)
            elif k in ("allow", "disallow"):
                rules.append((k, v))
        groups.append((agents, rules))
        for bot in AI_BOTS:
            # the group that names the bot wins over the `*` group (robots.txt rule)
            named = [r for a, r in groups if any(x.lower() == bot.lower() for x in a)]
            star = [r for a, r in groups if "*" in a]
            rls = (named or star or [[]])[0]
            allows_all = ("allow", "/") in rls
            blocked = any(k == "disallow" and v and "/blog/".startswith(v.split("*")[0].rstrip("$")) for k, v in rls)
            if blocked and not allows_all:
                issues.append(("FAIL", "robots.txt", 0, "R15-ai-crawlers", f"{bot} is blocked from the site or /blog/; AI engines cannot read or cite us (RULES 7.1)"))
    pdir = os.path.join(ROOT, "_posts")
    if not os.path.isdir(pdir):
        return
    # R17 (RULES 7.15): publish at a steady pace; a burst of posts on one day reads as a spike
    per = {}
    for f in os.listdir(pdir):
        if f.endswith(".md") and f[:10] >= AEO_FROM:
            per[f[:10]] = per.get(f[:10], 0) + 1
    for d, n in sorted(per.items()):
        if n > 5:
            issues.append(("FAIL", "_posts", 0, "R17-cadence", f"{n} posts dated {d}; keep a steady pace, at most 5 a day (RULES 7.15)"))
        elif n > 3:
            issues.append(("WARN", "_posts", 0, "R17-cadence", f"{n} posts dated {d}; more than 3 a day reads as a spike (RULES 7.15)"))
    try:
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import aeo_audit
        known = aeo_audit.site_paths()
    except Exception:
        known = None
    for f in sorted(os.listdir(pdir)):
        if not f.endswith(".md") or f[:10] < AEO_FROM:
            continue
        path = "_posts/" + f
        fm, body = front_matter(open(os.path.join(pdir, f), errors="ignore").read())
        if re.search(r"^sfx_news:\s*true", fm, re.M):
            continue
        m = re.search(r'^answer:\s*(?:"(.*?)"|(.+))\s*$', fm, re.M)
        words = len((m.group(1) or m.group(2) or "").split()) if m else 0
        if not 40 <= words <= 60:
            issues.append(("FAIL", path, 0, "R16-aeo-answer", f"`answer` front matter must be 40 to 60 words and stand alone (has {words}); RULES 7.2"))
        if not re.search(r"^last_modified_at:", fm, re.M):
            issues.append(("FAIL", path, 0, "R16-aeo-answer", "last_modified_at is missing (freshness signal, RULES 7.5)"))
        # deterministic content audit (scripts/aeo_audit.py): intent structure, answer-first, official sources, working links, claims
        try:
            sys.path.insert(0, os.path.join(ROOT, "scripts"))
            import aeo_audit
            for fd in aeo_audit.audit(os.path.join(pdir, f), known)["findings"]:
                issues.append((fd["level"], path, 0, "A-" + fd["rule"], fd["message"]))
        except Exception as e:  # a broken audit must never hide behind a pass
            issues.append(("FAIL", path, 0, "A-audit-crashed", f"aeo_audit.py failed: {e}"))


def check_claims(issues):
    """R18 (RULES 7.13, 7.16): a number the homepage claims must match what the site really has.
    index.html is not processed by Jekyll, so the count is written by hand and checked here."""
    try:
        home = open(os.path.join(ROOT, "index.html"), errors="ignore").read()
        data = open(os.path.join(ROOT, "_data", "interview_questions.yml"), errors="ignore").read()
    except OSError:
        return
    have = len(re.findall(r"(?m)^- id:", data))
    m = re.search(r"(\d+)(\+?)\s+curated questions", home)
    if m and have:
        claim = int(m.group(1))
        if claim > have or (not m.group(2) and claim != have):
            issues.append(("FAIL", "index.html", 0, "R18-claim", f"homepage says {m.group(1)}{m.group(2)} curated questions but the interview page has {have} (RULES 7.13, 7.16)"))


def check_sitemap(issues):
    """R19 (RULES 7.17): the pages that bring clients must be in sitemap.xml, or Google is never told about them."""
    try:
        sm = open(os.path.join(ROOT, "sitemap.xml"), errors="ignore").read()
    except OSError:
        return
    for path in ("/services/", "/salesforce-ai-company-jaipur/", "/salesforce-interview-questions/", "/agentforce-pricing-calculator/", "/salesforce-training/"):
        if os.path.isdir(os.path.join(ROOT, path.strip("/"))) and path not in sm and path.strip("/") not in sm:
            issues.append(("FAIL", "sitemap.xml", 0, "R19-sitemap", f"{path} is not in sitemap.xml; search engines are not told about it (RULES 7.17)"))


def main():
    a = sys.argv[1:]
    issues = []
    if a[:1] == ["--diff"] and len(a) > 1:
        for path, lines in added_lines(a[1]).items():
            if skip(path):
                continue
            if not path.endswith(".css"):
                scan(path, lines, issues)
            style_warns(path, lines, issues)
            full = os.path.join(ROOT, path)
            if path.startswith("_posts/") and os.path.exists(full):
                check_news(path, open(full).read(), issues)
    elif a[:1] == ["--all"]:
        for path, lines in files_all():
            scan(path, lines, issues)
            if path.startswith("_posts/"):
                check_news(path, "\n".join(lines), issues)
    else:
        print(__doc__); return 2
    check_topics(issues)
    check_contact(issues)
    check_aeo(issues)
    check_claims(issues)
    check_sitemap(issues)
    fails = [x for x in issues if x[0] == "FAIL"]
    for lvl, path, line, rid, msg in sorted(issues, key=lambda x: (x[0] != "FAIL", x[1], x[2])):
        print(f"{lvl} {path}:{line} [{rid}] {msg}")
    print(f"rules check: {len(fails)} FAIL, {len(issues) - len(fails)} WARN (rules: docs/RULES.md)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
