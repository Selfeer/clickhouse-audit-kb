---
id: "pr1150-export-partition-still-fails-on-schema-change-between-schedu"
pr: 1150
pr_title: "Fix crash due to incompatible headers when mutation changed the schema between scheduling and executing part exports"
base: "antalya-25.8"
pr_state: "merged"
title: "Export partition still fails on schema change between scheduling and execution"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["export-partition", "export-part", "alter"]
paths: []
settings: []
keywords: ["schema mismatch", "metadata snapshot", "TOCTOU", "mutation", "export partition", "headers"]
applies_to: ["antalya-25.8"]
finding_source: "description"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1150#issuecomment-3554018534"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1150#issuecomment-3554018534"
decided_at: "2025-11-19"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1150: Export partition still fails on schema change between scheduling and execution

## Finding

The metadata-snapshot fix covers only EXPORT PART; EXPORT PARTITION does not run (schema mismatch) when a mutation changes the source schema after the export was scheduled.

## Developer response

The author knowingly shipped the fix for part export only; the partition export schema mismatch was left for later because export partition is experimental.

## Quote

> This PR fixes the issue for export part, but the export partition will not run because of schema mismatch. I need to look into that. It is ok to ship this as is since export partition is experimental

## Guidance for auditors

Do not flag the missing schema-snapshot handling for EXPORT PARTITION in PR #1150: it was knowingly limited to EXPORT PART because export partition is experimental.
