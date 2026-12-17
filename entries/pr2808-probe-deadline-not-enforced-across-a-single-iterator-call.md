---
id: "pr2808-probe-deadline-not-enforced-across-a-single-iterator-call"
pr: 2808
pr_title: "Select plain or swarm mode for cluster query"
base: "antalya-26.8"
pr_state: "open"
title: "Probe deadline not enforced across a single iterator call"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "s3"]
paths: ["src/Storages/ObjectStorage/StorageObjectStorageCluster.cpp"]
settings: ["object_storage_cluster_local_read_probe_ms", "object_storage_cluster_local_read_max_tasks"]
keywords: ["probe deadline", "local read", "iterator next", "planning latency", "time budget"]
applies_to: ["antalya-26.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2808#discussion_r4493975978"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2808#discussion_r4495823861"
decided_at: "2026-11-06"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2808: Probe deadline not enforced across a single iterator call

## Finding

Codex claimed that when `iterator->next(0)` starts just before the probe deadline and a slow listing returns `nullptr` after it, the probe marks the read local without rechecking elapsed time, so `object_storage_cluster_local_read_probe_ms` neither bounds planning latency nor keeps over-budget listings distributed.

## Developer response

The developer considered this edge case not critical and did not change the probe logic.

## Quote

> I think this is not critical.

## Guidance for auditors

Do not report that a single in-flight `iterator->next` call can overrun `object_storage_cluster_local_read_probe_ms`: the author accepted this as non-critical.
