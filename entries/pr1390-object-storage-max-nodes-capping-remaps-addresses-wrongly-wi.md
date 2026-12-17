---
id: "pr1390-object-storage-max-nodes-capping-remaps-addresses-wrongly-wi"
pr: 1390
pr_title: "26.1 Antalya port - Alternative syntax for cluster functions"
base: "antalya-26.1"
pr_state: "merged"
title: "object_storage_max_nodes capping remaps addresses wrongly with replicas"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "distributed"]
paths: ["src/Interpreters/Cluster.cpp"]
settings: ["object_storage_max_nodes"]
keywords: ["constrainShardInfoAndAddressesToMaxHosts", "ReplicasAsShardsTag", "shard_num", "addresses_with_failover", "max nodes"]
applies_to: ["antalya-26.1"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1390#discussion_r2827587758"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1390#discussion_r2827728410"
decided_at: "2026-02-19"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1390: object_storage_max_nodes capping remaps addresses wrongly with replicas

## Finding

`constrainShardInfoAndAddressesToMaxHosts` indexes `addresses_with_failover` by `shard_num - 1`, which the auditor claimed can repeat across replicas in replicas-as-shards mode, desynchronizing `shards_info` and addresses when `object_storage_max_nodes` is used.

## Developer response

The function is only called from the `Cluster` constructor with `ReplicasAsShardsTag`, where every node is placed into its own shard, so no shard has more than one replica.

## Quote

> `constrainShardInfoAndAddressesToMaxHosts` called from `Cluster` constructor with `ReplicasAsShardsTag`, each node is in separate shard, so no shards with more than one replica.

## Guidance for auditors

Do not flag `shard_num - 1` indexing in `constrainShardInfoAndAddressesToMaxHosts`: it runs only on replicas-as-shards clusters where each shard has exactly one node.
