# ClickHouse audit knowledge base

Decisions on [`Altinity/ClickHouse`](https://github.com/Altinity/ClickHouse) pull requests
that an audit would otherwise report as defects: rejected audit findings, intended
behavior, known limitations, out-of-scope and deferred items, with the developer's reasoning. AI and QA audits
check here before reporting, so the same point is not raised and argued twice.

Browse: <https://selfeer.github.io/clickhouse-audit-kb/>

- `entries/`: one Markdown file per rejected finding (the source of truth).
- `INDEX.md`: one line per entry, grouped by component. Generated.
- `index.json`: all entries as JSON, with related entries. Generated.
- `llms.txt`: entry point for AI agents fetching the site. Generated.
- `site/index.html`: searchable page with every entry embedded. Generated. Works when
  opened directly from disk; published to GitHub Pages on every push to `main`.
- `kb.py`: search, import, build and harvest. Python standard library only.
- `EXTRACTION.md`: rules for deciding what counts as a rejected finding.
- `EXTRACTION-other-sources.md`: the same for review threads, commits, PR descriptions and issues.
- `harvest/seen.txt`, `harvest/state.json`: everything already reviewed (a comment is keyed
  by its URL and a hash of its text, so an edited comment comes back), and the date of the
  last complete harvest, globally and per `--base` filter. Updated by `kb.py mark-seen`.
- `tests/`: `python3 -m unittest discover -s tests`. Runs in CI and before each Pages deploy.

```bash
python3 kb.py search probe listing --component object-storage-cluster
python3 kb.py check draft-report.md      # match each finding of a draft audit report
python3 kb.py show 2808
python3 kb.py stats
python3 kb.py import new.json && python3 kb.py enrich && python3 kb.py build
python3 kb.py import fixed.json --update                # change existing entries
python3 kb.py set <id> status=resolved resolved_by=<url> last_verified_at=today
python3 kb.py harvest --out /tmp/candidates.json       # new activity since the last harvest
python3 kb.py mark-seen /tmp/candidates.json           # after extracting entries
python3 kb.py followups                                # have deferred items landed?
python3 -m unittest discover -s tests
```

Without a clone, the script reads the published `index.json`:

```bash
curl -fsSL https://raw.githubusercontent.com/Selfeer/clickhouse-audit-kb/main/kb.py -o /tmp/kb.py
python3 /tmp/kb.py search <terms>
```

Agents: see the `audit-kb` skill in `.claude/skills/audit-kb/SKILL.md`.

Initial load (2026-12-17): every PR in `Altinity/ClickHouse` whose base branch is 25.x
or 26.x (Antalya, stable, releases, fips; 1,776 PRs), open and closed.
