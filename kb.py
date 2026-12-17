#!/usr/bin/env python3
"""Knowledge base of decisions on Altinity/ClickHouse PRs that an auditor would otherwise
report as defects: rejected audit findings, intended behavior, known limitations,
out-of-scope and deferred items.

Each entry is one Markdown file in entries/ with a JSON-valued YAML frontmatter.

    kb.py search <terms...> [--path P] [--component C] [--setting S] [--pr N] [--verdict V] [--limit N] [--full]
    kb.py check <report.md|->        match each finding of a draft audit report against the knowledge base
    kb.py show <id-or-pr>
    kb.py stats
    kb.py import <entries.json>...   write entries from a JSON array (schema in the audit-kb skill)
    kb.py enrich [--lookup F]        fill decided_at and pr_state from GitHub for entries missing them
    kb.py build                      regenerate INDEX.md, index.json, llms.txt and site/index.html
    kb.py harvest [--base REGEX] [--since D | --all] [--prs N,N] [--out candidates.json]
                                     collect new candidates (threads, commits, descriptions) since
                                     the last harvest, minus everything in harvest/seen.txt
    kb.py mark-seen candidates.json  record a harvest as reviewed and advance harvest/state.json
    kb.py followups                  show whether the follow-ups of deferred entries have landed

Without an entries/ directory next to the script, read-only commands use the published index.json.
"""
import argparse, datetime, glob, json, math, os, re, subprocess, sys
from collections import Counter

ROOT = os.environ.get("AUDIT_KB") or os.path.dirname(os.path.abspath(
    __file__ if os.path.exists(__file__) else "."))
ENTRIES = os.path.join(ROOT, "entries")
REMOTE_INDEX = os.environ.get("AUDIT_KB_INDEX") or "https://raw.githubusercontent.com/Selfeer/clickhouse-audit-kb/main/index.json"
SITE_URL = "https://selfeer.github.io/clickhouse-audit-kb/"
REPO = "Altinity/ClickHouse"

FIELDS = ["id", "pr", "pr_title", "base", "pr_state", "title", "verdict", "agreed", "source_kind",
          "components", "paths", "settings", "keywords", "finding_source", "auditor", "finding_url",
          "responder", "response_url", "decided_at", "followup", "documented_in", "added"]
BODY = [("finding", "Finding"), ("dev_reasoning", "Developer response"),
        ("dev_quote", "Quote"), ("guidance", "Guidance for auditors")]
VERDICTS = {
    "expected": "Intended behavior, by design.",
    "invalid": "The finding was wrong: misread code, impossible scenario, or incorrect comparison.",
    "upstream": "Behavior inherited from upstream ClickHouse; not changed by this fork or PR.",
    "out_of_scope": "Real, but belongs to another feature or PR.",
    "wont_fix": "Acknowledged and deliberately not fixed (rare, costly, or an accepted trade-off).",
    "deferred": "Acknowledged; fix postponed to a follow-up. Check whether it has landed.",
}
SOURCE_KINDS = {
    "audit": "Finding posted by a QA engineer or an AI reviewer, answered by a developer.",
    "review": "Concern raised by a human code reviewer, declined or postponed by the author.",
    "commit": "Decision recorded in a commit message or a deliberate revert.",
    "description": "Limitation or design choice stated in the PR description.",
    "issue": "Issue closed as not planned or answered as expected behavior.",
}
WEIGHTS = {"title": 3, "guidance": 3, "keywords": 3, "settings": 3, "paths": 2, "components": 2,
           "finding": 1.5, "dev_reasoning": 1, "dev_quote": 1, "pr_title": 1}
STOP = set("a an and are as at be but by can do does for from has have if in into is it its not of on or "
           "so that the then there this to was were when which while will with without".split())


# ---------------------------------------------------------------- storage

def slug(s, n=60):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s[:n].rstrip("-")


def write_entry(e):
    lines = ["---"] + [f"{k}: {json.dumps(e.get(k), ensure_ascii=False)}" for k in FIELDS] + ["---", ""]
    lines.append(f"# PR #{e['pr']}: {e['title']}\n")
    for k, h in BODY:
        v = (e.get(k) or "").strip()
        if not v:
            continue
        if k == "dev_quote":
            v = "\n".join("> " + l for l in v.splitlines())
        lines += [f"## {h}\n", v, ""]
    with open(os.path.join(ENTRIES, e["id"] + ".md"), "w") as f:
        f.write("\n".join(lines))


def read_entry(path):
    _, fm, body = open(path).read().split("---\n", 2)
    e = {}
    for line in fm.splitlines():
        k, _, v = line.partition(": ")
        e[k] = json.loads(v)
    names = {h: k for k, h in BODY}
    sections = re.split(r"^## (.+)\n", body, flags=re.M)
    for h, content in zip(sections[1::2], sections[2::2]):
        content = content.strip()
        if names.get(h) == "dev_quote":
            content = "\n".join(l[2:] if l.startswith("> ") else l.lstrip(">") for l in content.splitlines())
        e[names.get(h, h)] = content
    return e


def local():
    return os.path.isdir(ENTRIES)


def load():
    if local():
        return [read_entry(p) for p in sorted(glob.glob(os.path.join(ENTRIES, "*.md")))]
    import urllib.request
    with urllib.request.urlopen(REMOTE_INDEX, timeout=30) as r:
        return json.load(r)


def render(e, related=None):
    out = [f"# PR #{e['pr']}: {e['title']}", "",
           f"{e['verdict']} | {e.get('source_kind', 'audit')} | {e['base']} | PR {e.get('pr_state') or '?'}"
           f" | decided {e.get('decided_at') or '?'} | {', '.join(e.get('components', []))}",
           f"finding: {e['finding_url']}", f"response: {e['response_url']}"]
    for k in ("followup", "documented_in"):
        if e.get(k):
            out.append(f"{k}: {e[k]}")
    if e.get("paths"):
        out.append("files: " + ", ".join(e["paths"]))
    if e.get("settings"):
        out.append("settings: " + ", ".join(e["settings"]))
    out.append("")
    out += [f"## {h}\n\n{e[k]}\n" for k, h in BODY if e.get(k)]
    if related:
        out.append("## Related\n\n" + "\n".join(f"- `{r}`" for r in related) + "\n")
    return "\n".join(out)


def brief(e):
    extra = []
    if e.get("settings"):
        extra.append("settings: " + ", ".join(e["settings"]))
    if e.get("decided_at"):
        extra.append("decided " + e["decided_at"])
    return (f"[{e['id']}] PR #{e['pr']} ({e['base']}) {e['verdict']}: {e['title']}\n"
            f"  guidance: {e.get('guidance', '')}\n"
            f"  components: {', '.join(e.get('components', []))}" + "".join(" | " + x for x in extra)
            + f"\n  source: {e['finding_url']}" + (f" -> {e['response_url']}" if e['response_url'] != e['finding_url'] else ""))


# ---------------------------------------------------------------- scoring

def tokens(s):
    return [t for t in re.findall(r"[a-z0-9_]+", s.lower()) if t not in STOP and len(t) > 1]


def field_text(e, k):
    v = e.get(k)
    return " ".join(v) if isinstance(v, list) else str(v or "")


def doc_vector(e, df, n):
    tf = Counter()
    for k, w in WEIGHTS.items():
        for t in tokens(field_text(e, k)):
            tf[t] += w
    vec = {t: (1 + math.log(c)) * math.log(1 + n / (1 + df[t])) for t, c in tf.items()}
    norm = math.sqrt(sum(v * v for v in vec.values())) or 1
    return {t: v / norm for t, v in vec.items()}


def query_vector(text, df, n):
    tf = Counter(tokens(text))
    vec = {t: (1 + math.log(c)) * math.log(1 + n / (1 + df[t])) for t, c in tf.items() if df[t]}
    norm = math.sqrt(sum(v * v for v in vec.values())) or 1
    return {t: v / norm for t, v in vec.items()}


def cosine(a, b):
    if len(a) > len(b):
        a, b = b, a
    return sum(v * b.get(t, 0) for t, v in a.items())


def doc_freq(entries):
    return Counter(t for e in entries for t in set(tokens(" ".join(field_text(e, k) for k in WEIGHTS))))


def filtered(entries, path=None, component=None, setting=None, pr=None, verdict=None):
    for e in entries:
        if pr and e["pr"] != pr:
            continue
        if verdict and e["verdict"] != verdict:
            continue
        if component and component not in e.get("components", []):
            continue
        if setting and not any(setting in s for s in e.get("settings", [])):
            continue
        if path and not any(path in p or os.path.basename(p) in path for p in e.get("paths", [])):
            continue
        yield e


def search(entries, terms, **flt):
    res = list(filtered(entries, **flt))
    q = tokens(" ".join(terms))
    if not q:
        return [(0, e) for e in sorted(res, key=lambda e: e.get("decided_at") or "", reverse=True)]
    df, n = doc_freq(entries), len(entries)
    phrase = " ".join(terms).lower()
    scored = []
    for e in res:
        score = 0.0
        for k, w in WEIGHTS.items():
            tf = Counter(tokens(field_text(e, k)))
            for t in q:
                if tf[t]:
                    score += w * (1 + math.log(tf[t])) * math.log(1 + n / (1 + df[t]))
        if len(terms) > 1 and phrase in " ".join(field_text(e, k) for k in WEIGHTS).lower():
            score *= 1.5
        if score:
            scored.append((score, e))
    return sorted(scored, key=lambda x: -x[0])


def related_map(entries, k=3, threshold=0.22):
    df, n = doc_freq(entries), len(entries)
    vecs = [doc_vector(e, df, n) for e in entries]
    rel = {}
    for i, e in enumerate(entries):
        sims = sorted(((cosine(vecs[i], vecs[j]), entries[j]["id"]) for j in range(len(entries)) if j != i),
                      reverse=True)
        rel[e["id"]] = [rid for s, rid in sims[:k] if s >= threshold]
    return rel


# ---------------------------------------------------------------- check

FINDING_STARTS = [
    re.compile(r"^\s*(?:#{2,4}\s+\S|[-*]?\s*\**\s*(?:Critical|High|Medium|Low)\b\s*[:\-\u2014*])", re.M),
    re.compile(r"^\s*\d+\.\s+\*\*", re.M),
]


def split_findings(text):
    for rx in FINDING_STARTS:
        starts = [m.start() for m in rx.finditer(text)]
        if starts:
            chunks = [text[a:b] for a, b in zip(starts, starts[1:] + [len(text)])]
            return [c for c in chunks if len(tokens(c)) >= 5]
    return [p for p in re.split(r"\n\s*\n", text) if len(tokens(p)) >= 5]


def check(entries, text, threshold, limit):
    df, n = doc_freq(entries), len(entries)
    vecs = {e["id"]: doc_vector(e, df, n) for e in entries}
    byid = {e["id"]: e for e in entries}
    found = 0
    for chunk in split_findings(text):
        q = query_vector(chunk, df, n)
        hits = sorted(((cosine(q, v), i) for i, v in vecs.items()), reverse=True)
        hits = [(s, i) for s, i in hits[:limit] if s >= threshold]
        head = chunk.strip().splitlines()[0][:110]
        print(f"### {head}")
        if not hits:
            print("  no known decision matches\n")
            continue
        found += 1
        for s, i in hits:
            e = byid[i]
            tier = "strong  " if s >= 0.4 else "possible"
            print(f"  {tier} {s:.2f} [{i}] {e['verdict']}: {e['title']}\n       guidance: {e.get('guidance', '')}")
        print()
    print(f"{found} finding(s) with possible matches. Read the entries (kb.py show <id>) before dropping anything:"
          " a match means the same topic, not necessarily the same claim.")


# ---------------------------------------------------------------- build

def build():
    entries = load()
    entries.sort(key=lambda e: (-(int(e["pr"]) if str(e["pr"]).isdigit() else 0), e["id"]))
    rel = related_map(entries)
    for e in entries:
        e["related"] = rel[e["id"]]
    with open(os.path.join(ROOT, "index.json"), "w") as f:
        json.dump(entries, f, ensure_ascii=False, indent=1)

    by_comp = {}
    for e in entries:
        for c in e.get("components") or ["other"]:
            by_comp.setdefault(c, []).append(e)
    out = ["# Audit knowledge base: index", "",
           f"{len(entries)} decisions from {len({e['pr'] for e in entries})} PRs/issues in Altinity/ClickHouse. "
           "Generated by `kb.py build`; do not edit by hand.", "",
           "One line per entry: `id` | verdict | guidance. Entries appear under each of their components.",
           "Read only the sections you need; `kb.py show <id>` prints a whole entry.", "",
           "Components: " + ", ".join(f"[{c}](#{c}) ({len(v)})" for c, v in sorted(by_comp.items())), ""]
    for c in sorted(by_comp):
        out += [f"## {c}", ""]
        for e in by_comp[c]:
            out.append(f"- `{e['id']}` | {e['verdict']} | {e.get('guidance', '').strip()}")
        out.append("")
    with open(os.path.join(ROOT, "INDEX.md"), "w") as f:
        f.write("\n".join(out))

    with open(os.path.join(ROOT, "llms.txt"), "w") as f:
        f.write(LLMS_TXT.format(n=len(entries), site=SITE_URL,
                                components=", ".join(f"{c} ({len(v)})" for c, v in sorted(by_comp.items())),
                                verdicts="\n".join(f"- `{k}`: {v}" for k, v in VERDICTS.items())))

    meta = {"verdicts": VERDICTS, "source_kinds": SOURCE_KINDS, "built": str(datetime.date.today())}
    tpl = open(os.path.join(ROOT, "site", "template.html")).read()
    blob = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    with open(os.path.join(ROOT, "site", "index.html"), "w") as f:
        f.write(tpl.replace("/*DATA*/[]", blob(entries)).replace("/*META*/{}", blob(meta)))
    print(f"built {len(entries)} entries", file=sys.stderr)


LLMS_TXT = """# ClickHouse audit knowledge base

> {n} decisions on Altinity/ClickHouse pull requests that an auditor would otherwise report
> as defects: rejected audit findings, intended behavior, known limitations, out-of-scope
> and deferred items. Check here before reporting a finding on an Altinity/ClickHouse PR.

## Files

- [INDEX.md]({site}INDEX.md): one line per entry (id, verdict, guidance), grouped by component. Read only the sections you need.
- [index.json]({site}index.json): every entry with all fields, including finding, dev_reasoning, dev_quote, guidance, paths, settings, links and related ids.
- [kb.py](https://raw.githubusercontent.com/Selfeer/clickhouse-audit-kb/main/kb.py): search tool, Python standard library only. Without a clone it reads index.json.

## Usage

    curl -fsSL https://raw.githubusercontent.com/Selfeer/clickhouse-audit-kb/main/kb.py -o /tmp/kb.py
    python3 /tmp/kb.py search <terms> [--component C] [--setting S] [--path FILE]
    python3 /tmp/kb.py check report.md      # match each finding of a draft report
    python3 /tmp/kb.py show <id-or-PR>

A match means the same topic, not necessarily the same claim. Drop a finding only when the
claim and the code the developer relied on are unchanged.

## Verdicts

{verdicts}

## Components

{components}
"""


# ---------------------------------------------------------------- enrich

def gh(*args):
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout


def gh_json(path):
    try:
        return json.loads(gh("api", path))
    except subprocess.CalledProcessError:
        return {}


def date_of(url, lookup):
    if url in lookup:
        return lookup[url]
    m = re.search(r"/(pull|issues)/(\d+)(?:#(issuecomment|discussion_r|pullrequestreview)-?(\d+)|/commits/([0-9a-f]+))?$", url)
    if not m:
        return None
    kind, num, frag, fid, sha = m.groups()
    if frag == "issuecomment":
        d = gh_json(f"repos/{REPO}/issues/comments/{fid}").get("created_at")
    elif frag == "discussion_r":
        d = gh_json(f"repos/{REPO}/pulls/comments/{fid}").get("created_at")
    elif frag == "pullrequestreview":
        d = gh_json(f"repos/{REPO}/pulls/{num}/reviews/{fid}").get("submitted_at")
    elif sha:
        d = (gh_json(f"repos/{REPO}/commits/{sha}").get("commit") or {}).get("committer", {}).get("date")
    else:
        j = gh_json(f"repos/{REPO}/issues/{num}")
        d = j.get("closed_at") or j.get("created_at")
    return d[:10] if d else None


def enrich(lookup_file):
    lk = json.load(open(lookup_file)) if lookup_file else {"when": {}, "state": {}}
    states = {int(k): v for k, v in lk["state"].items()}
    changed = 0
    for path in sorted(glob.glob(os.path.join(ENTRIES, "*.md"))):
        e = read_entry(path)
        before = dict(e)
        e.setdefault("source_kind", "audit")
        if not e.get("decided_at"):
            e["decided_at"] = date_of(e["response_url"], lk["when"]) or date_of(e["finding_url"], lk["when"])
        if not e.get("pr_state") and str(e["pr"]).isdigit() and not e.get("pr_title", "").startswith("Issue:"):
            pr = int(e["pr"])
            if pr not in states:
                j = gh_json(f"repos/{REPO}/pulls/{pr}")
                states[pr] = "merged" if j.get("merged_at") else j.get("state")
            e["pr_state"] = states[pr]
        for k in FIELDS:
            e.setdefault(k, None)
        if e != before:
            write_entry(e)
            changed += 1
    print(f"enriched {changed} entries", file=sys.stderr)


# ---------------------------------------------------------------- harvest

AUDITORS = {"Selfeer", "alsugiliazova", "CarlosFelipeOR", "DimensionWieldr", "vzakaznikov", "il9ue",
            "chatgpt-codex-connector", "copilot-pull-request-reviewer", "cursor", "MyroTk", "strtgbb"}
BOTS = {"github-actions", "altinity-robot", "clickhouse-gh", "CLAassistant", "chatgpt-codex-connector",
        "copilot-pull-request-reviewer", "cursor", "blau-ai", "robot-clickhouse"}
FINDING = re.compile(r"(?i)audit|severity|confirmed (issue|defect)|finding|\bP[0-3]\b|bug|defect|race|crash|regress")
DECISION = re.compile(r"(?i)\b(by design|intentional|intended|on purpose|deliberate|won'?t fix|not a bug|out of (the )?scope|"
                      r"not in scope|known limitation|limitation|follow[- ]?up|separate pr|not supported|left out|not ported|"
                      r"residual|trade-?off|acceptable|not fixed here|keep(ing)? (it|as is))\b")
NOISE = re.compile(r"(?i)^(merge|backport|update autogenerated|bump|sync)|submodule|flaky|typo|conflict|cherry-pick|^adapt|"
                   r"reference|\btests?:|technical comment|free to remove|changelog|documentation entry")
PR_FRAG = """number title url state baseRefName createdAt author{login} body
commits(first:100){nodes{commit{oid messageHeadline messageBody committedDate}}}
comments(first:100){nodes{author{login} body createdAt url}}
reviews(first:100){nodes{author{login} body createdAt url}}
reviewThreads(first:100){nodes{isResolved path comments(first:50){nodes{author{login} body createdAt url}}}}"""


def login(c):
    return (c.get("author") or {}).get("login") or "ghost"


def cut(s, n):
    s = s or ""
    return s if len(s) <= n else s[:n] + "\n...[truncated]"


def msg(c, n):
    return {"who": login(c), "at": c["createdAt"], "url": c["url"], "body": cut(c["body"], n)}


def threads(p):
    meta = {k: p[k] for k in ("number", "title", "url", "state", "baseRefName")}
    for t in p["reviewThreads"]["nodes"]:
        cs = t["comments"]["nodes"]
        if cs and any(login(c) not in BOTS and login(c) != login(cs[0]) for c in cs[1:]):
            yield {**meta, "kind": "review_thread", "path": t["path"], "resolved": t["isResolved"],
                   "opened_by_auditor": login(cs[0]) in AUDITORS, "messages": [msg(c, 3000) for c in cs]}
    commits = [c["commit"] for c in p["commits"]["nodes"]]
    commits = [{"headline": c["messageHeadline"], "body": cut(c["messageBody"], 500), "at": c["committedDate"],
                "url": f"{p['url']}/commits/{c['oid']}"} for c in commits
               if not NOISE.search(c["messageHeadline"])
               and (re.match(r"(?i)revert", c["messageHeadline"]) or DECISION.search(c["messageHeadline"] + c["messageBody"]))]
    if commits:
        yield {**meta, "kind": "commits", "commits": commits}
    lines = [l for l in (p["body"] or "").splitlines() if DECISION.search(l) and not NOISE.search(l)]
    if lines:
        yield {**meta, "kind": "pr_description", "at": p["createdAt"], "url": p["url"], "excerpt": cut("\n".join(lines), 2500)}
    tl = sorted(p["comments"]["nodes"] + [r for r in p["reviews"]["nodes"] if r["body"]],
                key=lambda c: c["createdAt"])
    first = next((i for i, c in enumerate(tl) if login(c) in AUDITORS
                  and len(c["body"] or "") > 300 and FINDING.search(c["body"] or "")), None)
    if first is None:
        return
    after = [c for c in tl[first + 1:] if login(c) not in BOTS]
    if any(login(c) not in AUDITORS for c in after):
        yield {**meta, "kind": "top_level", "messages": [msg(c, 6000) for c in [tl[first]] + after]}


STATE = os.path.join(ROOT, "harvest", "state.json")
SEEN = os.path.join(ROOT, "harvest", "seen.txt")
DEFAULT_BASES = r"2[5-9]\.|[3-9]\d\."


def body_key(url, body):
    import hashlib
    return f"{url}#body-{hashlib.sha1((body or '').encode()).hexdigest()[:12]}"


def candidate_keys(t):
    if t["kind"] == "commits":
        return [c["url"] for c in t["commits"]]
    if t["kind"] == "pr_description":
        return [t["key"]]
    return [m["url"] for m in t["messages"]]


def norm(key):
    return key.replace(f"https://github.com/{REPO}/pull/", "")


def read_seen():
    return set(open(SEEN).read().split()) if os.path.exists(SEEN) else set()


def harvest(since, prs, out, bases, full):
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    if not since and not full and state.get("last_harvest"):
        since = str(datetime.date.fromisoformat(state["last_harvest"]) - datetime.timedelta(days=3))
    if not prs:
        args = ["pr", "list", "-R", REPO, "--state", "all", "--limit", "5000", "--json", "number,baseRefName"]
        if since and not full:
            args += ["--search", f"updated:>={since}"]
        prs = [p["number"] for p in json.loads(gh(*args)) if re.search(bases or DEFAULT_BASES, p["baseRefName"])]
    result = []
    for i in range(0, len(prs), 8):
        q = "query{repository(owner:\"Altinity\",name:\"ClickHouse\"){" + "".join(
            f"p{n}:pullRequest(number:{n}){{{PR_FRAG}}}" for n in prs[i:i + 8]) + "}}"
        for p in json.loads(gh("api", "graphql", "-f", f"query={q}"))["data"]["repository"].values():
            for t in threads(p):
                if t["kind"] == "pr_description":
                    t["key"] = body_key(p["url"], p["body"])
                result.append(t)
    entries = load()
    seen = read_seen() | {norm(e[k]) for e in entries for k in ("response_url", "finding_url")}

    def keep(t):
        if t["kind"] == "commits":
            t["commits"] = [c for c in t["commits"] if norm(c["url"]) not in seen]
            return bool(t["commits"])
        return not all(norm(k) in seen for k in candidate_keys(t))

    result = [t for t in result if keep(t)]
    with open(out, "w") as f:
        json.dump({"harvested_at": str(datetime.date.today()), "since": since, "prs_scanned": len(prs),
                   "candidates": result}, f, indent=1)
    kinds = Counter(t["kind"] for t in result)
    print(f"{len(prs)} PRs scanned (updated since {since or 'ever'}), {len(result)} new candidates "
          f"({', '.join(f'{k} {v}' for k, v in kinds.items()) or 'none'}) -> {out}\n"
          "Next: extract entries (EXTRACTION.md, EXTRACTION-other-sources.md), `kb.py import`, then "
          f"`kb.py mark-seen {out}` so these candidates never come back.", file=sys.stderr)


def mark_seen(path):
    data = json.load(open(path))
    keys = {norm(k) for t in data["candidates"] for k in candidate_keys(t)}
    os.makedirs(os.path.dirname(SEEN), exist_ok=True)
    seen = read_seen() | keys
    with open(SEEN, "w") as f:
        f.write("\n".join(sorted(seen)) + "\n")
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    state["last_harvest"] = max(state.get("last_harvest", ""), data["harvested_at"])
    with open(STATE, "w") as f:
        json.dump(state, f, indent=1)
    print(f"marked {len(keys)} keys as seen ({len(seen)} total); last_harvest = {state['last_harvest']}", file=sys.stderr)


def followups():
    rows = []
    for e in load():
        if e["verdict"] != "deferred":
            continue
        st = "no follow-up link"
        m = re.search(r"github\.com/([^/]+/[^/]+)/(pull|issues)/(\d+)", e.get("followup") or "")
        if m:
            j = gh_json(f"repos/{m.group(1)}/{'pulls' if m.group(2) == 'pull' else 'issues'}/{m.group(3)}")
            st = "merged" if j.get("merged_at") else (j.get("state_reason") or j.get("state") or "unknown")
        rows.append((st, e.get("decided_at") or "", e["id"], e.get("followup") or ""))
    order = {"merged": 0, "completed": 0, "closed": 1}
    for st, d, i, f in sorted(rows, key=lambda r: (order.get(r[0], 2), r[1])):
        print(f"{st:18} {d:10} {i}  {f}")
    print(f"\n{len(rows)} deferred entries. For a merged or completed follow-up, check the fix and either delete "
          "the entry or change its verdict; for an old one without a link, ask whether it is still planned.")


def duplicates(new, entries, threshold=0.55):
    allE = entries + new
    df, n = doc_freq(allE), len(allE)
    vec = {id(e): doc_vector(e, df, n) for e in allE}
    out = {}
    for i, e in enumerate(new):
        pool = [o for o in entries + new[:i] if str(o["pr"]) == str(e["pr"]) or o["finding_url"] == e["finding_url"]]
        best = max(((cosine(vec[id(e)], vec[id(o)]), o) for o in pool), default=(0, None), key=lambda x: x[0])
        if best[0] >= threshold:
            out[id(e)] = (best[0], best[1].get("id") or best[1]["title"])
    return out


# ---------------------------------------------------------------- cli

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="ranked keyword search with filters")
    s.add_argument("terms", nargs="*")
    s.add_argument("--path"); s.add_argument("--component"); s.add_argument("--setting")
    s.add_argument("--verdict", choices=list(VERDICTS))
    s.add_argument("--pr", type=int); s.add_argument("--limit", type=int, default=10)
    s.add_argument("--full", action="store_true", help="print whole entries")
    c = sub.add_parser("check", help="match findings of a draft report")
    c.add_argument("report", help="markdown file, or - for stdin")
    c.add_argument("--threshold", type=float, default=0.25)
    c.add_argument("--limit", type=int, default=3)
    sh = sub.add_parser("show"); sh.add_argument("key")
    sub.add_parser("stats")
    im = sub.add_parser("import"); im.add_argument("files", nargs="+")
    im.add_argument("--force", action="store_true", help="import likely duplicates too")
    en = sub.add_parser("enrich"); en.add_argument("--lookup", help=argparse.SUPPRESS)
    sub.add_parser("build")
    hv = sub.add_parser("harvest", help="collect new candidates since the last harvest")
    hv.add_argument("--since", help="default: last harvest minus 3 days")
    hv.add_argument("--all", action="store_true", help="scan every PR; the seen ledger still filters")
    hv.add_argument("--base", help=f"regex on the PR base branch (default {DEFAULT_BASES!r}), e.g. 'antalya-26\\.8|stable-26\\.8'")
    hv.add_argument("--prs", help="comma-separated PR numbers")
    hv.add_argument("--out", default="candidates.json")
    ms = sub.add_parser("mark-seen", help="record a harvest's candidates as reviewed"); ms.add_argument("file")
    sub.add_parser("followups", help="status of the follow-ups of deferred entries")
    a = ap.parse_args()

    if a.cmd == "search":
        hits = search(load(), a.terms, path=a.path, component=a.component, setting=a.setting,
                      pr=a.pr, verdict=a.verdict)[:a.limit]
        if not hits:
            print("no matching entries")
        for _, e in hits:
            print(render(e) if a.full else brief(e), end="\n\n")
    elif a.cmd == "check":
        text = sys.stdin.read() if a.report == "-" else open(a.report).read()
        check(load(), text, a.threshold, a.limit)
    elif a.cmd == "show":
        entries = load()
        es = [e for e in entries if e["id"] == a.key or str(e["pr"]) == a.key.lstrip("#")]
        rel = {e["id"]: e.get("related") for e in entries} if not local() else related_map(entries)
        for e in es:
            print(render(e, rel.get(e["id"])))
        if not es:
            print("not found")
    elif a.cmd == "stats":
        entries = load()
        print(f"{len(entries)} entries, {len({e['pr'] for e in entries})} PRs/issues")
        for k in ("verdict", "source_kind", "pr_state"):
            print(f"{k}: " + ", ".join(f"{v} {n}" for v, n in Counter(e.get(k) or "?" for e in entries).most_common()))
        print("components: " + ", ".join(f"{v} {n}" for v, n in
                                         Counter(c for e in entries for c in e.get("components", [])).most_common()))
    elif a.cmd == "import":
        os.makedirs(ENTRIES, exist_ok=True)
        entries = load()
        existing = {(e["finding_url"], e["title"]): e["id"] for e in entries}
        required = ["pr", "title", "verdict", "finding", "dev_reasoning", "guidance", "finding_url", "response_url", "components"]
        new = []
        for fn in a.files:
            for e in json.load(open(fn)):
                missing = [k for k in required if not e.get(k)]
                if missing or e["verdict"] not in VERDICTS:
                    sys.exit(f"{fn}: {e.get('title')!r}: missing {missing} or bad verdict {e.get('verdict')!r}")
                new.append(e)
        dups = {} if a.force else duplicates([e for e in new if (e["finding_url"], e["title"]) not in existing], entries)
        n = 0
        for e in new:
            if id(e) in dups:
                score, other = dups[id(e)]
                print(f"skipped likely duplicate ({score:.2f}): {e['title']!r} ~ {other}", file=sys.stderr)
                continue
            e["id"] = existing.get((e["finding_url"], e["title"]))
            if not e["id"]:
                base, i = f"pr{e['pr']}-{slug(e['title'])}", 1
                e["id"] = base
                while os.path.exists(os.path.join(ENTRIES, e["id"] + ".md")):
                    i += 1
                    e["id"] = f"{base}-{i}"
                existing[(e["finding_url"], e["title"])] = e["id"]
            e.setdefault("source_kind", "audit")
            e.setdefault("added", str(datetime.date.today()))
            write_entry(e)
            n += 1
        print(f"imported {n} entries" + (f", skipped {len(dups)} likely duplicates (re-run with --force to keep them)"
              if dups else "") + "; next: `kb.py enrich`", file=sys.stderr)
    elif a.cmd == "enrich":
        enrich(a.lookup)
    elif a.cmd == "build":
        build()
    elif a.cmd == "harvest":
        harvest(a.since, [int(x) for x in a.prs.split(",")] if a.prs else None, a.out, a.base, a.all)
    elif a.cmd == "mark-seen":
        mark_seen(a.file)
    elif a.cmd == "followups":
        followups()


if __name__ == "__main__":
    main()
