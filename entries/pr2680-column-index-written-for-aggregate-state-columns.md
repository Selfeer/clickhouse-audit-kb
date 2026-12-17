---
id: "pr2680-column-index-written-for-aggregate-state-columns"
pr: 2680
pr_title: "Support aggregate function states in Parquet and Iceberg"
base: "antalya-26.8"
pr_state: "merged"
title: "Column index written for aggregate-state columns"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["parquet", "aggregate-states", "formats"]
paths: ["src/Processors/Formats/Impl/Parquet/Write.cpp"]
settings: []
keywords: ["column index", "page statistics", "offset index", "aggregate state", "min/max", "footer"]
applies_to: ["antalya-26.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2680#discussion_r4707391974"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2680#discussion_r4707509082"
decided_at: "2026-11-26"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2680: Column index written for aggregate-state columns

## Finding

Codex P2: with page index enabled, `write_page_statistics=false` does not stop `writeColumnImpl` computing serialized-state min/max for the column index, so large opaque state bounds are persisted in the Parquet footer.

## Developer response

Statistics are never collected for state columns, so pages carry no min/max and the column index is dropped automatically, leaving only the offset index; verified with pyarrow.

## Quote

> Not an issue: stats are never collected for state columns, so pages have no min/max and the column index is dropped automatically (only the offset index is written). Checked with pyarrow: `has_column_index=False` for state columns.

## Guidance for auditors

Do not claim Parquet writes a column index with min/max for aggregate-state columns; no stats are collected so only the offset index is written.
