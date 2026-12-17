---
id: "pr2832-non-deterministic-right-side-join-subquery-computed-separate"
pr: 2832
pr_title: "Add `allow_object_storage_cluster_distributed_join` for whole-query JOIN dispatch"
base: "antalya-26.8"
pr_state: "merged"
title: "Non-deterministic right-side JOIN subquery computed separately per worker"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "swarm", "iceberg", "datalake-catalog"]
paths: ["src/Planner/findDistributedObjectStorageCandidate.cpp"]
settings: ["allow_object_storage_cluster_distributed_join", "parallel_replicas_prefer_local_join"]
keywords: ["non-deterministic subquery", "any()", "distributed join", "partner table", "isSafeIntermediateSubquery", "wrong totals"]
applies_to: ["antalya-26.8"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2832#issuecomment-7144548709"
responder: "VighneshPath"
response_url: "https://github.com/Altinity/ClickHouse/pull/2832#issuecomment-7152953531"
decided_at: "2026-11-25"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2832: Non-deterministic right-side JOIN subquery computed separately per worker

## Finding

The auditor showed that with `allow_object_storage_cluster_distributed_join = 1`, a non-deterministic subquery on the right side of the JOIN (e.g. `any(city) ... GROUP BY id`) is computed independently by each worker, so the initiator merges results no single run would produce; `isSafeIntermediateSubquery` is only applied on the driver's left spine.

## Developer response

Confirmed, but snapshot pinning only guarantees identical input, not identical computation; upstream parallel replicas show the same behavior with `parallel_replicas_prefer_local_join = 1`. Since the setting is experimental and off by default, declining dispatch for non-deterministic partner subqueries will be done in a follow-up PR (tracked in Altinity/ClickHouse#2959).

## Quote

> I can decline the dispatch when a subquery outside the driver path is non-deterministic, so the query runs the normal way. The setting is experimental and off by default, so I can fix it in a new PR and link the issue here.

## Guidance for auditors

Do not re-raise per-worker evaluation of non-deterministic partner subqueries under `allow_object_storage_cluster_distributed_join` as new; it is tracked in https://github.com/Altinity/ClickHouse/issues/2959.
