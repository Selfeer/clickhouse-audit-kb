#!/usr/bin/env python3
"""Knowledge base of audit findings that developers rejected on Altinity/ClickHouse PRs.

Each entry is one Markdown file in entries/ with a JSON-valued YAML frontmatter.

    kb.py search <terms...> [--path P] [--component C] [--setting S] [--pr N] [--limit N] [--full]
    kb.py show <id-or-pr>
    kb.py import <entries.json>...    write entries from a JSON array (see SCHEMA)
    kb.py build                       regenerate INDEX.md, index.json and site/index.html
    kb.py harvest [--since YYYY-MM-DD] [--prs N,N] [--out candidates.json]
                                      collect audit threads with developer replies, for an
                                      agent to turn into entries
"""
import argparse, datetime, glob, json, math, os, re, subprocess, sys
from collections import Counter

ROOT = os.environ.get("AUDIT_KB") or os.path.dirname(os.path.abspath(
    __file__ if os.path.exists(__file__) else "."))
ENTRIES = os.path.join(ROOT, "entries")
REMOTE_INDEX = os.environ.get("AUDIT_KB_INDEX") or "https://raw.githubusercontent.com/Selfeer/clickhouse-audit-kb/main/index.json"
REPO = "Altinity/ClickHouse"

FIELDS = ["id", "pr", "pr_title", "base", "title", "verdict", "agreed", "components", "paths",
          "settings", "keywords", "finding_source", "auditor", "finding_url", "responder",
          "response_url", "added"]
BODY = [("finding", "Finding"), ("dev_reasoning", "Developer response"),
        ("dev_quote", "Quote"), ("guidance", "Guidance for auditors")]
VERDICTS = ["expected", "invalid", "upstream", "out_of_scope", "wont_fix", "deferred"]
WEIGHTS = {"title": 3, "guidance": 3, "keywords": 3, "settings": 3, "paths": 2, "components": 2,
           "finding": 1.5, "dev_reasoning": 1, "dev_quote": 1, "pr_title": 1}


# ---------------------------------------------------------------- storage

def slug(s, n=60):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s[:n].rstrip("-")


def write_entry(e):
    e.setdefault("id", f"pr{e['pr']}-{slug(e['title'])}")
    lines = ["---"] + [f"{k}: {json.dumps(e.get(k), ensure_ascii=False)}" for k in FIELDS] + ["---", ""]
    lines.append(f"# PR #{e['pr']}: {e['title']}\n")
    for k, h in BODY:
        v = (e.get(k) or "").strip()
        if not v:
            continue
        if k == "dev_quote":
            v = "\n".join("> " + l for l in v.splitlines())
        lines += [f"## {h}\n", v, ""]
    path = os.path.join(ENTRIES, e["id"] + ".md")
    with open(path, "w") as f:
        f.write("\n".join(lines))
    return path


def read_entry(path):
    text = open(path).read()
    _, fm, body = text.split("---\n", 2)
    e = {}
    for line in fm.splitlines():
        k, _, v = line.partition(": ")
        e[k] = json.loads(v)
    sections = re.split(r"^## (.+)\n", body, flags=re.M)
    names = {h: k for k, h in BODY}
    for h, content in zip(sections[1::2], sections[2::2]):
        content = content.strip()
        if names.get(h) == "dev_quote":
            content = "\n".join(l[2:] if l.startswith("> ") else l for l in content.splitlines())
        e[names.get(h, h)] = content
    return e


def load():
    if os.path.isdir(ENTRIES):
        return [read_entry(p) for p in sorted(glob.glob(os.path.join(ENTRIES, "*.md")))]
    import urllib.request
    with urllib.request.urlopen(REMOTE_INDEX, timeout=30) as r:
        return json.load(r)


def render(e):
    path = os.path.join(ENTRIES, e["id"] + ".md")
    if os.path.exists(path):
        return open(path).read()
    out = [f"# PR #{e['pr']}: {e['title']}", "",
           f"{e['verdict']} | {e['base']} | {', '.join(e.get('components', []))}",
           f"finding: {e['finding_url']}", f"response: {e['response_url']}", ""]
    out += [f"## {h}\n\n{e[k]}\n" for k, h in BODY if e.get(k)]
    return "\n".join(out)


# ---------------------------------------------------------------- search

def tokens(s):
    return re.findall(r"[a-z0-9_]+", s.lower())


def field_text(e, k):
    v = e.get(k)
    return " ".join(v) if isinstance(v, list) else str(v or "")


def search(entries, terms, path=None, component=None, setting=None, pr=None):
    res = []
    for e in entries:
        if pr and e["pr"] != pr:
            continue
        if component and component not in e.get("components", []):
            continue
        if setting and not any(setting in s for s in e.get("settings", [])):
            continue
        if path and not any(path in p or os.path.basename(p) in path for p in e.get("paths", [])):
            continue
        res.append(e)
    q = [t for t in tokens(" ".join(terms))]
    if not q:
        return [(0, e) for e in res]
    df = Counter(t for e in entries for t in set(tokens(" ".join(field_text(e, k) for k in WEIGHTS))))
    n = len(entries)
    scored = []
    for e in res:
        score = 0.0
        for k, w in WEIGHTS.items():
            tf = Counter(tokens(field_text(e, k)))
            for t in q:
                if tf[t]:
                    score += w * (1 + math.log(tf[t])) * math.log(1 + n / (1 + df[t]))
        phrase = " ".join(terms).lower()
        if len(terms) > 1 and phrase in " ".join(field_text(e, k) for k in WEIGHTS).lower():
            score *= 1.5
        if score:
            scored.append((score, e))
    return sorted(scored, key=lambda x: -x[0])


def brief(e):
    return (f"[{e['id']}] PR #{e['pr']} ({e['base']}) {e['verdict']}: {e['title']}\n"
            f"  guidance: {e.get('guidance', '')}\n"
            f"  components: {', '.join(e.get('components', []))}"
            + (f" | settings: {', '.join(e['settings'])}" if e.get("settings") else "")
            + f"\n  source: {e['finding_url']} -> {e['response_url']}")


# ---------------------------------------------------------------- build

def build():
    entries = load()
    entries.sort(key=lambda e: (-e["pr"], e["id"]))
    with open(os.path.join(ROOT, "index.json"), "w") as f:
        json.dump(entries, f, ensure_ascii=False, indent=1)

    by_comp = {}
    for e in entries:
        for c in e.get("components") or ["other"]:
            by_comp.setdefault(c, []).append(e)
    out = ["# Audit knowledge base: index", "",
           f"{len(entries)} rejected audit findings from {len({e['pr'] for e in entries})} PRs "
           "in Altinity/ClickHouse. Generated by `kb.py build`; do not edit by hand.", "",
           "One line per entry: `id` | verdict | guidance. Entries appear under each of their components.", ""]
    for c in sorted(by_comp):
        out += [f"## {c}", ""]
        for e in by_comp[c]:
            out.append(f"- `{e['id']}` | {e['verdict']} | {e.get('guidance', '').strip()}")
        out.append("")
    with open(os.path.join(ROOT, "INDEX.md"), "w") as f:
        f.write("\n".join(out))

    tpl = open(os.path.join(ROOT, "site", "template.html")).read()
    data = json.dumps(entries, ensure_ascii=False).replace("</", "<\\/")
    with open(os.path.join(ROOT, "site", "index.html"), "w") as f:
        f.write(tpl.replace("/*DATA*/[]", data))
    print(f"built {len(entries)} entries", file=sys.stderr)


# ---------------------------------------------------------------- harvest

AUDITORS = {"Selfeer", "alsugiliazova", "CarlosFelipeOR", "DimensionWieldr", "vzakaznikov", "il9ue",
            "chatgpt-codex-connector", "copilot-pull-request-reviewer", "cursor", "MyroTk", "strtgbb"}
BOTS = {"github-actions", "altinity-robot", "clickhouse-gh", "CLAassistant", "chatgpt-codex-connector",
        "copilot-pull-request-reviewer", "cursor", "blau-ai", "robot-clickhouse"}
FINDING = re.compile(r"(?i)audit|severity|confirmed (issue|defect)|finding|\bP[0-3]\b|bug|defect|race|crash|regress")
PR_FRAG = """number title url state baseRefName createdAt author{login}
comments(first:100){nodes{author{login} body createdAt url}}
reviews(first:100){nodes{author{login} body createdAt url}}
reviewThreads(first:100){nodes{isResolved path comments(first:50){nodes{author{login} body createdAt url}}}}"""


def gh(*args):
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout


def login(c):
    return (c.get("author") or {}).get("login") or "ghost"


def cut(s, n):
    s = s or ""
    return s if len(s) <= n else s[:n] + "\n...[truncated]"


def threads(p):
    meta = {k: p[k] for k in ("number", "title", "url", "state", "baseRefName")}
    for t in p["reviewThreads"]["nodes"]:
        cs = t["comments"]["nodes"]
        if cs and login(cs[0]) in AUDITORS and any(login(c) not in AUDITORS | BOTS for c in cs[1:]):
            yield {**meta, "kind": "review_thread", "path": t["path"], "resolved": t["isResolved"],
                   "messages": [{"who": login(c), "at": c["createdAt"], "url": c["url"], "body": cut(c["body"], 3000)}
                                for c in cs]}
    tl = sorted(p["comments"]["nodes"] + [r for r in p["reviews"]["nodes"] if r["body"]],
                key=lambda c: c["createdAt"])
    first = next((i for i, c in enumerate(tl) if login(c) in AUDITORS
                  and len(c["body"] or "") > 300 and FINDING.search(c["body"] or "")), None)
    if first is None:
        return
    after = [c for c in tl[first + 1:] if login(c) not in BOTS]
    if any(login(c) not in AUDITORS for c in after):
        yield {**meta, "kind": "top_level",
               "messages": [{"who": login(c), "at": c["createdAt"], "url": c["url"], "body": cut(c["body"], 6000)}
                            for c in [tl[first]] + after]}


def harvest(since, prs, out):
    if not prs:
        args = ["pr", "list", "-R", REPO, "--state", "all", "--limit", "5000", "--json", "number,baseRefName"]
        if since:
            args += ["--search", f"updated:>={since}"]
        found = json.loads(gh(*args))
        prs = [p["number"] for p in found if re.search(r"2[5-9]\.|[3-9]\d\.", p["baseRefName"])]
    result = []
    for i in range(0, len(prs), 8):
        batch = prs[i:i + 8]
        q = "query{repository(owner:\"Altinity\",name:\"ClickHouse\"){" + "".join(
            f"p{n}:pullRequest(number:{n}){{{PR_FRAG}}}" for n in batch) + "}}"
        data = json.loads(gh("api", "graphql", "-f", f"query={q}"))["data"]["repository"]
        for p in data.values():
            result += list(threads(p))
    known = {e["response_url"] for e in load()}
    devs = lambda t: [m for m in t["messages"] if m["who"] not in AUDITORS | BOTS]
    result = [t for t in result if not all(m["url"] in known for m in devs(t))
              and (not since or any(m["at"] >= since for m in devs(t)))]
    with open(out, "w") as f:
        json.dump(result, f, indent=1)
    print(f"{len(prs)} PRs scanned, {len(result)} candidate threads -> {out}", file=sys.stderr)


# ---------------------------------------------------------------- cli

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("terms", nargs="*")
    s.add_argument("--path"); s.add_argument("--component"); s.add_argument("--setting")
    s.add_argument("--pr", type=int); s.add_argument("--limit", type=int, default=10)
    s.add_argument("--full", action="store_true", help="print whole entries")
    sh = sub.add_parser("show"); sh.add_argument("key")
    im = sub.add_parser("import"); im.add_argument("files", nargs="+")
    sub.add_parser("build")
    hv = sub.add_parser("harvest")
    hv.add_argument("--since"); hv.add_argument("--prs")
    hv.add_argument("--out", default="candidates.json")
    a = ap.parse_args()

    if a.cmd == "search":
        hits = search(load(), a.terms, a.path, a.component, a.setting, a.pr)[:a.limit]
        if not hits:
            print("no matching entries")
        for _, e in hits:
            print(render(e) if a.full else brief(e), end="\n\n")
    elif a.cmd == "show":
        es = [e for e in load() if e["id"] == a.key or str(e["pr"]) == a.key.lstrip("#")]
        for e in es:
            print(render(e))
        if not es:
            print("not found")
    elif a.cmd == "import":
        os.makedirs(ENTRIES, exist_ok=True)
        existing = {(e["finding_url"], e["title"]): e["id"] for e in load()}
        n = 0
        for fn in a.files:
            for e in json.load(open(fn)):
                assert e["verdict"] in VERDICTS, (fn, e.get("title"), e["verdict"])
                e["id"] = existing.get((e["finding_url"], e["title"]))
                if not e["id"]:
                    base, i = f"pr{e['pr']}-{slug(e['title'])}", 1
                    e["id"] = base
                    while os.path.exists(os.path.join(ENTRIES, e["id"] + ".md")):
                        i += 1
                        e["id"] = f"{base}-{i}"
                    existing[(e["finding_url"], e["title"])] = e["id"]
                e.setdefault("added", str(datetime.date.today()))
                write_entry(e)
                n += 1
        print(f"imported {n} entries", file=sys.stderr)
    elif a.cmd == "build":
        build()
    elif a.cmd == "harvest":
        harvest(a.since, [int(x) for x in a.prs.split(",")] if a.prs else None, a.out)


if __name__ == "__main__":
    main()
