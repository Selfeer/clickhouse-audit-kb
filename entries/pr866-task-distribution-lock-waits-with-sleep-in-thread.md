---
id: "pr866-task-distribution-lock-waits-with-sleep-in-thread"
pr: 866
pr_title: "Antalya 25.3: lock_object_storage_task_distribution_ms setting"
base: "antalya-25.3"
pr_state: "merged"
title: "Task distribution lock waits with sleep in thread"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["swarm", "object-storage-cluster", "settings"]
paths: ["src/Storages/ObjectStorage/StorageObjectStorageSource.cpp"]
settings: ["lock_object_storage_task_distribution_ms"]
keywords: ["sleep in thread", "async wait", "task distribution", "TODO", "lock"]
applies_to: ["antalya-25.3"]
finding_source: "review"
auditor: "Enmk"
finding_url: "https://github.com/Altinity/ClickHouse/pull/866#discussion_r2179467851"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/866#discussion_r2180467282"
decided_at: "2025-07-02"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #866: Task distribution lock waits with sleep in thread

## Finding

The `lock_object_storage_task_distribution_ms` wait is implemented with a sleep in the thread, with a TODO to make it asynchronous.

## Developer response

Asynchronous waiting needs deeper investigation and is planned for a separate PR before the code goes upstream. The current code is experimental quality.

## Quote

> I need more deep understanding how to do it, plan to make separate PR later. In any case need to do it before sending to upstream, now it is just experimental level of code quality.

## Guidance for auditors

Do not report the blocking sleep for `lock_object_storage_task_distribution_ms` as a new finding: asynchronous waiting was postponed on purpose.
