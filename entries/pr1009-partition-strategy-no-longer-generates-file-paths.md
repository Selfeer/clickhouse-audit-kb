---
id: "pr1009-partition-strategy-no-longer-generates-file-paths"
pr: 1009
pr_title: "simple export part"
base: "antalya-25.6.5"
pr_state: "merged"
title: "Partition strategy no longer generates file paths"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["export-part", "s3", "hive-partitioning"]
paths: ["src/Storages/IPartitionStrategy.cpp"]
settings: []
keywords: ["IPartitionStrategy", "ObjectStorageFilePathGenerator", "part name", "file path", "decouple"]
applies_to: ["antalya-25.6.5"]
finding_source: "review"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1009#discussion_r2340756179"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1009#discussion_r2341976925"
decided_at: "2025-09-11"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1009: Partition strategy no longer generates file paths

## Finding

Path-generation methods were removed from `IPartitionStrategy`, so the partition strategy no longer builds file names and paths as it does upstream; the reason is unclear and may be unrelated to export part.

## Developer response

Export part must preserve MergeTree part names, so the author deliberately decoupled path generation from partition-key computation. Paths are now produced by `ObjectStorageFilePathGenerator`, and the partition strategy only computes partition keys.

## Quote

> One of the requirements of this PR is to preserve part names, so I chose to decouple (i.e, remove the path methods from the partition strategy) and leave it only for partition key computation.

## Guidance for auditors

Do not flag the missing path methods in `IPartitionStrategy` as a regression: path generation intentionally moved to `ObjectStorageFilePathGenerator` so exported parts keep their names.
