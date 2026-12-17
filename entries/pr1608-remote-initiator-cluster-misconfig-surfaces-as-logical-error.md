---
id: "pr1608-remote-initiator-cluster-misconfig-surfaces-as-logical-error"
pr: 1608
pr_title: "Antalya 26.1; Remote initiator improvements 2"
base: "antalya-26.1"
pr_state: "merged"
title: "Remote initiator cluster misconfig surfaces as LOGICAL_ERROR"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "distributed"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: ["object_storage_remote_initiator_cluster"]
keywords: ["LOGICAL_ERROR", "getClusterWithReplicasAsShards", "empty cluster", "shard size", "remote initiator"]
applies_to: ["antalya-26.1"]
finding_source: "qa-review"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1608#issuecomment-4305350174"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1608#issuecomment-4305605108"
decided_at: "2026-04-23"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1608: Remote initiator cluster misconfig surfaces as LOGICAL_ERROR

## Finding

Usability audit claimed `Empty cluster X` and `Size of shard N in cluster X is not equal 1` are raised as `LOGICAL_ERROR` for operator misconfiguration of `object_storage_remote_initiator_cluster`.

## Developer response

An empty cluster is a user error, and a shard with more than one replica cannot occur because the cluster is obtained via `getClusterWithReplicasAsShards`, which turns every replica into its own shard.

## Quote

> cluster with more than one replica in shards is impossible here - cluster is extracted with `getClusterWithReplicasAsShards` methos, each replica is converted in separate shard.

## Guidance for auditors

Do not flag the multi-replica-shard `LOGICAL_ERROR` in remote initiator selection as reachable; `getClusterWithReplicasAsShards` guarantees one replica per shard.
