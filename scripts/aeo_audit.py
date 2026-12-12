#!/usr/bin/env python3
"""SFX AEO audit: deterministic checks on a blog post. No AI, no network, same answer every run.

  python3 scripts/aeo_audit.py _posts/2026-11-29-x.md      # one post, human readable
  python3 scripts/aeo_audit.py --all                       # report on every post (markdown), never fails
  python3 scripts/aeo_audit.py --json _posts/x.md          # machine readable

It does two things:
  1. Intent: classifies what the post is (error-fix, how-to, comparison, listicle, explainer, interview, checklist)
     from its title, headings and body, then checks the post has the structure that intent needs
     (a comparison without a table, an error post without the exact error block, a how-to without numbered steps ...).
  2. Structure (RULES section 7): answer-first sections, sections that stand alone, entity and number density,
     official sources, working internal links, freshness.

check-rules.py imports `audit()` and turns FAIL findings into a blocked push for posts dated 30 Nov 2026 or later.
Levels: FAIL = broken for readers or for AI (blocks), WARN = fix when you can (reported, never blocks).
"""
import json, os, re, sys, datetime as dt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

OFFICIAL = ("developer.salesforce.com", "help.salesforce.com", "architect.salesforce.com", "trailhead.salesforce.com",
            "salesforce.com", "docs.anthropic.com", "platform.claude.com", "platform.openai.com", "developers.openai.com",
            "ai.google.dev", "cloud.google.com", "github.com/forcedotcom", "github.com/salesforce", "modelcontextprotocol.io",
            "learn.microsoft.com", "code.claude.com", "docs.github.com", "owasp.org", "rfc-editor.org")
ENTITIES = ["Agentforce", "Prompt Builder", "Models API", "Data Cloud", "Named Credential", "External Credential", "Apex", "SOQL", "SOSL",
            "Flow", "LWC", "Lightning", "Einstein", "Trust Layer", "MCP", "Flex Credits", "Queueable", "Batch Apex", "Platform Event",
            "Permission Set", "Sharing", "Governor", "Salesforce CLI", "sf CLI", "SFDX", "REST", "Bulk API", "Pub/Sub", "OAuth"]
BACKSTORY = re.compile(r"(?i)^(in (today|recent|the past|this)|over the (past|last)|before we|let'?s (start|dive|begin|look)|"
                       r"if you('ve| have) (ever|been)|have you ever|when (it comes to|working with)|(it is|it's) (no secret|well known)|"
                       r"welcome to|this (guide|post|article|section) (will|covers|explains|shows))")
BACKREF = re.compile(r"(?i)\b(as (mentioned|discussed|described|shown|noted|we saw) (above|earlier|before|previously)|"
                     r"see the (previous|above|earlier) section|in the previous section)\b")
FILLER = re.compile(r"(?i)\b(delve|seamless|robust|leverage|game[- ]changer|cutting-edge|unlock the|in today's fast)\b")


def split_fm(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    return (m.group(1), m.group(2)) if m else ("", text)


def fm_get(fm, key):
    m = re.search(rf"^{key}:\s*(?:\"(.*?)\"|'(.*?)'|(.*?))\s*$", fm, re.M)
    return (m.group(1) or m.group(2) or m.group(3) or "").strip() if m else ""


def sections(body):
    """[(h2 title, text under it)] ; the text before the first H2 is ('', intro)."""
    # a "## " line inside a fenced code block is a shell comment, not a heading: hide it from the split
    masked, fence = [], False
    for line in body.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        masked.append("\x00" + line if fence and line.startswith("#") else line)
    parts = re.split(r"(?m)^##\s+(.+?)\s*(?:\{:.*?\})?\s*$", "\n".join(masked))
    parts = [x.replace("\x00", "") for x in parts]
    out = [("", parts[0])]
    for i in range(1, len(parts), 2):
        out.append((re.sub(r"\s*\{[:#].*?\}\s*$", "", parts[i]).strip(), parts[i + 1] if i + 1 < len(parts) else ""))
    return out


def prose(text):
    """Text without fenced code, tables, list markers and liquid/kramdown noise."""
    t = re.sub(r"```.*?```", " ", text, flags=re.S)
    t = re.sub(r"(?m)^\s*\|.*$", " ", t)
    t = re.sub(r"\{[:%].*?[:%]?\}", " ", t)
    t = re.sub(r"(?m)^\s*(?:[-*]|\d+\.)\s+", "", t)
    return t.strip()


def first_sentence(text):
    p = next((x.strip() for x in re.split(r"\n\s*\n", prose(text)) if x.strip() and not x.strip().startswith(("#", "<", "!["))), "")
    m = re.match(r"(.+?[.!?])(\s|$)", p, re.S)
    return (m.group(1) if m else p).replace("\n", " ")


def classify(title, h2s, body):
    """Returns (intent, evidence). Order matters: the most specific signal wins."""
    t = title.lower()
    heads = " ".join(h2s).lower()
    if re.search(r"\binterview\b", t):
        return "interview", "title says interview"
    if re.search(r"\b(vs\.?|versus)\b|difference between|compar|\b[\w@]+ or [\w@]+\?", t):
        return "comparison", "title compares options"
    if re.match(r"^\s*(best|top)\b|\b(best|top)\s+\d+\b|\b\d+\s+(best|ways|tips|tools|mistakes|patterns|examples)\b", t):
        return "listicle", "title is a ranked list"
    if re.search(r"(?m)^```text\n[^\n]*(exception|error|limit|failed|invalid|cannot|unable|required_field|insufficient)", body, re.I) or \
       re.search(r"\b(error|exception|limitexception|failed|fix|cannot|unable|not working|too many)\b", t):
        return "error-fix", "title or first block carries an error"
    if re.search(r"\b(checklist|cheat ?sheet|runbook)\b", t):
        return "checklist", "title says checklist or runbook"
    if re.match(r"^\s*(how (to|do|can)|set ?up|build|create|call|connect|deploy|migrate|use)\b", t):
        return "how-to", "title is a task"
    if re.match(r"^\s*(what (is|are|does)|why|when)\b|\bexplained\b|\bguide\b", t):
        return "explainer", "title asks or explains"
    if re.search(r"\b(vs\.?|versus)\b", heads):
        return "comparison", "headings compare options"
    return "explainer", "no stronger signal"


def needs(intent, body, sec):
    """Structure each intent must have. Returns list of (level, rule, message)."""
    f = []
    has_table = bool(re.search(r"(?m)^\s*\|.+\|\s*\n\s*\|[\s:|-]+\|", body))
    has_code = "```" in body
    numbered = len(re.findall(r"(?m)^\s*\d+\.\s+\S", body))
    if intent == "comparison" and not has_table:
        f.append(("FAIL", "I1-comparison-table", "comparison post has no table; AI engines and readers both look for the side-by-side (RULES 7.6)"))
    if intent == "listicle" and len([1 for h, _ in sec if h]) + numbered < 4:
        f.append(("FAIL", "I2-listicle-items", "listicle has fewer than 4 items (H2s or numbered entries)"))
    if intent == "error-fix":
        if not re.search(r"(?m)^```text\n", body):
            f.append(("FAIL", "I3-error-block", "error post must show the exact error in a ```text block (RULES 2.1)"))
        if not has_code:
            f.append(("FAIL", "I3-error-code", "error post has no code or metadata block; the post must solve the problem itself (RULES 2.1)"))
    if intent == "how-to" and numbered < 3:
        f.append(("FAIL", "I4-steps", "how-to post needs numbered steps (3 or more)"))
    if intent == "interview" and len(re.findall(r"(?mi)^#{2,3}\s+.*\?\s*(\{:.*\})?$", body)) < 5:
        f.append(("WARN", "I5-questions", "interview post should have 5 or more question headings"))
    if intent == "checklist" and len(re.findall(r"(?m)^\s*(?:[-*]|\d+\.)\s+(?:\[[ x]\]\s*)?\S", body)) < 6:
        f.append(("WARN", "I6-checklist-items", "checklist has fewer than 6 items"))
    return f


def site_paths():
    """All URL paths the site serves, so internal links can be checked."""
    paths = {"/"}
    for d, dirs, fs in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in {".git", "node_modules", "_site", "vendor", ".bundle", "scripts", "docs"} and not x.startswith(".")]
        for f in fs:
            full = os.path.join(d, f)
            rel = os.path.relpath(full, ROOT)
            if f.endswith((".md", ".html")):
                fm, _ = split_fm(open(full, errors="ignore").read())
                pl = fm_get(fm, "permalink")
                if pl:
                    paths.add(pl.rstrip("/") + "/")
                    paths.add(pl)
                elif f in ("index.html", "index.md") and not rel.startswith("_"):
                    paths.add("/" + os.path.dirname(rel) + "/" if os.path.dirname(rel) else "/")
                elif not rel.startswith("_") and f.endswith(".html"):
                    paths.add("/" + rel[:-5] + "/")
                    paths.add("/" + rel)
            elif not rel.startswith("_"):
                paths.add("/" + rel)
    return paths


REFERENCE = re.compile(r"(?i)^(official |further |related |more )?(sources|references|reading|errors|links|resources)\b|^solution kit|^faq|^frequently|^quick (revision|reference)|^final .*checklist")


def is_official(url):
    """True when the URL's host (not just any part of the URL) belongs to an official source."""
    from urllib.parse import urlparse
    u = urlparse(url)
    host, path = (u.netloc or "").lower().split(":")[0], u.path or ""
    for o in OFFICIAL:
        dom, _, pre = o.partition("/")
        pp = "/" + pre.lower()
        if (host == dom or host.endswith("." + dom)) and (not pre or path.lower() == pp or path.lower().startswith(pp + "/")):
            return True
    return False


def audit(path, known=None):
    text = open(path, errors="ignore").read()
    fm, body = split_fm(text)
    findings = []
    add = lambda lvl, rule, msg: findings.append({"level": lvl, "rule": rule, "message": msg})
    title = fm_get(fm, "title")
    sec = sections(body)
    h2s = [h for h, _ in sec if h]
    intent, why = classify(title, h2s, body)

    # structure the intent needs
    for lvl, rule, msg in needs(intent, body, sec):
        add(lvl, rule, msg)

    # answer-first: every H2 opens with the answer, not backstory, and the first sentence is short enough to quote
    for h, t in sec[1:]:
        if REFERENCE.search(h):
            continue
        s = first_sentence(t)
        if not s:
            add("WARN", "S1-empty-section", f"H2 '{h[:50]}' has no opening sentence")
            continue
        if BACKSTORY.search(s):
            add("WARN", "S2-backstory-opener", f"H2 '{h[:40]}' opens with backstory: \"{s[:70]}\"")
        elif len(s.split()) > 40:
            add("WARN", "S3-long-opener", f"H2 '{h[:40]}' opens with a {len(s.split())}-word sentence; lead with a 1-2 sentence answer (RULES 7.2)")
    # sections stand alone
    for i, line in enumerate(body.split("\n"), 1):
        if BACKREF.search(line):
            add("WARN", "S4-not-atomic", f"line {i} leans on an earlier section: \"{line.strip()[:70]}\" (RULES 7.3)")
    # entities and numbers: a section with neither is probably vague
    vague = []
    for h, t in sec[1:]:
        if REFERENCE.search(h):
            continue
        p = prose(t)
        if len(p.split()) >= 80 and not re.search(r"\d", p) and not any(e.lower() in p.lower() for e in ENTITIES):
            vague.append(h[:40])
    if vague:
        add("WARN", "S5-vague", f"{len(vague)} section(s) with no number and no named entity: {', '.join(vague[:3])} (RULES 7.4)")
    # official sources
    nocode = re.sub(r"`[^`\n]*`", " ", re.sub(r"```.*?```", " ", body, flags=re.S))
    links = re.findall(r"\]\((https?://[^)\s]+)\)", body) + re.findall(r'href="(https?://[^"]+)"', body)
    if not any(is_official(u) for u in links):
        add("FAIL", "T1-official-source", "no link to an official source (Salesforce, vendor or standards docs); RULES 2.3, 2.8")
    if any("vertexaisearch" in u for u in links):
        add("FAIL", "T2-redirect-source", "grounding redirect link used as a source (RULES 2.8)")
    # internal links must exist (a dead link is a dead site for the reader)
    known = known if known is not None else site_paths()
    for u in set(re.findall(r"\]\((/[^)\s#?]*)", nocode) + re.findall(r'href="(/[^"#?\s]*)', nocode)):
        if "{" in u or u.startswith("//"):
            continue
        n = u if u.endswith("/") or "." in os.path.basename(u) else u + "/"
        if u not in known and n not in known and u.rstrip("/") + "/" not in known:
            add("FAIL", "L1-broken-link", f"internal link {u} does not exist on the site")
    # trust: claimed tested code needs the record (RULES 2.2); never promise what is not there
    if re.search(r"(?i)\b((this|the|our) (code|class|trigger|flow|example|solution|fix) (was|has been|is) (tested|verified|run)|(i|we) (tested|verified|ran) (it|this|the))\b", body) and not fm_get(fm, "tested_on"):
        add("FAIL", "T3-tested-claim", "post says the code was tested but front matter has no tested_on (RULES 2.2)")
    if re.search(r"(?i)\b(coming soon|under construction|launching soon|stay tuned)\b", body):
        add("FAIL", "T4-placeholder", "placeholder wording: no tool, page or feature is announced before it works (RULES 5.3, 7.13)")
    # on-page basics (RULES 7.15): what a search result and a reader see first
    new_post = fm_get(fm, "date")[:10] >= "2026-11-30"
    must = "FAIL" if new_post else "WARN"
    desc = fm_get(fm, "description")
    if not desc:
        add(must, "O1-no-description", "front matter has no `description` (the meta description shown in search results)")
    elif not 70 <= len(desc) <= 160:
        add("WARN", "O1-description-length", f"description is {len(desc)} characters; keep it 70 to 160 so it is not cut in results")
    st = fm_get(fm, "seo_title") or title
    if len(st) > 65:
        add("WARN", "O2-title-length", f"search title is {len(st)} characters; keep it near 60 so it is not cut in results")
    if re.search(r"(?m)^# [^#]", re.sub(r"```.*?```", "", body, flags=re.S)):
        add(must, "O3-extra-h1", "body has its own H1; the layout already renders the title as the one H1")
    inner = {u for u in re.findall(r"\]\((/[^)\s#?]*)", nocode) + re.findall(r'href="(/[^"#?\s]*)', nocode) if "{" not in u and not u.startswith("//") and "." not in os.path.basename(u.rstrip("/"))}
    if len(inner) < 3:
        add("WARN", "O4-few-internal-links", f"{len(inner)} internal link(s); link to 3 or more related pages so readers and crawlers keep going")
    # freshness
    lm = fm_get(fm, "last_modified_at")[:10] or fm_get(fm, "date")[:10]
    if lm:
        try:
            age = (dt.date.today() - dt.date.fromisoformat(lm)).days
            if age > 90:
                add("WARN", "F1-stale", f"last modified {age} days ago; AI engines favour fresher pages, refresh with real changes (RULES 7.5)")
        except ValueError:
            pass
    if FILLER.search(body):
        add("WARN", "W1-filler", "machine-sounding filler word found (RULES 2.5)")
    wc = len(prose(body).split())
    return {"path": os.path.relpath(path, ROOT), "title": title, "modified": lm, "permalink": fm_get(fm, "permalink"), "intent": intent, "intent_why": why, "words": wc,
            "sections": len(h2s), "findings": findings}


def show(r):
    fails = sum(f["level"] == "FAIL" for f in r["findings"])
    print(f"{r['path']}\n  intent: {r['intent']} ({r['intent_why']}) · {r['words']} words · {r['sections']} sections · {fails} FAIL, {len(r['findings']) - fails} WARN")
    for f in sorted(r["findings"], key=lambda x: x["level"] != "FAIL"):
        print(f"  {f['level']} [{f['rule']}] {f['message']}")


def main():
    a = sys.argv[1:]
    as_json = "--json" in a
    a = [x for x in a if x != "--json"]
    if a[:1] == ["--all"]:
        known = site_paths()
        posts = sorted(os.path.join(ROOT, "_posts", f) for f in os.listdir(os.path.join(ROOT, "_posts")) if f.endswith(".md"))
        rs = [audit(p, known) for p in posts]
        if as_json:
            print(json.dumps(rs)); return 0
        print(f"# AEO audit, {dt.date.today()}: {len(rs)} posts\n")
        by = {}
        for r in rs:
            by[r["intent"]] = by.get(r["intent"], 0) + 1
        print("Intents: " + ", ".join(f"{k} {v}" for k, v in sorted(by.items(), key=lambda x: -x[1])) + "\n")
        rules = {}
        for r in rs:
            for f in r["findings"]:
                rules.setdefault((f["level"], f["rule"]), []).append(r["path"])
        for (lvl, rule), ps in sorted(rules.items(), key=lambda x: (x[0][0] != "FAIL", -len(x[1]))):
            print(f"- {lvl} {rule}: {len(ps)} post(s)")
        print()
        for r in sorted(rs, key=lambda r: -sum(f["level"] == "FAIL" for f in r["findings"])):
            if r["findings"]:
                show(r)
        return 0
    if not a:
        print(__doc__); return 2
    r = audit(a[0])
    print(json.dumps(r, indent=1) if as_json else "", end="")
    if not as_json:
        show(r)
    return 1 if any(f["level"] == "FAIL" for f in r["findings"]) else 0


if __name__ == "__main__":
    sys.exit(main())
