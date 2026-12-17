---
id: "pr1009-export-part-rejects-coarser-destination-partitioning"
pr: 1009
pr_title: "simple export part"
base: "antalya-25.6.5"
pr_state: "merged"
title: "Export part rejects coarser destination partitioning"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["export-part", "merge-tree"]
paths: ["src/Storages/MergeTree/MergeTreeData.cpp"]
settings: []
keywords: ["partition key mismatch", "granular partitioning", "export part", "PARTITION BY", "strict check"]
applies_to: ["antalya-25.6.5"]
finding_source: "review"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1009#discussion_r2340823186"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1009#discussion_r2342002011"
decided_at: "2025-09-11"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1009: Export part rejects coarser destination partitioning

## Finding

Export part requires the destination partition key to match the source exactly, so it rejects safe cases such as exporting from `PARTITION BY (date, customer)` to `PARTITION BY (date)`.

## Developer response

The reviewer and the author agreed that the strict partition-key equality check is acceptable for the first version, and that relaxing it can come later.

## Quote

> Yep, agreed

## Guidance for auditors

Do not report the strict partition-key match in early export part versions as a bug: rejecting coarser destination partitioning was an accepted first-iteration limitation.
