---
id: "pr1638-empty-cluster-name-raises-logical-error-instead-of-bad-argum"
pr: 1638
pr_title: "Antalya 25.8: Remote initiator improvements 2"
base: "antalya-25.8"
pr_state: "merged"
title: "Empty cluster name raises LOGICAL_ERROR instead of BAD_ARGUMENTS"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["object-storage-cluster", "swarm"]
paths: ["src/Storages/ObjectStorage/StorageObjectStorageCluster.cpp"]
settings: []
keywords: ["LOGICAL_ERROR", "BAD_ARGUMENTS", "empty cluster", "make_cluster_function", "remote initiator"]
applies_to: ["antalya-25.8"]
finding_source: "review"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1638#discussion_r3100148710"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1638#discussion_r3100368480"
decided_at: "2026-04-17"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1638: Empty cluster name raises LOGICAL_ERROR instead of BAD_ARGUMENTS

## Finding

An empty cluster name in `StorageObjectStorageCluster` raises `LOGICAL_ERROR`, although a missing user argument should be `BAD_ARGUMENTS`.

## Developer response

When the user sets no cluster name, `updateQueryForDistributedEngineIfNeeded` is called with `make_cluster_function=false` and the check is never reached. The check is an internal invariant against coding mistakes, so `LOGICAL_ERROR` is correct.

## Quote

> When user did not set cluster name, `updateQueryForDistributedEngineIfNeeded` must be called with `make_cluster_function=false`, this check is not executed in this case. It is a technical check to be sure I did not make mistake somewhere in code.

## Guidance for auditors

Do not suggest `BAD_ARGUMENTS` for the empty-cluster check in `updateQueryForDistributedEngineIfNeeded`: user input cannot reach it, and it guards an internal invariant.
