---
id: "pr1512-manifest-parse-fails-on-legacy-metadata-json-without-filenam"
pr: 1512
pr_title: "add setting to define filename pattern for part exports"
base: "antalya-25.8"
pr_state: "merged"
title: "Manifest parse fails on legacy metadata.json without filename_pattern"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "replication", "keeper"]
paths: ["src/Storages/ExportReplicatedMergeTreePartitionManifest.h", "src/Storages/MergeTree/ExportPartitionManifestUpdatingTask.cpp", "src/Storages/StorageReplicatedMergeTree.cpp"]
settings: ["export_merge_tree_part_filename_pattern"]
keywords: ["filename_pattern", "metadata.json", "legacy manifest", "upgrade", "backward compatibility"]
applies_to: ["antalya-25.8"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1512#issuecomment-4082883263"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1512#issuecomment-4083187169"
decided_at: "2026-03-18"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1512: Manifest parse fails on legacy metadata.json without filename_pattern

## Finding

Audit claimed export-partition manifest deserialization unconditionally reads the new `filename_pattern` key, so metadata created by older builds would throw during background polling, export info queries and kill/cancel after upgrade.

## Developer response

The author rejected the finding outright as not an issue (same rejection as on the 26.1 version, PR 1490); the auditor then marked the PR verified.

## Quote

> Not an issue

## Guidance for auditors

Do not flag the required `filename_pattern` key in `ExportReplicatedMergeTreePartitionManifest::fromJsonString` as a backward-compatibility defect; it was rejected as not an issue.
