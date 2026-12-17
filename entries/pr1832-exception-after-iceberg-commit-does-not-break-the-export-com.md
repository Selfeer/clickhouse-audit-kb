---
id: "pr1832-exception-after-iceberg-commit-does-not-break-the-export-com"
pr: 1832
pr_title: "Add commit info to partition exports table"
base: "antalya-26.3"
pr_state: "merged"
title: "Exception after Iceberg commit does not break the export commit"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "review"
components: ["export-partition", "iceberg", "keeper"]
paths: ["src/Storages/MergeTree/ExportPartitionUtils.cpp"]
settings: []
keywords: ["commit info", "exception after commit", "pending export", "scheduler retry", "already committed"]
applies_to: ["antalya-26.3"]
finding_source: "review"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1832#discussion_r3309979666"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1832#discussion_r3310766938"
decided_at: "2026-05-27"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1832: Exception after Iceberg commit does not break the export commit

## Finding

An exception while building commit info after the Iceberg commit can break the export commit transaction.

## Developer response

If building the commit info throws, the export is not marked completed in ZooKeeper and stays pending. On the next scheduler tick, the commit is retried, the code detects that Iceberg already has it, and marks the export completed. It does not stay stuck.

## Quote

> In the next scheduler tick, we'll try to commit it again, and we'll notice it has already been committed. In that case, we just mark it as completed. It won't remain in pending forever as far as I can tell

## Guidance for auditors

Do not report that a throw after the Iceberg commit in partition export leaves the export stuck or duplicated: the next scheduler tick sees the commit and marks it completed.
