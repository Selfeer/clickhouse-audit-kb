---
id: "pr2111-mixing-schema-mismatch-modes-across-partitions-does-not-corr"
pr: 2111
pr_title: "EXPORT PARTITION with position matching + extra columns in source"
base: "antalya-26.3"
pr_state: "merged"
title: "Mixing schema mismatch modes across partitions does not corrupt data"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "review"
components: ["export-partition", "iceberg", "settings"]
paths: ["src/Core/SettingsEnums.h"]
settings: ["export_merge_tree_part_schema_mismatch_mode"]
keywords: ["schema mismatch mode", "positional mapping", "extra source columns", "table property", "mixed policies"]
applies_to: ["antalya-26.3"]
finding_source: "review"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2111#discussion_r3664085101"
responder: "k-morozov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2111#discussion_r3720262050"
decided_at: "2026-08-05"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2111: Mixing schema mismatch modes across partitions does not corrupt data

## Finding

The schema mismatch mode should be a table property: exporting different partitions with different modes would put different data into the same Iceberg column.

## Developer response

Both `strict` and `ignore_extra_source_columns_by_position` use the same positional prefix mapping, so destination column N always gets source column N. The modes differ only in whether the export is allowed. The mode is also pinned in the partition-export manifest.

## Quote

> With the current two modes this cannot corrupt data: both `strict` and `ignore_extra_source_columns_by_position` build the exact same positional prefix mapping - destination column N always receives source column N.

## Guidance for auditors

Do not report that mixing `strict` and `ignore_extra_source_columns_by_position` across exported partitions corrupts destination columns: both use the same positional mapping.
