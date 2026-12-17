---
id: "pr2489-task-retry-delay-is-not-sent-to-upstream-workers"
pr: 2489
pr_title: "Use Antalya protocol for `lock_object_storage_task_distribution_ms` instead of JSON"
base: "antalya-26.6"
pr_state: "merged"
title: "Task retry delay is not sent to upstream workers"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["object-storage-cluster", "swarm"]
paths: []
settings: ["lock_object_storage_task_distribution_ms"]
keywords: ["retry_after_us", "ReadTaskResponse", "Antalya protocol", "version 3", "upstream worker", "task distribution"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2489/commits/e8c8b9fb705460a612f7f3d121e63022f0a07c8c"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2489/commits/e8c8b9fb705460a612f7f3d121e63022f0a07c8c"
decided_at: "2026-10-06"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2489: Task retry delay is not sent to upstream workers

## Finding

The `retry_after_us` delay for `lock_object_storage_task_distribution_ms` is not delivered to upstream workers, which only receive a plain object path.

## Developer response

The delay is carried in the Antalya protocol trailer and appended only when both peers negotiated Antalya protocol version 3, keeping upstream workers compatible.

## Quote

> `retry_after_us` for `lock_object_storage_task_distribution_ms` is appended to `ReadTaskResponse` only when both peers negotiated version 3, so an upstream worker still receives a plain object path.

## Guidance for auditors

Do not flag upstream workers ignoring `lock_object_storage_task_distribution_ms` retry delays: the field is sent only after Antalya protocol version 3 is negotiated.
