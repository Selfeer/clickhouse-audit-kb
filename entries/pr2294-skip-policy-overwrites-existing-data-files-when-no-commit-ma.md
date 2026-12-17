---
id: "pr2294-skip-policy-overwrites-existing-data-files-when-no-commit-ma"
pr: 2294
pr_title: "Partition export - fix incomplete data on multi file export after restart"
base: "antalya-26.6"
pr_state: "merged"
title: "Skip policy overwrites existing data files when no commit marker exists"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-part", "export-partition", "s3"]
paths: ["src/Storages/ObjectStorage/MultiFileStorageObjectStorageSink.cpp", "src/Core/Settings.cpp"]
settings: ["export_merge_tree_part_file_already_exists_policy"]
keywords: ["skip policy", "overwrite_data_files", "commit marker", "restart", "file split", "leftover files"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2294#discussion_r3896914333"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2294#issuecomment-5585109240"
decided_at: "2026-09-08"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2294: Skip policy overwrites existing data files when no commit marker exists

## Finding

Without a commit marker, the skip policy sets `overwrite_data_files` and rewrites any existing object at a generated data path, which could destroy unrelated or independently uploaded data contrary to the documented 'skip existing file' semantics.

## Developer response

Files are split on the fly while writing, so after a restart without a commit marker the exporter cannot know how many files to produce without writing; it must either throw or overwrite leftovers from the interrupted attempt. The dev considers the destructive-replacement scenario not a real concern.

## Quote

> In a nutshell, after a re-start, we are obligated to either throw or overwrite - unless the commit file has already been written, that indicates it finished the process at some point

## Guidance for auditors

Do not flag the skip policy overwriting leftover data files when the commit marker is absent: multi-file splitting requires rewriting after an interrupted export.
