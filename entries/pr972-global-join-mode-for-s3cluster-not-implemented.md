---
id: "pr972-global-join-mode-for-s3cluster-not-implemented"
pr: 972
pr_title: "s3cluster joins, part 1"
base: "antalya-25.6.5"
pr_state: "merged"
title: "Global join mode for s3Cluster not implemented"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "description"
components: ["object-storage-cluster", "swarm"]
paths: []
settings: ["object_storage_cluster_join_mode"]
keywords: ["s3Cluster", "join", "global mode", "swarm"]
applies_to: ["antalya-25.6.5"]
finding_source: "description"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/972"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/972"
decided_at: "2025-09-15"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #972: Global join mode for s3Cluster not implemented

## Finding

s3Cluster joins do not support a 'global' mode that sends the right table to swarm nodes.

## Developer response

Global mode is planned for a later separate PR.

## Quote

> 'global' mode (select from right table and send result to swarm nodes to make join on swarm nodes) somewhere later in separate PR.

## Guidance for auditors

Do not flag missing global join mode in the first s3Cluster joins PR; it was deferred.
