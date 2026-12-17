---
id: "pr2832-distributed-join-dispatch-only-walks-inner-all-left-joins-ov"
pr: 2832
pr_title: "Add `allow_object_storage_cluster_distributed_join` for whole-query JOIN dispatch"
base: "antalya-26.8"
pr_state: "merged"
title: "Distributed JOIN dispatch only walks INNER ALL / LEFT joins over catalog tables"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["object-storage-cluster", "datalake-catalog", "iceberg"]
paths: []
settings: ["object_storage_cluster_join_mode", "allow_object_storage_cluster_distributed_join"]
keywords: ["distributed join", "object_storage_cluster_join_mode", "findDistributedObjectStorageCandidate", "INNER ALL", "LEFT JOIN", "catalog table"]
applies_to: ["antalya-26.8"]
finding_source: "commit"
auditor: "VighneshPath"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2832/commits/5d0d31528181cee0eec67c526df13df33469b114"
responder: "VighneshPath"
response_url: "https://github.com/Altinity/ClickHouse/pull/2832/commits/5d0d31528181cee0eec67c526df13df33469b114"
decided_at: "2026-11-12"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2832: Distributed JOIN dispatch only walks INNER ALL / LEFT joins over catalog tables

## Finding

`object_storage_cluster_join_mode='distributed'` does not send every JOIN query whole to the cluster: only queries whose driving table is a DataLake catalog table with a cluster, reached through `INNER ALL`/`LEFT` joins and non-combining subqueries, with all other tables being catalog tables.

## Developer response

The mode is designed so each node joins over its share of the driver's files and the initiator only merges partial states; that is correct only for join shapes that preserve driver rows, so `findDistributedObjectStorageCandidate` restricts the walk to `INNER ALL`/`LEFT` joins and catalog tables.

## Quote

> findDistributedObjectStorageCandidate walks the left side of the query, through `INNER ALL`/`LEFT` joins and subqueries that do not combine rows, to the driver. Every other table must be a catalog table

## Guidance for auditors

Do not flag RIGHT/FULL joins or non-catalog tables falling back from whole-query distributed JOIN dispatch: the mode is restricted to `INNER ALL`/`LEFT` joins over catalog tables by design.
