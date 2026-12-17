---
id: "pr2294-commit-marker-accepted-without-verifying-referenced-data-obj"
pr: 2294
pr_title: "Partition export - fix incomplete data on multi file export after restart"
base: "antalya-26.6"
pr_state: "merged"
title: "Commit marker accepted without verifying referenced data objects exist"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-part", "export-partition", "s3"]
paths: ["src/Storages/ObjectStorage/MultiFileStorageObjectStorageSink.cpp"]
settings: ["export_merge_tree_part_file_already_exists_policy"]
keywords: ["commit marker", "skip policy", "missing object", "FILE_ALREADY_EXISTS", "multi file export", "COMPLETED"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2294#discussion_r3896914329"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2294#discussion_r3917285985"
decided_at: "2026-09-02"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2294: Commit marker accepted without verifying referenced data objects exist

## Finding

When the per-part commit marker exists, the skip policy treats the export as completed and reports all recorded paths without checking that each referenced data object still exists, so a deleted or expired object yields a COMPLETED export with missing data.

## Developer response

If the commit and data files were written at some point, the export is complete; later corruption or deletion by a third-party application is not the exporter's concern.

## Quote

> If commit and data files were written at any point, we should mark it as completed regardless if a 3rd party application has corrupted it.

## Guidance for auditors

Do not require export to re-validate objects listed in an existing commit marker: a present marker means the export completed, regardless of later external deletion.
