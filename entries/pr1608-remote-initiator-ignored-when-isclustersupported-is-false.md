---
id: "pr1608-remote-initiator-ignored-when-isclustersupported-is-false"
pr: 1608
pr_title: "Antalya 26.1; Remote initiator improvements 2"
base: "antalya-26.1"
pr_state: "merged"
title: "Remote initiator ignored when isClusterSupported() is false"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["object-storage-cluster", "swarm", "delta-lake"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: ["object_storage_remote_initiator", "object_storage_remote_initiator_cluster", "object_storage_cluster"]
keywords: ["remote initiator", "isClusterSupported", "readFallBackToPure", "convertToRemote", "local data lake"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1608#issuecomment-4172379341"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1608#issuecomment-4172384162"
decided_at: "2026-04-01"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1608: Remote initiator ignored when isClusterSupported() is false

## Finding

`IStorageCluster::read` now returns early via `readFallBackToPure` when `isClusterSupported()` is false, so `object_storage_remote_initiator` with `object_storage_remote_initiator_cluster` no longer converts the query to `remote(...)` for local Paimon/Delta Lake configurations.

## Developer response

The author states that storages without cluster support are intended to run locally and not be delegated to a remote initiator.

## Quote

> It is expected.

## Guidance for auditors

Do not flag remote-initiator settings being ignored for storages where `isClusterSupported()` is false: falling back to a pure local read is intended.
