---
id: "pr2482-json-still-used-with-lock-object-storage-task-distribution-m"
pr: 2482
pr_title: "Use Antalya protocol for Iceberg metadata instead of JSON"
base: "antalya-26.6"
pr_state: "merged"
title: "JSON still used with lock_object_storage_task_distribution_ms"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "description"
components: ["iceberg", "swarm", "object-storage-cluster"]
paths: []
settings: ["lock_object_storage_task_distribution_ms"]
keywords: ["Antalya protocol", "JSON", "task distribution", "Iceberg metadata"]
applies_to: ["antalya-26.6"]
finding_source: "description"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2482"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2482"
decided_at: "2026-10-06"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2482: JSON still used with lock_object_storage_task_distribution_ms

## Finding

Iceberg metadata is still sent as JSON when `lock_object_storage_task_distribution_ms` is used.

## Developer response

Removing JSON for that feature is planned in a separate PR.

## Quote

> JSON is still used with `lock_object_storage_task_distribution_ms` feature, I am planning to remove it later in separate PR.

## Guidance for auditors

Do not flag remaining JSON commands with `lock_object_storage_task_distribution_ms` in this PR; removal is deferred.
