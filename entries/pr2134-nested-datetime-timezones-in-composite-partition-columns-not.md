---
id: "pr2134-nested-datetime-timezones-in-composite-partition-columns-not"
pr: 2134
pr_title: "Export partition - check name and pos of columns in partition key."
base: "antalya-26.3"
pr_state: "merged"
title: "Nested DateTime timezones in composite partition columns not compared"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "hive-partitioning"]
paths: ["src/Storages/MergeTree/ExportPartitionUtils.cpp"]
settings: []
keywords: ["Tuple DateTime", "nested timezone", "getDateTimeTimeZoneName", "canBeSafelyCast", "WildcardPartitionStrategy"]
applies_to: ["antalya-26.3"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2134#discussion_r3730593541"
responder: "k-morozov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2134#discussion_r3735268773"
decided_at: "2026-08-07"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2134: Nested DateTime timezones in composite partition columns not compared

## Finding

For a composite partition column like `t Tuple(ts DateTime('UTC'))` exported to `DateTime('Asia/Tokyo')`, `getDateTimeTimeZoneName` sees only the Tuple and `canBeSafelyCast` ignores timezone, so the guard is bypassed and the wildcard partition path can change.

## Developer response

The PR only adds name and position checks for partition-key columns; nested DateTime timezone validation is a separate known problem.

## Quote

> The comment isn't related to the current changes — yes, we have a problem with DateTime (and more), but I'm adding name and position checks for the column in the partition by expression.

## Guidance for auditors

Do not raise nested `DateTime` timezone comparison in Tuple partition columns against the partition-key name/position check PR.
