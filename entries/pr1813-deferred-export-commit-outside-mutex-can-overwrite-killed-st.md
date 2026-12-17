---
id: "pr1813-deferred-export-commit-outside-mutex-can-overwrite-killed-st"
pr: 1813
pr_title: "dont commit while holding the lock on cleanup thread"
base: "antalya-26.3"
pr_state: "merged"
title: "Deferred export commit outside mutex can overwrite KILLED status"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "replication", "keeper"]
paths: ["src/Storages/MergeTree/ExportPartitionManifestUpdatingTask.cpp"]
settings: []
keywords: ["killExportPartition", "KILLED", "COMPLETED", "export_merge_tree_partition_mutex", "commit race", "cleanup thread"]
applies_to: ["antalya-26.3"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1813#discussion_r3274081585"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1813#discussion_r3274100373"
decided_at: "2026-05-20"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1813: Deferred export commit outside mutex can overwrite KILLED status

## Finding

Codex claimed that running `ExportPartitionUtils::commit` after releasing `export_merge_tree_partition_mutex` races with `killExportPartition`: kill can set `/status` to KILLED while the commit is in flight, and the commit then writes COMPLETED with an unconditional `trySet(..., -1)`, losing the cancellation.

## Developer response

The developer accepted the narrow race as tolerable in exchange for not committing while holding the lock on the cleanup thread.

## Quote

> I think  we can live with it for now

## Guidance for auditors

Do not re-raise the race between the deferred cleanup commit and `killExportPartition` overwriting KILLED with COMPLETED as a new finding; it was knowingly accepted.
