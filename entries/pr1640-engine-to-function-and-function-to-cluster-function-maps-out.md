---
id: "pr1640-engine-to-function-and-function-to-cluster-function-maps-out"
pr: 1640
pr_title: "26.3 Antalya port - Alternative syntax for cluster functions"
base: "antalya-26.3"
pr_state: "merged"
title: "engine_to_function and function_to_cluster_function maps out of sync"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "swarm"]
paths: ["src/Storages/ObjectStorage/StorageObjectStorageCluster.cpp"]
settings: ["object_storage_cluster"]
keywords: ["engine_to_function", "function_to_cluster_function", "DeltaLakeLocal", "gcs", "oss", "cosn", "paimon"]
applies_to: ["antalya-26.3"]
finding_source: "ai-audit"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1640#issuecomment-4420907484"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1640#issuecomment-4430413445"
decided_at: "2026-05-12"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1640: engine_to_function and function_to_cluster_function maps out of sync

## Finding

In `StorageObjectStorageCluster.cpp`, `DeltaLakeLocal`, `COSN`, `GCS`, `OSS` appear in `engine_to_function` but have no entry in `function_to_cluster_function`, which the audit claimed leads to LOGICAL_ERROR when `object_storage_cluster` is set.

## Developer response

The asymmetry is correct: `deltaLakeLocal`, `cosn`, `gcs`, `oss` have no cluster versions, and `paimon` has only a table function and no table engine.

## Quote

> It's correct. `deltaLakeLocal`, `cosn`, `gcs`, `oss` do not have cluster versions. `paimon` does not have table engine, only table function.

## Guidance for auditors

Do not flag mismatches between `engine_to_function` and `function_to_cluster_function`; engines without cluster variants are intentionally absent from the cluster map.
