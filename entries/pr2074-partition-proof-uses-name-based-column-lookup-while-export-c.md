---
id: "pr2074-partition-proof-uses-name-based-column-lookup-while-export-c"
pr: 2074
pr_title: "Export partition - allow non matching partition expressions in case we can prove the destination expression does not split the data"
base: "antalya-26.3"
pr_state: "merged"
title: "Partition proof uses name-based column lookup while export converts by position"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "iceberg", "hive-partitioning"]
paths: ["src/Storages/MergeTree/ExportPartitionUtils.cpp", "src/Storages/MergeTree/ExportPartTask.cpp"]
settings: []
keywords: ["MatchColumnsMode::Position", "column order", "reordered columns", "partition proof", "addExportConvertingActions"]
applies_to: ["antalya-26.3"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2074#discussion_r3661470164"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2074#discussion_r3668895151"
decided_at: "2026-07-28"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2074: Partition proof uses name-based column lookup while export converts by position

## Finding

The partition compatibility proof looks up destination partition columns by name, but `ExportPartTask::addExportConvertingActions` converts by `MatchColumnsMode::Position`, so reordered same-typed columns can pass validation while the destination partition column actually receives a different source column.

## Developer response

The developer agreed to address name versus position column matching in a separate follow-up PR rather than in this one (later handled by PR #2134, which adds name and position checks for partition key columns).

## Quote

> I think we shall fix this in a separate PR

## Guidance for auditors

Do not raise positional-vs-name partition column mismatch against PR #2074; it was deferred to a dedicated follow-up (PR #2134).
