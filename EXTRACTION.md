# Extract dismissed audit findings

You are building a knowledge base of **audit findings that a developer rejected** on
pull requests in `Altinity/ClickHouse` (Altinity's fork of ClickHouse: the "antalya-*"
feature branches and the "stable-*", "releases/*", "fips-*" LTS branches).

QA engineers and AI reviewers (Codex, Copilot, AI-assisted audits posted by Selfeer,
alsugiliazova, vzakaznikov, CarlosFelipeOR, DimensionWieldr, il9ue, ...) post findings on PRs.
Sometimes the PR author or another developer answers that the finding is **not a bug**:
the behavior is intended, the auditor misread the code, it is inherited upstream
ClickHouse behavior, or it is out of scope for this PR. Future AI audits keep
re-raising such points, wasting time. We want each such rejection recorded so a
future auditor can check it before reporting.

## Input

A JSON file with a list of candidate threads, as written by `kb.py harvest`. Each has PR metadata (`pr`, `title`, `base`,
`url`), `kind` (`review_thread` = inline code comment thread, with `path`; or
`top_level` = the first audit-like PR comment plus every later human comment in the PR),
and `messages` (`who`, `url`, `body`). Bodies may be truncated.

## What to record

One entry per **individual finding** that a developer (not the auditor, not a bot)
**pushed back on** with a reason. A single top-level audit comment may list several
findings; the developer may reject only some of them. Record only the rejected ones.

Record when the developer says, in substance, any of:
- `expected` — intended behavior / by design / "this is how it should work".
- `invalid` — the finding is wrong: misread code, the scenario cannot happen, the
  comparison is incorrect, or it was not reproducible and the dev explains why.
- `upstream` — behavior inherited from upstream ClickHouse; not something this fork/PR changes.
- `out_of_scope` — real, but not this PR's concern; belongs elsewhere.
- `wont_fix` — acknowledged, but deliberately not fixed (cost, rarity, trade-off).
- `deferred` — acknowledged, fix postponed to a follow-up PR/issue (include the link if given).

Do **not** record: findings the dev agreed with or fixed; CI triage; verification
reports ("test passed"); questions without a dev answer; pure style nits; replies like
"done"/"fixed"/"thanks". If unsure whether the dev rejected it, skip it.
If the auditor later rebutted and the dev conceded, skip it. If the auditor disagreed
and it stayed unresolved, record it with `"agreed": false`.

## Output

Write a JSON array (possibly empty) to the output path you were given. Each element:

```json
{
  "pr": 2808,
  "pr_title": "Select plain or swarm mode for cluster query",
  "base": "antalya-26.8",
  "title": "Probe time budget does not cover object listing",
  "finding": "1-3 sentences: what the auditor claimed, concrete enough to recognize the same claim again.",
  "finding_source": "ai-audit | codex | copilot | qa-review",
  "auditor": "Selfeer",
  "finding_url": "https://github.com/...#issuecomment-...",
  "verdict": "expected | invalid | upstream | out_of_scope | wont_fix | deferred",
  "dev_reasoning": "1-3 sentences: why the dev says it is not a bug, in your own words, precise.",
  "dev_quote": "Short verbatim excerpt (<= 300 chars) of the dev's key sentence.",
  "responder": "ianton-ru",
  "response_url": "https://github.com/...",
  "agreed": true,
  "guidance": "One imperative sentence for future auditors, e.g. 'Do not flag ListObjects time as escaping object_storage_cluster_local_read_probe_ms: listing is required with or without the feature.'",
  "components": ["object-storage-cluster", "s3"],
  "paths": ["src/Storages/ObjectStorage/..."],
  "settings": ["object_storage_cluster_local_read_probe_ms"],
  "keywords": ["probe", "ListObjects", "glob", "brace expansion"]
}
```

Rules for fields:
- `components`: lowercase kebab-case feature areas. Prefer these when they fit:
  `iceberg`, `delta-lake`, `datalake-catalog`, `s3`, `azure`, `gcs`, `object-storage-cluster`,
  `swarm`, `export-partition`, `export-part`, `parquet`, `merge-tree`, `replication`,
  `keeper`, `distributed`, `rbac`, `oauth`, `token-auth`, `settings`, `cache`,
  `filesystem-cache`, `query-cache`, `hive-partitioning`, `ttl`, `alter`, `backup`,
  `ci`, `build`, `system-tables`, `formats`, `functions`, `analyzer`, `aggregate-states`.
  Add new ones only when none fit.
- `paths`: source files mentioned in the thread (`review_thread.path`, code anchors). May be empty.
- `settings`: ClickHouse setting names mentioned. May be empty.
- `keywords`: 3-8 search terms someone re-raising the claim would likely use.
- `agreed`: true if the auditor accepted the explanation or did not contest it.
- Keep URLs exactly as given in the input; use the specific message URL.
- English only, no markdown inside string fields except backticks for identifiers.

When finished, reply with: the number of entries written and one line per entry
(`pr — title — verdict`). Nothing else.
