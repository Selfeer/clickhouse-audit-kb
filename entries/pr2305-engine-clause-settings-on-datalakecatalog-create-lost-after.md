---
id: "pr2305-engine-clause-settings-on-datalakecatalog-create-lost-after"
pr: 2305
pr_title: "Native `CREATE TABLE` / `DROP TABLE` for DataLakeCatalog; optionally prune on `DROP`"
base: "antalya-26.6"
pr_state: "merged"
title: "Engine-clause SETTINGS on DataLakeCatalog CREATE lost after restart"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["datalake-catalog", "iceberg", "settings"]
paths: ["src/Interpreters/InterpreterCreateQuery.cpp", "src/Databases/DataLake/DatabaseDataLake.cpp"]
settings: ["iceberg_use_version_hint"]
keywords: ["engine SETTINGS", "restart", "findUnsupportedDatalakeStorageClause", "tryGetTableImpl", "version-hint.text", "Glue"]
applies_to: ["antalya-26.6"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2305#issuecomment-5999014441"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2305#issuecomment-6012939313"
decided_at: "2026-10-06"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2305: Engine-clause SETTINGS on DataLakeCatalog CREATE lost after restart

## Finding

Explicit-engine CREATE in a DataLakeCatalog database accepts per-table engine SETTINGS (e.g. `iceberg_use_version_hint = 1`) but nothing persists them; on reopen `tryGetTableImpl` rebuilds settings only from database settings, so they silently revert after restart.

## Developer response

The author judged the findings non-blocking and will fix them in subsequent PRs, most likely when porting to 26.8.

## Quote

> None of those findings are really blocking us, and I will fix them in subsequent PRs, most likely when porting onto 26.8

## Guidance for auditors

Before re-raising non-persisted engine SETTINGS for DataLakeCatalog tables on 26.6, check whether the 26.8 port fixed it; it was knowingly deferred.
