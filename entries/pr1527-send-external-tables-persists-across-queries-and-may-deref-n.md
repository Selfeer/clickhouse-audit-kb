---
id: "pr1527-send-external-tables-persists-across-queries-and-may-deref-n"
pr: 1527
pr_title: "Cluster Joins part 2  - global mode"
base: "antalya-26.1"
pr_state: "merged"
title: "send_external_tables persists across queries and may deref null planner_context"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "swarm", "analyzer"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: ["object_storage_cluster_join_mode", "allow_experimental_analyzer"]
keywords: ["send_external_tables", "GLOBAL JOIN", "planner_context", "old analyzer", "external tables", "cluster joins"]
applies_to: ["antalya-26.1"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1527#discussion_r2932250663"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1527#discussion_r2932422211"
decided_at: "2026-03-13"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1527: send_external_tables persists across queries and may deref null planner_context

## Finding

Codex claimed `send_external_tables` on `IStorageCluster` is set only in the GLOBAL-join path and never reset, so later reads (including old-analyzer reads with null `query_info.planner_context`) take the external-table branch and can crash or forward unrelated tables.

## Developer response

`send_external_tables` can only become true with `object_storage_cluster_join_mode='global'`, and that mode with `allow_experimental_analyzer=0` throws in `getQueryProcessingStage`, so the null planner_context path cannot be reached.

## Quote

> `send_external_tables` can be `true` only when `object_storage_cluster_join_mode='global'`. But if `allow_experimental_analyzer=0` with `object_storage_cluster_join_mode='global'`, exception n `getQueryProcessingStage` must be thrown.

## Guidance for auditors

Do not flag a null `planner_context` dereference via `send_external_tables` in `IStorageCluster::read`: global join mode is rejected without the analyzer in `getQueryProcessingStage`.
