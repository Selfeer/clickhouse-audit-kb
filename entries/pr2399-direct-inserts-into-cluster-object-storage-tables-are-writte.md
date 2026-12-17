---
id: "pr2399-direct-inserts-into-cluster-object-storage-tables-are-writte"
pr: 2399
pr_title: "Antalya 26.8: auto-grp-pr-2141: combined port of 13 PRs"
base: "antalya-26.8"
pr_state: "merged"
title: "Direct inserts into cluster object storage tables are written from the initiator"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["object-storage-cluster", "iceberg"]
paths: ["src/Storages/ObjectStorage/StorageObjectStorageCluster.cpp"]
settings: []
keywords: ["StorageObjectStorageCluster::write", "pure_storage", "initiator", "INSERT", "async insert", "NOT_IMPLEMENTED"]
applies_to: ["antalya-26.8"]
finding_source: "commit"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2399/commits/1f53cdb561b23137efe22c14c18007f706602f3b"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2399/commits/1f53cdb561b23137efe22c14c18007f706602f3b"
decided_at: "2026-09-23"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2399: Direct inserts into cluster object storage tables are written from the initiator

## Finding

Direct inserts (`INSERT ... VALUES`, async inserts) into an object storage table with a cluster set are not distributed to cluster nodes; they are written only by the initiator.

## Developer response

`StorageObjectStorageCluster::write` (from the upstream backport of #119214) deliberately writes direct inserts on the initiator through `pure_storage`; the alternative, `IStorageCluster::write`, throws `Method write is not supported` when a cluster name is set.

## Quote

> direct inserts such as `INSERT ... VALUES` and async inserts are written from the initiator via `pure_storage`, instead of reaching `IStorageCluster::write`, which throws `Method write is not supported` when a cluster name is set.

## Guidance for auditors

Do not flag direct INSERTs into a cluster object storage table being written by the initiator only: `StorageObjectStorageCluster::write` does this on purpose.
