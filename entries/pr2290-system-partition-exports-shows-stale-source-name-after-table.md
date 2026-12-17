---
id: "pr2290-system-partition-exports-shows-stale-source-name-after-table"
pr: 2290
pr_title: "Plain merge tree partition exports"
base: "antalya-26.6"
pr_state: "merged"
title: "`system.partition_exports` shows stale source name after table rename"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "system-tables", "merge-tree"]
paths: ["src/Storages/System/StorageSystemPartitionExports.cpp"]
settings: []
keywords: ["RENAME TABLE", "KILL EXPORT PARTITION", "stale source name", "system.partition_exports", "plain MergeTree"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2290#discussion_r3933817624"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2290#discussion_r3934216379"
decided_at: "2026-09-04"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2290: `system.partition_exports` shows stale source name after table rename

## Finding

After `RENAME TABLE` of a plain `MergeTree` with a pending export, the system table keeps emitting the source database/table captured at task creation, so `KILL EXPORT PARTITION` built from those values looks up the old name and cannot cancel the task.

## Developer response

The developer acknowledged the stale-name behavior after rename but deliberately chose not to fix it in this PR.

## Quote

> True, but i don't plan on fixing it right now

## Guidance for auditors

Do not re-report stale source table names in the plain MergeTree partition exports system table after `RENAME TABLE`; it is a known, accepted limitation.
