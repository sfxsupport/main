#!/usr/bin/env python3
"""Turn the "Solution kit" of each tested post into a drop-in SFDX project.

  python3 scripts/extract_kits.py OUT_DIR            # writes OUT_DIR/solutions/<slug>/ and OUT_DIR/INDEX.json
  python3 scripts/extract_kits.py OUT_DIR --post _posts/x.md

Honest by construction (RULES 7.13): a post becomes a solution only if
  - its front matter has `tested_on` (we ran it, RULES 2.2),
  - its Solution kit lists force-app files, and EVERY listed Apex class/trigger is found as a code block in the post,
  - an apiVersion is known.
Anything else is skipped and reported, never guessed. Validation is a separate step: before anything is published, the output is run through the check-only deploy and tests
of the salesforce-solutions repository (its tools/validate.sh, against the dummy org). This script does not run it.
"""
import json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def split_fm(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    return (m.group(1), m.group(2)) if m else ("", text)


def fm_get(fm, key):
    m = re.search(rf"^{key}:\s*(?:\"(.*?)\"|'(.*?)'|(.*?))\s*$", fm, re.M)
    return (m.group(1) or m.group(2) or m.group(3) or "").strip() if m else ""


def fences(body):
    return re.findall(r"```([a-zA-Z]*)\n(.*?)```", body, re.S)


def extract(post):
    text = open(post, errors="ignore").read()
    fm, body = split_fm(text)
    slug = fm_get(fm, "permalink").strip("/").split("/")[-1] or os.path.basename(post)[11:-3]
    info = {"slug": slug, "post": fm_get(fm, "permalink"), "title": fm_get(fm, "title"), "tested_on": fm_get(fm, "tested_on")}
    if not info["tested_on"]:
        return None, info, "no tested_on in front matter (not run by us, RULES 2.2)"
    m = re.search(r"(?m)^##\s+Solution kit.*?$(.*?)(?=^##\s|\Z)", body, re.S | re.M)
    if not m:
        return None, info, "no Solution kit section"
    kit = m.group(1)
    listed = []
    for lang, code in fences(kit):
        if lang == "text" and "force-app/" in code:
            listed = [l.strip() for l in code.split("\n") if l.strip().startswith("force-app/")]
            break
    if not listed:
        return None, info, "Solution kit lists no force-app files"
    api = re.search(r"API\s+(\d{2}\.\d)", info["tested_on"]) or re.search(r"<apiVersion>(\d{2}\.\d)</apiVersion>", kit)
    if not api:
        return None, info, "no apiVersion known"
    api = api.group(1)
    blocks = fences(body)
    files, missing = {}, []
    for path in listed:
        base = os.path.basename(path)
        if base.endswith((".cls-meta.xml", ".trigger-meta.xml")):
            kind = "ApexTrigger" if base.endswith(".trigger-meta.xml") else "ApexClass"
            files[path] = (f'<?xml version="1.0" encoding="UTF-8"?>\n<{kind} xmlns="http://soap.sforce.com/2006/04/metadata">\n'
                           f"    <apiVersion>{api}</apiVersion>\n    <status>Active</status>\n</{kind}>\n")
            continue
        name, ext = os.path.splitext(base)
        if ext == ".cls":
            pat = re.compile(rf"\b(class|interface|enum)\s+{re.escape(name)}\b")
        elif ext == ".trigger":
            pat = re.compile(rf"\btrigger\s+{re.escape(name)}\s+on\b")
        else:
            missing.append(path); continue
        cands = [c for lang, c in blocks if lang in ("apex", "java", "") and pat.search(c)]
        if not cands:
            missing.append(path); continue
        files[path] = cands[-1].rstrip("\n") + "\n"  # the fixed version comes after the bad pattern
        if len(cands) > 1:
            info.setdefault("notes", []).append(f"{base}: {len(cands)} code blocks match, took the last (fixed) one")
    if missing:
        return None, info, "kit files not found as code blocks in the post: " + ", ".join(missing)
    raw = set(re.findall(r"--tests\s+([A-Za-z0-9_,]+)", kit)) | {os.path.splitext(os.path.basename(p))[0] for p in listed if p.endswith("Test.cls")}
    tests = sorted({t for x in raw for t in x.split(",") if t})
    if not tests:
        return None, info, "kit has no test class, so there is nothing to run (RULES 2.2)"
    info.update({"api": api, "files": list(files), "tests": tests})
    return files, info, None


def readme(info):
    tests = " ".join("--tests " + t for t in info["tests"])  # sf wants the flag repeated, not comma-joined
    return f"""# {info['title']}

Working code from the SFX guide: https://sfxsupport.com{info['post']}

**Tested on:** {info['tested_on']}

## Files

{chr(10).join('- `' + f + '`' for f in info['files'])}

## Deploy and test

From this folder, with Salesforce CLI and an authenticated Developer Edition or sandbox org:

```bash
sf project deploy start --source-dir force-app --target-org my-dev-org --test-level RunSpecifiedTests {tests} --wait 10
```

Run it in a Developer Edition org or sandbox first, never straight in production. Replace `my-dev-org` with your org alias.

Independent code from SFX Support, not affiliated with or endorsed by Salesforce. Licence: see the LICENSE file in the repository these kits are published to.
"""


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); return 2
    out = a[0]
    posts = [a[a.index("--post") + 1]] if "--post" in a else sorted(os.path.join(ROOT, "_posts", f) for f in os.listdir(os.path.join(ROOT, "_posts")) if f.endswith(".md"))
    index, skipped = [], []
    for p in posts:
        files, info, why = extract(p)
        if why:
            if info.get("tested_on") or "Solution kit" in open(p, errors="ignore").read():
                skipped.append({"post": os.path.basename(p), "why": why})
            continue
        d = os.path.join(out, "solutions", info["slug"])
        shutil.rmtree(d, ignore_errors=True)
        for path, content in files.items():
            os.makedirs(os.path.dirname(os.path.join(d, path)), exist_ok=True)
            open(os.path.join(d, path), "w").write(content)
        open(os.path.join(d, "sfdx-project.json"), "w").write(json.dumps(
            {"packageDirectories": [{"path": "force-app", "default": True}], "namespace": "", "sfdcLoginUrl": "https://login.salesforce.com",
             "sourceApiVersion": info["api"]}, indent=2) + "\n")
        open(os.path.join(d, "README.md"), "w").write(readme(info))
        index.append(info)
    os.makedirs(out, exist_ok=True)
    json.dump({"solutions": index, "skipped": skipped}, open(os.path.join(out, "INDEX.json"), "w"), indent=1)
    print(f"{len(index)} solutions written, {len(skipped)} skipped")
    for s in skipped:
        print(f"  skipped {s['post']}: {s['why']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
