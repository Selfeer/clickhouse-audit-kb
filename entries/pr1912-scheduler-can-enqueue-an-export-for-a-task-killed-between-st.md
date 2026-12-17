---
id: "pr1912-scheduler-can-enqueue-an-export-for-a-task-killed-between-st"
pr: 1912
pr_title: "Replace the export partition local manifests lock by a multiversion container"
base: "antalya-26.3"
pr_state: "merged"
title: "Scheduler can enqueue an export for a task killed between status check and enqueue"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "replication", "keeper"]
paths: ["src/Storages/MergeTree/ExportPartitionTaskScheduler.cpp"]
settings: []
keywords: ["KILL EXPORT PARTITION", "MultiVersion", "scheduler race", "KILLED status", "exportPartToTable", "commit lock"]
applies_to: ["antalya-26.3"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1912#discussion_r3481565027"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1912#discussion_r3481578138"
decided_at: "2026-06-26"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1912: Scheduler can enqueue an export for a task killed between status check and enqueue

## Finding

Because the export partition scheduler holds only a lock-free `MultiVersion` snapshot, `KILL EXPORT PARTITION` or the timeout path can set `/status` to `KILLED` after the scheduler's ZooKeeper status check but before it calls `exportPartToTable`, so a killed task can still write files and move a part to `processed`.

## Developer response

Writing part files after a kill is acceptable because the data is never committed: kill takes the commit lock and the commit re-checks the task status after acquiring it, so a killed export cannot be published.

## Quote

> That's totally ok as it won't commit the data.

## Guidance for auditors

Do not flag a killed export partition task still exporting part files as a bug; only flag it if the killed task can reach the commit, which is serialized by the commit lock and a status re-check.
