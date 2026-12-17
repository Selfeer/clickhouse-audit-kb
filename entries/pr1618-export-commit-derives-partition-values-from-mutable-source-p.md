---
id: "pr1618-export-commit-derives-partition-values-from-mutable-source-p"
pr: 1618
pr_title: "Export partition to apache iceberg"
base: "antalya-26.1"
pr_state: "merged"
title: "Export commit derives partition values from mutable source partition state"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "iceberg", "replication"]
paths: ["src/Storages/MergeTree/ExportPartitionUtils.cpp"]
settings: []
keywords: ["getPartitionValuesForIcebergCommit", "partition values", "source partition dropped", "PENDING", "manifest persistence"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "vzakaznikov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4269318321"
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

# PR #1618: Export commit derives partition values from mutable source partition state

## Finding

`ExportPartitionUtils::commit` derives Iceberg partition values via `getPartitionValuesForIcebergCommit` from live active source parts at commit time; if the source partition is dropped or absent locally after files are exported, the commit throws and the task stays PENDING.

## Developer response

The window between part export and commit in which the source partition disappears is tiny, and failing the export in that case is acceptable behavior.

## Quote

> not an issue, this can happen only in a tiny case and it is ok to fail

## Guidance for auditors

Do not flag that export partition commit reads partition values from live source parts rather than the manifest; failing when the source partition vanishes mid-export is accepted.
