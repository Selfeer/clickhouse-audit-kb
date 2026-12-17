---
id: "pr1177-export-partition-manifest-requires-new-lock-inside-the-task"
pr: 1177
pr_title: "Improvements to partition export"
base: "antalya-25.8"
pr_state: "closed"
title: "Export partition manifest requires new lock_inside_the_task key"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper"]
paths: ["src/Storages/ExportReplicatedMergeTreePartitionManifest.h"]
settings: []
keywords: ["manifest", "backward compatibility", "fromJsonString", "lock_inside_the_task", "metadata.json", "upgrade"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1177#discussion_r2611461521"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1177#discussion_r2611494217"
decided_at: "2025-12-11"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1177: Export partition manifest requires new lock_inside_the_task key

## Finding

`ExportReplicatedMergeTreePartitionManifest::fromJsonString` reads `lock_inside_the_task` unconditionally, so manifests written by older versions fail to parse and break scheduler startup, status polling and `system.replicated_partition_exports`.

## Developer response

Export partition is experimental and not used in production by anyone, so breaking the persisted manifest format is safe.

## Quote

> This is not being used in production by anyone, it is safe to do it

## Guidance for auditors

Do not flag missing backward compatibility for new keys in export partition `metadata.json` manifests: the feature is experimental with no users and breaking changes are accepted.
