---
id: "pr1527-object-storage-cluster-join-mode-global-overrides-parallel-r"
pr: 1527
pr_title: "Cluster Joins part 2  - global mode"
base: "antalya-26.1"
pr_state: "merged"
title: "object_storage_cluster_join_mode=global overrides parallel_replicas_prefer_local_join"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "distributed", "analyzer", "settings"]
paths: ["src/Storages/buildQueryTreeForShard.cpp"]
settings: ["object_storage_cluster_join_mode", "parallel_replicas_prefer_local_join"]
keywords: ["rewriteJoinToGlobalJoin", "prefer_local_join", "parallel replicas", "GLOBAL JOIN", "setting priority"]
applies_to: ["antalya-26.1"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1527#discussion_r2974826182"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1527#discussion_r2974882335"
decided_at: "2026-03-23"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1527: object_storage_cluster_join_mode=global overrides parallel_replicas_prefer_local_join

## Finding

Codex claimed tying `prefer_local_join` to `object_storage_cluster_join_mode` inside the shared `rewriteJoinToGlobalJoin` visitor makes unrelated parallel-replica queries ignore `parallel_replicas_prefer_local_join` when the session sets global mode.

## Developer response

The override is intentional: `object_storage_cluster_join_mode=global` has priority over `parallel_replicas_prefer_local_join` in this visitor.

## Quote

> Yes, `object_storage_cluster_join_mode=global` has priority and oveerides `parallel_replicas_prefer_local_join` setting here.

## Guidance for auditors

Do not flag `object_storage_cluster_join_mode='global'` overriding `parallel_replicas_prefer_local_join` in `buildQueryTreeForShard.cpp`; the priority is by design.
