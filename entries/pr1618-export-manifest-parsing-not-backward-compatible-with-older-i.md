---
id: "pr1618-export-manifest-parsing-not-backward-compatible-with-older-i"
pr: 1618
pr_title: "Export partition to apache iceberg"
base: "antalya-26.1"
pr_state: "merged"
title: "Export manifest parsing not backward compatible with older in-flight manifests"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper"]
paths: ["src/Storages/ExportReplicatedMergeTreePartitionManifest.h", "src/Storages/StorageReplicatedMergeTree.cpp"]
settings: ["write_full_path_in_iceberg_metadata"]
keywords: ["backward compatibility", "rolling upgrade", "manifest parsing", "fromJsonString", "in-flight exports"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "vzakaznikov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4269318321"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4269627054"
decided_at: "2026-04-17"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1618: Export manifest parsing not backward compatible with older in-flight manifests

## Finding

`ExportReplicatedMergeTreePartitionManifest::fromJsonString` treats the new `write_full_path_in_iceberg_metadata` field as mandatory, so manifests written by older binaries fail to parse after a rolling upgrade.

## Developer response

The export partition feature is new and has no users yet, so backward compatibility of its ZooKeeper manifests is not required at this stage.

## Quote

> not an issue, we don't need to be backwards compatible at this point - no users so far

## Guidance for auditors

Do not flag missing backward compatibility of export partition ZooKeeper manifest fields across upgrades; the feature is experimental and compatibility is not yet required.
