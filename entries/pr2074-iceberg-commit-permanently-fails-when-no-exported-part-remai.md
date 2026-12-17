---
id: "pr2074-iceberg-commit-permanently-fails-when-no-exported-part-remai"
pr: 2074
pr_title: "Export partition - allow non matching partition expressions in case we can prove the destination expression does not split the data"
base: "antalya-26.3"
pr_state: "merged"
title: "Iceberg commit permanently fails when no exported part remains locally"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "iceberg", "replication"]
paths: ["src/Storages/MergeTree/ExportPartitionUtils.cpp"]
settings: ["export_merge_tree_partition_task_timeout_seconds"]
keywords: ["NO_SUCH_DATA_PART", "commit liveness", "old_parts_lifetime", "getPartitionSourceBlockForIcebergCommit", "restart"]
applies_to: ["antalya-26.3"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2074#issuecomment-5192401247"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2074#issuecomment-5356326000"
decided_at: "2026-08-20"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2074: Iceberg commit permanently fails when no exported part remains locally

## Finding

`getPartitionSourceBlockForIcebergCommit` requires at least one manifest part in Active or Outdated state; after a restart or on a replica without those parts, the retryable `NO_SUCH_DATA_PART` condition becomes permanent and the export eventually transitions to `FAILED`.

## Developer response

The developer dismissed this finding as not a real issue and, at most, unrelated to this PR's changes.

## Quote

> 2. Seems like AI gibberish. At the very least, not related to this pr

## Guidance for auditors

Do not re-raise 'Iceberg export commit permanently fails once source parts are merged away' against export partition PRs; the developer rejected it repeatedly (retryable by design, other replicas can commit).
