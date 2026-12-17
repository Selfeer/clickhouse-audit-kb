---
id: "pr2028-remote-initiator-deferral-sends-plain-s3-instead-of-cluster"
pr: 2028
pr_title: "Allow empty object storage cluster"
base: "antalya-26.3"
pr_state: "closed"
title: "Remote-initiator deferral sends plain `s3()` instead of `*Cluster` rewrite"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "swarm", "s3"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: ["object_storage_remote_initiator", "object_storage_remote_initiator_cluster", "object_storage_cluster", "object_storage_cluster_fallback_to_local_if_empty"]
keywords: ["remote initiator", "s3Cluster rewrite", "make_cluster_function", "rolling upgrade", "fallback to local", "deferral"]
applies_to: ["antalya-26.3"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2028#discussion_r3621267457"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2028#discussion_r3623393680"
decided_at: "2026-07-21"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2028: Remote-initiator deferral sends plain `s3()` instead of `*Cluster` rewrite

## Finding

With `object_storage_remote_initiator=1`, `object_storage_remote_initiator_cluster` set and a non-empty `object_storage_cluster`, the read always takes the pure remote path even when fallback is disabled, bypassing the `s3Cluster`/`icebergCluster` rewrite needed for old ClickHouse versions during rolling upgrades.

## Developer response

Under remote-initiator deferral the initiator must not bake a cluster name into a `*Cluster` function argument: the cluster may be known only on the remote side, and explicit `*Cluster` never applies `object_storage_cluster_fallback_to_local_if_empty`. Plain `s3()`/`iceberg()` with `object_storage_cluster` as a query setting is sent instead; the `*Cluster` rewrite remains for the non-deferred path.

## Quote

> That is intentional and should stay. ... Sending `s3Cluster('name', ...)` (or equivalent) bakes the cluster name into the table-function argument. Explicit `*Cluster` never applies `object_storage_cluster_fallback_to_local_if_empty`

## Guidance for auditors

Do not flag the remote-initiator deferral path for sending plain `s3()`/`iceberg()` with `object_storage_cluster` as a query setting instead of a `*Cluster` call; this is intentional so the remote side resolves the cluster and fallback.
