---
id: "pr2481-storageobjectstoragecluster-write-always-writes-on-the-initi"
pr: 2481
pr_title: "Antalya 26.6: Bump to 26.6.8"
base: "antalya-26.6"
pr_state: "merged"
title: "StorageObjectStorageCluster::write always writes on the initiator"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["object-storage-cluster", "iceberg"]
paths: ["src/Storages/ObjectStorage/StorageObjectStorageCluster.cpp"]
settings: []
keywords: ["StorageObjectStorageCluster::write", "initiator", "cluster insert", "parallel replicas", "Iceberg write"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2481/commits/9a5a9d4e77c708989fcc941774f36abbf06a366b"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2481/commits/9a5a9d4e77c708989fcc941774f36abbf06a366b"
decided_at: "2026-10-06"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2481: StorageObjectStorageCluster::write always writes on the initiator

## Finding

Inserts into a cluster object storage table (including parallel-replica Iceberg writes) are performed only on the initiator rather than spread across the cluster.

## Developer response

On this branch `StorageObjectStorageCluster::write` always writes on the initiator by design; the tests `test_cluster_insert` and `test_writes_parallel_replicas_no_catalog` were adjusted to that behavior.

## Quote

> `StorageObjectStorageCluster::write` always writes on the initiator,

## Guidance for auditors

Do not flag cluster object storage INSERTs running only on the initiator as a missing distributed write: it is the intended behavior of `StorageObjectStorageCluster::write`.
