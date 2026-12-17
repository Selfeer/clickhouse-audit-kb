---
id: "pr1150-parts-exported-with-old-and-new-schemas-after-restart"
pr: 1150
pr_title: "Fix crash due to incompatible headers when mutation changed the schema between scheduling and executing part exports"
base: "antalya-25.8"
pr_state: "merged"
title: "Parts exported with old and new schemas after restart"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "review"
components: ["export-part"]
paths: []
settings: []
keywords: ["schema change", "replica restart", "export part", "metadata snapshot", "mixed schema"]
applies_to: ["antalya-25.8"]
finding_source: "review"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1150#pullrequestreview-3491677346"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1150#issuecomment-3562298799"
decided_at: "2025-11-21"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1150: Parts exported with old and new schemas after restart

## Finding

If a node exports some parts with the old schema, the schema changes, the replica restarts and reloads it, the remaining parts are exported with the new schema, producing inconsistent output.

## Developer response

EXPORT PART exports only the parts the user explicitly requests, each with the snapshot captured at query time; mixed-schema exports of a set of parts are a partition-export concern, not part export.

## Quote

> This will only happen if the user requests those news parts to be esportes. Remember, this is the export part functionality - not export partition.

## Guidance for auditors

Do not flag mixed-schema output across separate EXPORT PART requests: each request exports one user-chosen part with its own query-time metadata snapshot.
