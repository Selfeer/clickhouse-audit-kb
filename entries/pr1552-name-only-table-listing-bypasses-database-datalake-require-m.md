---
id: "pr1552-name-only-table-listing-bypasses-database-datalake-require-m"
pr: 1552
pr_title: "Antalya 26.1 Backport of #97062 - Improve catalog show tables query"
base: "antalya-26.1"
pr_state: "merged"
title: "Name-only table listing bypasses database_datalake_require_metadata_access"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "review"
components: ["system-tables", "datalake-catalog", "settings"]
paths: ["src/Storages/System/StorageSystemTables.cpp"]
settings: ["database_datalake_require_metadata_access"]
keywords: ["require_metadata_access", "SHOW TABLES", "name-only", "fast path", "metadata access"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1552#issuecomment-4089747615"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1552#issuecomment-4089747615"
decided_at: "2026-03-19"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1552: Name-only table listing bypasses database_datalake_require_metadata_access

## Finding

With `database_datalake_require_metadata_access=1`, `SHOW TABLES` and name-only `system.tables` queries succeed and reveal table names even when fetching table metadata would fail.

## Developer response

Same behavior exists upstream, and listing names without metadata access is arguably the correct behavior for a name-only query, so it was not changed.

## Quote

> 2. require_metadata_access bypassed | Technically yes | Yes | Arguable — current behavior is arguably correct

## Guidance for auditors

Do not flag name-only `SHOW TABLES` skipping `database_datalake_require_metadata_access` checks: inherited from upstream and considered acceptable.
