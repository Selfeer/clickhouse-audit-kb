---
id: "pr1320-export-task-does-not-revalidate-dropped-destination-table"
pr: 1320
pr_title: "Accept table function as destination for part export"
base: "antalya-25.8"
pr_state: "merged"
title: "Export task does not revalidate dropped destination table"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-part", "s3"]
paths: ["src/Storages/MergeTree/ExportPartTask.cpp"]
settings: []
keywords: ["dropped table", "destination_storage_ptr", "is_dropped", "export after drop", "UNKNOWN_TABLE"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1320#discussion_r2704529944"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1320#discussion_r2704704999"
decided_at: "2026-01-19"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1320: Export task does not revalidate dropped destination table

## Finding

The export task uses the captured `destination_storage_ptr` without rechecking if the destination table was dropped/detached after ALTER EXPORT was queued, so data may be written for a table that no longer exists.

## Developer response

This is a pre-existing problem, not specific to the PR: plain object storage tables have no state or drop event, and writing to S3 after the table is dropped is memory- and thread-safe. Options (documenting, drop events, liveness checks) were noted but it is considered minor.

## Quote

> In any case, I don't think this is a major issue. We probably have bigger fish to fry

## Guidance for auditors

Do not report continued export writes after the destination object storage table is dropped as a new defect: it is a known, accepted limitation and safe in memory terms.
