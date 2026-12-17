---
id: "pr1561-getnexttask-returns-a-file-it-just-re-queued-for-a-lost-repl"
pr: 1561
pr_title: "Antalya 25.8: Fix use after free in rescheduleTasksFromReplica"
base: "antalya-25.8"
pr_state: "merged"
title: "getNextTask returns a file it just re-queued for a lost replica"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "swarm"]
paths: ["src/Storages/ObjectStorage/StorageObjectStorageStableTaskDistributor.cpp"]
settings: []
keywords: ["getNextTask", "rescheduleTasksFromReplica", "duplicate processing", "replica lost", "task distributor", "processPacket"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1561#discussion_r2966435353"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1561#discussion_r2967097328"
decided_at: "2026-03-20"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1561: getNextTask returns a file it just re-queued for a lost replica

## Finding

Codex claimed that when `getNextTask` detects its replica was removed, it re-enqueues the file into `unprocessed_files` but still returns it, so if `rescheduleTasksFromReplica` runs concurrently the same object can be processed twice.

## Developer response

`getNextTask` (via `processReadTaskRequest`) and `rescheduleTasksFromReplica` are both called from `processPacket` for the same replica, so they cannot run simultaneously for one replica; only a misleading code comment was fixed.

## Quote

> `getNextTask` calls from `processReadTaskRequest`, what is called form `processPacket` as well as `rescheduleTasksFromReplica`. So `rescheduleTasksFromReplica` can't be called for the same replica simultaneously with `getNextTask`.

## Guidance for auditors

Do not flag a duplicate-processing race between `getNextTask` and `rescheduleTasksFromReplica` for the same replica; both are serialized through `processPacket`.
