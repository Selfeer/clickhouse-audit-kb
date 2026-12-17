---
id: "pr1319-case-sensitive-prefix-stripping-with-case-insensitive-column"
pr: 1319
pr_title: "Fix reading columns with dot-separated names from Iceberg"
base: "antalya-25.8"
pr_state: "merged"
title: "Case-sensitive prefix stripping with case_insensitive_column_matching"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "parquet"]
paths: ["src/Processors/Formats/Impl/Parquet/SchemaConverter.cpp"]
settings: ["input_format_parquet_case_insensitive_column_matching"]
keywords: ["case insensitive", "ColumnMapper", "dot-separated names", "tuple", "prefix stripping", "SchemaConverter"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1319#discussion_r2705061927"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1319#discussion_r2707390215"
decided_at: "2026-01-20"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1319: Case-sensitive prefix stripping with case_insensitive_column_matching

## Finding

With case-insensitive column matching, `node.name` is rewritten to query casing, so the case-sensitive `starts_with` prefix check in `SchemaConverter` fails for tuple columns queried in different case, building wrong child names.

## Developer response

`input_format_parquet_case_insensitive_column_matching` does not apply to `ColumnMapper`; it only reconciles the ClickHouse table schema with the Parquet file. Identifiers in the analyzer are always case-sensitive, so selecting a differently-cased name than the schema always fails regardless.

## Quote

> The setting `input_format_parquet_case_insensitive_column_matching` is not applicable to `ColumnMapper`.

## Guidance for auditors

Do not flag case-sensitive path handling in Iceberg `ColumnMapper` / `SchemaConverter` prefix stripping: case-insensitive Parquet matching only applies between table schema and file, not to query identifiers.
