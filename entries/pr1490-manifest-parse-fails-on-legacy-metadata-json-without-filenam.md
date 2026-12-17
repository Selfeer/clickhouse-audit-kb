---
id: "pr1490-manifest-parse-fails-on-legacy-metadata-json-without-filenam"
pr: 1490
pr_title: "add setting to define filename pattern for part exports"
base: "antalya-26.1"
pr_state: "merged"
title: "Manifest parse fails on legacy metadata.json without filename_pattern"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "replication", "keeper"]
paths: ["src/Storages/ExportReplicatedMergeTreePartitionManifest.h", "src/Storages/StorageReplicatedMergeTree.cpp", "src/Storages/MergeTree/ExportPartitionManifestUpdatingTask.cpp"]
settings: ["export_merge_tree_part_filename_pattern"]
keywords: ["filename_pattern", "metadata.json", "backward compatibility", "manifest deserialization", "upgrade", "fromJsonString"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1490#issuecomment-4031682060"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1490#issuecomment-4032004721"
decided_at: "2026-03-10"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1490: Manifest parse fails on legacy metadata.json without filename_pattern

## Finding

Audit claimed `ExportReplicatedMergeTreePartitionManifest::fromJsonString` unconditionally reads `filename_pattern`, so export-partition `metadata.json` entries written before the PR would throw on upgrade and break cancel/list/overwrite-check paths.

## Developer response

The PR author dismissed the backward-compatibility concern for persisted export manifests as not relevant, without further elaboration; the same finding was rejected again on the 25.8 port (PR 1512).

## Quote

> 1 is not relevant

## Guidance for auditors

Do not flag the missing-key `filename_pattern` read in the export partition manifest as an upgrade-compatibility defect; the author has rejected it as not relevant on both 26.1 and 25.8.
