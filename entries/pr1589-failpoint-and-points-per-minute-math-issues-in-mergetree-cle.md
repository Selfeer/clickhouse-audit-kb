---
id: "pr1589-failpoint-and-points-per-minute-math-issues-in-mergetree-cle"
pr: 1589
pr_title: "25.8 Stable backport of #91574: Add cleanup thread to MergeTree to avoid cleanup starvation"
base: "stable-25.8"
pr_state: "merged"
title: "Failpoint and points-per-minute math issues in MergeTree cleanup thread backport"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "audit"
components: ["merge-tree", "replication"]
paths: ["src/Storages/StorageMergeTree.cpp", "src/Storages/MergeTree/IMergeTreeCleanupThread.cpp"]
settings: []
keywords: ["cleanup thread", "failpoint", "storage_merge_tree_background_schedule_merge_fail", "points per minute", "backport", "scheduleDataProcessingJob"]
applies_to: ["stable-25.8"]
finding_source: "ai-audit"
auditor: "CarlosFelipeOR"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1589#issuecomment-4915166087"
responder: "ilejn"
response_url: "https://github.com/Altinity/ClickHouse/pull/1589#issuecomment-4915311605"
decided_at: "2026-07-08"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1589: Failpoint and points-per-minute math issues in MergeTree cleanup thread backport

## Finding

Audit claimed `storage_merge_tree_background_schedule_merge_fail` flips the return value after the task is already enqueued, and `IMergeTreeCleanupThread::run` computes `points per minute` as `cleanup_points / (interval_ms * 60000)`.

## Developer response

Both issues look valid but exist identically in the original upstream PR and are not specific to the backport, so nothing needs to be done in this backport.

## Quote

> Both mentioned defects seem valid, not specific for backport, IOW exist in original PR. ... Presumably I don't think that we have anything to do here.

## Guidance for auditors

Do not flag the cleanup-thread failpoint semantics or the `points per minute` log formula in the 25.8 backport; they are inherited from upstream PR 91574.
