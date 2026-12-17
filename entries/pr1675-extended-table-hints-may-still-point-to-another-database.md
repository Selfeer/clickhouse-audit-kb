---
id: "pr1675-extended-table-hints-may-still-point-to-another-database"
pr: 1675
pr_title: "Antalya 26.3: DataLakeCatalog: avoid full catalog read for `UNKNOWN_TABLE` typo hints"
base: "antalya-26.3"
pr_state: "merged"
title: "Extended table hints may still point to another database"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "description"
components: ["datalake-catalog"]
paths: []
settings: []
keywords: ["UNKNOWN_TABLE", "typo hints", "getExtendedHintForTable", "getHintForTable"]
applies_to: ["antalya-26.3"]
finding_source: "description"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1675"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/1675"
decided_at: "2026-04-24"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1675: Extended table hints may still point to another database

## Finding

When local hints are skipped for data lake databases, `getHintForTable` can still fall back to `getExtendedHintForTable`, which may suggest a table from another database.

## Developer response

This edge case is known and left as an optional follow-up if it proves undesirable.

## Quote

> In edge cases a suggestion could point at another database's table. If that is undesirable, a follow-up could skip extended hints under the same condition as local enumeration.

## Guidance for auditors

Do not flag cross-database extended hints for data lake UNKNOWN_TABLE errors as a regression; it is a known optional follow-up.
