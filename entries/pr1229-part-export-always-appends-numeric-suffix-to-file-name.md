---
id: "pr1229-part-export-always-appends-numeric-suffix-to-file-name"
pr: 1229
pr_title: "split large parquet files on part export, preserve entire settings object in part export"
base: "antalya-25.8"
pr_state: "merged"
title: "Part export always appends numeric suffix to file name"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-part", "s3", "parquet"]
paths: ["src/Storages/ObjectStorage/MultiFileStorageObjectStorageSink.cpp"]
settings: ["export_merge_tree_part_max_bytes_per_file", "export_merge_tree_part_max_rows_per_file", "export_merge_tree_part_file_already_exists_policy"]
keywords: ["file suffix", "idempotency", "generateNewFilePath", "multi-file sink", "duplicate export", "file name"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1229#discussion_r2620818367"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1229#discussion_r2620899372"
decided_at: "2025-12-15"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1229: Part export always appends numeric suffix to file name

## Finding

The multi-file sink always appends a numeric suffix (`<base>.1.parquet`) even when split limits are 0, so re-exports after upgrade do not detect the old `<base>.parquet`, breaking idempotency and `export_merge_tree_part_file_already_exists_policy`.

## Developer response

The naming change is intentional and accepted; users are expected to be aware of it. Codex re-raised it later in the same PR and the dev dismissed it again as already discussed.

## Quote

> This is true, but also ok. Users should be aware of this.

## Guidance for auditors

Do not flag the always-present numeric suffix in exported part file names (`.1.parquet`) as an idempotency regression: it is intended behavior of the multi-file export sink.
