---
id: "pr2808-probe-time-budget-does-not-cover-the-listobjects-call"
pr: 2808
pr_title: "Select plain or swarm mode for cluster query"
base: "antalya-26.8"
pr_state: "open"
title: "Probe time budget does not cover the ListObjects call"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "s3"]
paths: ["src/Storages/ObjectStorage/StorageObjectStorageCluster.cpp"]
settings: ["object_storage_cluster_local_read_probe_ms", "object_storage_cluster_local_read_max_tasks", "list_object_keys_size"]
keywords: ["probe", "ListObjects", "glob", "brace expansion", "isSmallEnoughForLocalRead", "planning latency"]
applies_to: ["antalya-26.8"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2808#issuecomment-7736623903"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2808#issuecomment-7765535581"
decided_at: "2026-12-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2808: Probe time budget does not cover the ListObjects call

## Finding

The auditor claimed `object_storage_cluster_local_read_probe_ms` is checked only between `iterator->next` calls, so a glob's first `ListObjects` page blocks planning far past a 1 ms budget, and showed a glob being much slower than an equivalent brace expansion `{a,b}`.

## Developer response

`ListObjects` must be executed for a glob regardless of this feature, so it should not count against the probe budget; the cluster read reuses the iterator. Comparing a glob with a brace expansion is incorrect because a glob needs listing to discover unknown keys, while a brace expansion enumerates all possible names.

## Quote

> Yes, `ListObject` does not under `object_storage_cluster_local_read_probe_ms`, but I think it must not be there. `ListObject` is called when must be called in any case, with or without this feature.

## Guidance for auditors

Do not flag ListObjects time as escaping `object_storage_cluster_local_read_probe_ms`, and do not compare glob vs brace-expansion latency: listing is required with or without the feature.
