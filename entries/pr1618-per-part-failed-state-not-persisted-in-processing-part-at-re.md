---
id: "pr1618-per-part-failed-state-not-persisted-in-processing-part-at-re"
pr: 1618
pr_title: "Export partition to apache iceberg"
base: "antalya-26.1"
pr_state: "merged"
title: "Per-part FAILED state not persisted in processing/<part> at retry exhaustion"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper"]
paths: ["src/Storages/MergeTree/ExportPartitionTaskScheduler.cpp"]
settings: []
keywords: ["handlePartExportFailure", "processing node", "FAILED", "per-part status", "retry budget"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "vzakaznikov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4269615387"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4269627054"
decided_at: "2026-04-17"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1618: Per-part FAILED state not persisted in processing/<part> at retry exhaustion

## Finding

In `handlePartExportFailure`, the set request for the `processing/<part>` payload is queued before status is mutated to FAILED, so the persisted per-part payload can stay PENDING while the export is FAILED.

## Developer response

The inconsistency only affects per-part diagnostics and is very low impact, so it does not need to be addressed.

## Quote

> very low, does not have to be addressed

## Guidance for auditors

Do not report stale PENDING payloads in `processing/<part>` after the export is marked FAILED; this diagnostic inconsistency was accepted.
