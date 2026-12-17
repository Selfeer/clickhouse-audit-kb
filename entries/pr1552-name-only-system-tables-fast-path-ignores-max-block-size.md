---
id: "pr1552-name-only-system-tables-fast-path-ignores-max-block-size"
pr: 1552
pr_title: "Antalya 26.1 Backport of #97062 - Improve catalog show tables query"
base: "antalya-26.1"
pr_state: "merged"
title: "Name-only system.tables fast path ignores max_block_size"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "review"
components: ["system-tables", "datalake-catalog"]
paths: ["src/Storages/System/StorageSystemTables.cpp"]
settings: ["max_block_size"]
keywords: ["fillTableNamesOnly", "SHOW TABLES", "max_block_size", "oversized block", "system.tables"]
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

# PR #1552: Name-only system.tables fast path ignores max_block_size

## Finding

The name-only `system.tables` / `SHOW TABLES` fast path for datalake databases (`fillTableNamesOnly`) appends all tables of a database in one chunk and does not honor `max_block_size`.

## Developer response

The behavior is identical in the upstream PR being backported and has low practical impact, so only the failpoint leak was fixed in the backport.

## Quote

> 1. Unbounded block size | Yes | Yes | Nice-to-have, low practical impact

## Guidance for auditors

Do not flag `fillTableNamesOnly` emitting oversized blocks beyond `max_block_size` as a backport defect: it matches upstream #97062.
