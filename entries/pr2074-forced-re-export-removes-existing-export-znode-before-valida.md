---
id: "pr2074-forced-re-export-removes-existing-export-znode-before-valida"
pr: 2074
pr_title: "Export partition - allow non matching partition expressions in case we can prove the destination expression does not split the data"
base: "antalya-26.3"
pr_state: "merged"
title: "Forced re-export removes existing export znode before validation"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "replication", "keeper"]
paths: ["src/Storages/StorageReplicatedMergeTree.cpp"]
settings: ["export_merge_tree_partition_force_export"]
keywords: ["force export", "tryRemoveRecursive", "znode", "exportPartitionToTable", "validation order"]
applies_to: ["antalya-26.3"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2074#issuecomment-5409803412"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2074#issuecomment-5410005449"
decided_at: "2026-08-25"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2074: Forced re-export removes existing export znode before validation

## Finding

In `StorageReplicatedMergeTree::exportPartitionToTable`, `export_merge_tree_partition_force_export = 1` removes the existing export znode via `tryRemoveRecursive` before partition-compatibility validation, so an invalid forced request can cancel an in-progress export and then fail.

## Developer response

The ordering problem predates this PR and is not introduced by it; the developer agreed it should be fixed and tracked it separately in issue https://github.com/Altinity/ClickHouse/issues/2258.

## Quote

> This is not related to this PR specifically, but we should indeed fix it. Should be trivial

## Guidance for auditors

Do not attribute the force-export znode removal before validation to partition-expression PRs; it is pre-existing and tracked in issue #2258.
