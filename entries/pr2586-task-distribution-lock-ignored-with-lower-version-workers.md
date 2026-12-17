---
id: "pr2586-task-distribution-lock-ignored-with-lower-version-workers"
pr: 2586
pr_title: "Antalya 26.8, frontports: Send Iceberg file statistics and task retry delay in the Antalya protocol trailer"
base: "antalya-26.8"
pr_state: "merged"
title: "Task distribution lock ignored with lower-version workers"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["swarm", "object-storage-cluster", "iceberg"]
paths: []
settings: ["lock_object_storage_task_distribution_ms"]
keywords: ["protocol trailer", "retry_after_us", "task distribution lock", "ReadTaskResponse", "mixed versions"]
applies_to: ["antalya-26.8"]
finding_source: "description"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2586"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2586"
decided_at: "2026-10-18"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2586: Task distribution lock ignored with lower-version workers

## Finding

If any worker negotiated an Antalya protocol version below 3, `lock_object_storage_task_distribution_ms` is ignored for the whole query, and prefetch does not wait on `retry_after_us`.

## Developer response

Disabling the lock keeps every task path a plain object key so upstream/older workers never misread it; this is the intended compatibility behavior.

## Quote

> If any worker negotiated a lower version, the lock is ignored for the query and every task path stays an object key. Prefetch does not wait on `retry_after_us`

## Guidance for auditors

Do not flag the task distribution lock being ignored when a worker has an older protocol, or prefetch not waiting on `retry_after_us`; both are intended.
