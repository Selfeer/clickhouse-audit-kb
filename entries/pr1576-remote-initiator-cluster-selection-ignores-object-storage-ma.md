---
id: "pr1576-remote-initiator-cluster-selection-ignores-object-storage-ma"
pr: 1576
pr_title: "Antalya 25.8: remote initiator improvements"
base: "antalya-25.8"
pr_state: "merged"
title: "Remote initiator cluster selection ignores object_storage_max_nodes"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "swarm", "settings"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: ["object_storage_max_nodes", "object_storage_remote_initiator"]
keywords: ["remote initiator", "object_storage_max_nodes", "random node", "cluster selection", "getCluster"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1576#discussion_r2987891589"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1576#discussion_r2988020852"
decided_at: "2026-03-25"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1576: Remote initiator cluster selection ignores object_storage_max_nodes

## Finding

Codex claimed `IStorageCluster::read` builds `remote_initiator_cluster` without the `object_storage_max_nodes` cap, so the remote initiator can be chosen from hosts the setting was meant to exclude.

## Developer response

`object_storage_max_nodes` selects a random subset of nodes, and the remote initiator is also picked randomly; picking a random node from a random subset is equivalent to picking a random node from the full list.

## Quote

> Select random node from random nodes sublist gives the same result as just select random node from full list.

## Guidance for auditors

Do not flag remote-initiator host selection for ignoring `object_storage_max_nodes`; that setting is a random sample, not a health filter, so the result is equivalent.
