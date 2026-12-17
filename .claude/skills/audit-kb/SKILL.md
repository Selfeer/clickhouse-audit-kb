---
name: audit-kb
description: Check the audit knowledge base of findings that Altinity/ClickHouse developers already rejected (by design, invalid, upstream behavior, out of scope, won't fix, deferred) before reporting an audit finding on a PR, and record new rejections afterwards. Use during any PR audit or review (audit-review, distributed-systems-audit, usability-audit, pr-issue-repro, a Codex/AI review), when a developer answers "this is expected", or when asked to update or refresh the audit knowledge base.
---

# Audit knowledge base

The repository [`Selfeer/clickhouse-audit-kb`](https://github.com/Selfeer/clickhouse-audit-kb)
holds decisions on `Altinity/ClickHouse` PRs that an auditor would otherwise report as
defects: rejected audit findings, intended behavior, known limitations, out-of-scope and
deferred items, each with the developer's reasoning. Its purpose: do not re-raise a point that has already been
answered, and do not spend tokens re-deriving it. Browse it at
<https://selfeer.github.io/clickhouse-audit-kb/>.

Each entry is `entries/<id>.md`: JSON-valued frontmatter (pr, base, verdict,
components, paths, settings, keywords, links) and sections Finding, Developer
response, Quote, Guidance for auditors.

Verdicts: `expected` (by design), `invalid` (the finding was wrong), `upstream`
(inherited ClickHouse behavior), `out_of_scope`, `wont_fix`, `deferred` (fix
postponed; check whether it has landed since).

Status says whether the decision still holds: `active`, `needs_review` (someone doubts
it still applies), `resolved` (the code changed, e.g. the deferred fix landed;
`resolved_by` links it), `superseded` (replaced by the entry in `supersedes` of a newer
entry). `search`, `check`, `INDEX.md` and `llms.txt` show only `active` and
`needs_review`; pass `--include-resolved` to see the rest. `applies_to` lists the
branches the decision was made for (by default the PR's base).

## Getting the tool

Use a local clone if there is one (usually a sibling of the ClickHouse or
clickhouse-regression checkout); otherwise download the script, which then reads the
published `index.json`:

```bash
KB=../clickhouse-audit-kb/kb.py
[ -f "$KB" ] || { curl -fsSL https://raw.githubusercontent.com/Selfeer/clickhouse-audit-kb/main/kb.py -o /tmp/kb.py; KB=/tmp/kb.py; }
```

Adding entries needs a clone: `git clone https://github.com/Selfeer/clickhouse-audit-kb`.

## Before reporting findings

Do this once per audit, before writing the report, not per sentence.

1. Write the draft report to a file and check it. Each finding (a `##`/`###` heading or a
   `High:`/`Medium:`/`Low:` line) is matched against the knowledge base; `strong` matches
   are usually the same claim, `possible` ones the same topic:

   ```bash
   python3 $KB check draft-report.md
   ```

2. List the entries for the components the PR touches. Read only those sections of
   `INDEX.md` (one line per entry, with the guidance sentence), not the whole
   file, or run:

   ```bash
   python3 $KB search --component export-partition --limit 200
   ```
3. For a finding you are unsure about, search by its specific terms: the setting, the file,
   the function, the behavior.

   ```bash
   python3 $KB search <terms> [--component iceberg] [--path StorageObjectStorageCluster.cpp] [--setting <name>]
   python3 $KB search <terms> --full     # whole entries for the top hits
   python3 $KB show <id-or-PR-number>
   ```

   In a clone, plain `rg -i <term> entries` works too.
4. When an entry matches (read it with `show` first):
   - Same claim, and the code it relied on is unchanged: drop the finding.
   - Similar, but the new PR changes the premise the developer relied on: keep the
     finding, and cite the entry id and explain what changed.
   - `deferred`: check whether the follow-up landed. If it did not, mention it in one line
     as known and deferred, not as a new defect.
   - The entry's `applies_to` does not include your branch: the reasoning may still carry
     over, but say which entry you relied on.
5. In the report, add one line listing the entries that suppressed findings, so a
   reader can see they were considered.

The knowledge base records developer opinions, not proofs. A rejection that only
applied to one PR's design does not bind another PR. Judge whether the reasoning
carries over.

## After a developer rejects a finding

Add an entry in a clone of the repository. Write a JSON array with one object per rejected finding, using the
schema below, and import it:

```bash
python3 $KB import /tmp/new-entries.json
python3 $KB enrich     # fills decided_at and pr_state from GitHub
python3 $KB build      # regenerates INDEX.md, index.json, llms.txt, site/index.html
git add -A && git commit -m "Add rejected findings from PR #<n>" && git push
```

```json
{
  "pr": 2808, "pr_title": "...", "base": "antalya-26.8",
  "title": "Short name of the claim",
  "finding": "1-3 sentences: what the audit claimed.",
  "finding_source": "ai-audit | codex | copilot | qa-review",
  "auditor": "github login", "finding_url": "https://github.com/...",
  "verdict": "expected | invalid | upstream | out_of_scope | wont_fix | deferred",
  "dev_reasoning": "1-3 sentences: why the developer says it is not a bug.",
  "dev_quote": "Verbatim key sentence, at most 300 characters.",
  "responder": "github login", "response_url": "https://github.com/...",
  "agreed": true,
  "guidance": "One imperative sentence for future auditors.",
  "components": ["object-storage-cluster"], "paths": ["src/..."],
  "settings": ["..."], "keywords": ["..."],
  "source_kind": "audit | review | commit | description | issue",
  "followup": "URL of the follow-up PR or issue, or null",
  "documented_in": "docs path or URL, or null"
}
```

Optional fields: `applies_to` (list of branches, default `[base]`), `decided_at`,
`last_verified_at`, `resolved_by`, `supersedes` (id of the entry this one replaces).
`import` rejects unknown verdicts, wrong types and missing required fields.

To change an entry, either import a corrected object with the same `finding_url` and
`title` using `--update` (fields you leave out or set to null keep their current value;
`id` and `added` never change), or set fields directly:

```bash
python3 $KB import /tmp/fixed.json --update
python3 $KB set <id> verdict=wont_fix last_verified_at=today
python3 $KB set <id> applies_to=antalya-26.8,stable-26.8
```

`agreed: false` means the auditor still disputes the explanation. Record it anyway,
because the developer's position is what the next audit will hit.

`guidance` is the field agents read first. Make it specific enough to match the same
claim and no broader: name the setting, function, or behavior.

## Refreshing from GitHub (every release, or every 2-3 weeks)

Run in a clone of the repository. The ledger `harvest/seen.txt` holds every comment,
commit and description already reviewed, whether or not it produced an entry, and
`harvest/state.json` holds the date of the last complete harvest. A thread comes back only
when it gets a new message or a message in it is edited (keys include a hash of the text),
so nothing is reviewed twice and no date has to be remembered.

Checkpoints are kept per scope. A harvest without `--base` moves the global checkpoint; one
with `--base` moves only the checkpoint for that exact regex and starts from it next time;
`--prs` moves none. A harvest that hit API errors is marked `"complete": false` and moves
none either, so the next run covers the gap. Comments, reviews, threads and commits are
paginated to the end; commits beyond 1000 (giant merge PRs) are skipped with a note.

1. Harvest. By default: PRs updated since the last harvest (minus 3 days of overlap) on any
   25.x+ base branch. Narrow it to the releases you care about with `--base`:

   ```bash
   python3 kb.py harvest --out /tmp/candidates.json
   python3 kb.py harvest --base 'antalya-26\.8|stable-26\.(3|8)' --out /tmp/candidates.json
   ```

2. Extract entries from `candidates` in that file, following `EXTRACTION.md` (audit and
   review conversations) and `EXTRACTION-other-sources.md` (commits, descriptions). Split
   large harvests across subagents, about 40 candidates each. Most candidates contain
   nothing; be strict.
3. Import, then fill dates and PR state. `import` validates the schema and skips likely
   duplicates of existing entries (same PR, similar text); it prints what it skipped.
   Use `--force` only after reading them.

   ```bash
   python3 kb.py import /tmp/new-entries.json && python3 kb.py enrich
   ```

4. Mark the harvest as reviewed. Do this after step 3 even if nothing was imported:

   ```bash
   python3 kb.py mark-seen /tmp/candidates.json
   ```

5. Review deferred entries. `followups` lists them with the state of their follow-up PR or
   issue. When a follow-up merged and fixed the issue, mark the entry resolved rather than
   deleting it, so the history stays searchable. When the follow-up was dropped, change the
   verdict to `wont_fix`.

   ```bash
   python3 kb.py set <id> status=resolved resolved_by=<follow-up URL> last_verified_at=today
   python3 kb.py set <id> verdict=wont_fix last_verified_at=today
   ```

   The command that lists them:

   ```bash
   python3 kb.py followups
   ```

6. `python3 kb.py build`, run `python3 -m unittest discover -s tests`, commit (entries, `harvest/`, generated files) and push. GitHub
   Pages republishes the site.

To change who counts as an auditor, edit `AUDITORS` in `kb.py`. To re-review everything
regardless of dates, use `harvest --all`; the ledger still filters what was seen.
