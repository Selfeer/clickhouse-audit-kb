---
id: "pr1673-export-file-size-setting-is-not-a-generic-parquet-setting"
pr: 1673
pr_title: "Add design for ALTER TABLE EXPORT + design review skill"
base: "antalya-26.1"
pr_state: "merged"
title: "Export file-size setting is not a generic Parquet setting"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["export-part", "export-partition", "settings", "parquet"]
paths: ["antalya/docs/design/alter-table-export-part-partition.md"]
settings: ["export_merge_tree_part_max_bytes_per_file", "output_format_parquet_file_size_bytes"]
keywords: ["max bytes per file", "file splitting", "parquet setting", "export setting precedence"]
applies_to: ["antalya-26.1"]
finding_source: "review"
auditor: "hodgesrm"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1673#discussion_r3134602726"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1673#discussion_r3137599613"
decided_at: "2026-04-24"
last_verified_at: null
followup: null
documented_in: "antalya/docs/design/alter-table-export-part-partition.md"
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1673: Export file-size setting is not a generic Parquet setting

## Finding

`export_merge_tree_part_max_bytes_per_file` should be replaced by a generic `output_format_parquet_file_size_bytes` setting.

## Developer response

A Parquet-named setting would also have to be implemented for regular inserts, which conflicts with upstream. It would also wrongly scope a format-agnostic file-splitting mechanism to Parquet. The design keeps the export setting, which overrides more specific values.

## Quote

> This implies it would have to be implemented for regular inserts as well, which is extra work and introduces some conflicts with upstream. Additionally, by putting `parquet` in the setting name you are scoping in to parquet files.

## Guidance for auditors

Do not propose replacing `export_merge_tree_part_max_bytes_per_file` with a Parquet output setting: file splitting is format-agnostic and export-specific by design.
