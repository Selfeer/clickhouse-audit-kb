---
id: "pr2111-hybrid-tables-do-not-need-to-know-the-export-column-policy"
pr: 2111
pr_title: "EXPORT PARTITION with position matching + extra columns in source"
base: "antalya-26.3"
pr_state: "merged"
title: "Hybrid tables do not need to know the export column policy"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "review"
components: ["export-partition", "hybrid", "distributed"]
paths: ["src/Core/SettingsEnums.h"]
settings: ["export_merge_tree_part_schema_mismatch_mode"]
keywords: ["Hybrid", "export policy", "segment schema", "missing column", "extra columns"]
applies_to: ["antalya-26.3"]
finding_source: "review"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2111#discussion_r3664085101"
responder: "k-morozov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2111#discussion_r3720287774"
decided_at: "2026-08-05"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2111: Hybrid tables do not need to know the export column policy

## Finding

Hybrid tables over a MergeTree source and an Iceberg destination need to know which export column policy was used in order to merge results correctly.

## Developer response

At CREATE/ATTACH, Hybrid checks that every segment provides all declared columns and throws `BAD_ARGUMENTS` otherwise. It reads by name with auto-cast, so it cannot silently mismerge.

## Quote

> Hybrid doesn't need to know the export policy: it validates that every segment provides all columns of the declared schema at CREATE/ATTACH and throws `BAD_ARGUMENTS` (missing column ...) otherwise.

## Guidance for auditors

Do not claim that Hybrid tables can silently mismerge segments exported with `ignore_extra_source_columns_by_position`: Hybrid validates segment schemas and reads by name.
