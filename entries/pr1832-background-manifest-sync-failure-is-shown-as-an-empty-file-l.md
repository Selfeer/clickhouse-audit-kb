---
id: "pr1832-background-manifest-sync-failure-is-shown-as-an-empty-file-l"
pr: 1832
pr_title: "Add commit info to partition exports table"
base: "antalya-26.3"
pr_state: "merged"
title: "Background manifest sync failure is shown as an empty file list"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["export-partition", "system-tables", "keeper"]
paths: ["src/Storages/MergeTree/ExportPartitionManifestUpdatingTask.cpp"]
settings: []
keywords: ["replicated_partition_exports", "background sync", "zookeeper_exception", "error marker", "destination file paths"]
applies_to: ["antalya-26.3"]
finding_source: "review"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1832#discussion_r3578669939"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1832#discussion_r3587981559"
decided_at: "2026-07-15"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1832: Background manifest sync failure is shown as an empty file list

## Finding

When the background sync fails to fetch a part's destination file paths, `system.replicated_partition_exports` shows an empty list for that part with no error indication.

## Developer response

A `zookeeper_exception`-style column, as in `system.replicas`, is the preferred design, but it needs refactoring and could be backward incompatible. This iteration uses a simpler error marker instead.

## Quote

> I think option n2 is the best solution ... At the same time, option n1 is easier to implement and I think I'll go for this one in this iteration. Especially because implementing option n2 could be backwards incompatible.

## Guidance for auditors

Do not report the missing `zookeeper_exception` column in `system.replicated_partition_exports` as a bug: a marker value was chosen for now, and the column was postponed.
