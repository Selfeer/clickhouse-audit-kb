---
id: "pr2220-by-name-column-matching-is-not-applied-when-column-counts-ar"
pr: 2220
pr_title: "Antalya 26.3 allow non matching schema export partition by name"
base: "antalya-26.3"
pr_state: "merged"
title: "By-name column matching is not applied when column counts are equal"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["export-partition", "export-part", "settings"]
paths: ["docs/en/antalya/part_export.md"]
settings: ["export_merge_tree_part_schema_mismatch_mode"]
keywords: ["match by name", "reorder columns", "equal column count", "ignore_extra_source_columns_by_name", "schema mismatch"]
applies_to: ["antalya-26.3"]
finding_source: "review"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2220#discussion_r3812212100"
responder: "k-morozov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2220#discussion_r3819760535"
decided_at: "2026-08-20"
last_verified_at: null
followup: null
documented_in: "docs/en/antalya/part_export.md"
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2220: By-name column matching is not applied when column counts are equal

## Finding

Export allows by-name matching only when the source has extra columns. With an equal number of columns, export cannot reorder by name, so users would have to add a dummy column.

## Developer response

The setting talks about extra columns, so letting it change matching when counts are equal would be misleading, and by-name matching for that case was dropped. The settings will be redesigned separately as a match mode (position or name) plus an "allow extra columns" flag.

## Quote

> the setting's name talks about extra columns, and the user expects the setting to work only for cases with extra columns. If it also overrides matching when the number of columns is the same, that would be misleading.

## Guidance for auditors

Do not report that export cannot match columns by name when source and destination have the same column count: it was left out on purpose pending a settings redesign.
