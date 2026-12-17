---
id: "pr1618-iceberg-data-file-entries-lack-value-counts-statistics"
pr: 1618
pr_title: "Export partition to apache iceberg"
base: "antalya-26.1"
pr_state: "merged"
title: "Iceberg data file entries lack value_counts statistics"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "export-partition"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergDataFileEntry.h"]
settings: []
keywords: ["value_counts", "file pruning", "manifest stats", "column statistics", "IcebergDataFileEntry"]
applies_to: ["antalya-26.1"]
finding_source: "qa-review"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1618#discussion_r3103396162"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1618#discussion_r3110467626"
decided_at: "2026-04-20"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1618: Iceberg data file entries lack value_counts statistics

## Finding

Iceberg manifest data file entries written by ClickHouse include column_sizes, null_value_counts, lower_bounds and upper_bounds but not value_counts (total values per column including nulls), so file pruning based on value counts does not work.

## Developer response

The missing field belongs to the general Iceberg write implementation, not to export partition; the developer chose to ignore it for this PR and track it upstream. An upstream issue was opened: https://github.com/ClickHouse/ClickHouse/issues/103168.

## Quote

> I vote for ignoring this for now - perhaps you can create an issue to upstream so we don't lose track of this?

## Guidance for auditors

Do not flag missing `value_counts` in Iceberg data file stats as an export-partition defect; it is a known upstream Iceberg-writes gap tracked in ClickHouse/ClickHouse#103168.
