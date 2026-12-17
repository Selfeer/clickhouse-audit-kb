---
id: "pr1646-join-rewrite-always-uses-left-table-expression"
pr: 1646
pr_title: "26.3 Antalya port - fixes for s3Cluster distributed calls"
base: "antalya-26.3"
pr_state: "merged"
title: "Join rewrite always uses left table expression"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "swarm"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: ["object_storage_cluster_join_mode"]
keywords: ["getLeftTableExpression", "right side join", "updateQueryWithJoinToSendIfNeeded", "s3Cluster", "cluster join"]
applies_to: ["antalya-26.3"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1646#discussion_r3080652916"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1646#discussion_r3081377428"
decided_at: "2026-04-14"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1646: Join rewrite always uses left table expression

## Finding

`updateQueryWithJoinToSendIfNeeded` always takes `join_node->getLeftTableExpression()`, which Codex claimed is wrong when the cluster table function is on the right side of a JOIN under `object_storage_cluster_join_mode='local'`.

## Developer response

The method is only called when the `xxxCluster` table function is the left side of the join, so using the left table expression is correct.

## Quote

> Methoc called when `xxCluster` is on the left side of join.

## Guidance for auditors

Do not flag `updateQueryWithJoinToSendIfNeeded` for using the left table expression; it is only invoked when the cluster function is the left side of the JOIN.
