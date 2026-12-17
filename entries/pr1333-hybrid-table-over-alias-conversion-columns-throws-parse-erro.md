---
id: "pr1333-hybrid-table-over-alias-conversion-columns-throws-parse-erro"
pr: 1333
pr_title: "Issue: Issue with `ALIAS toInt32(value_str)` column in hybrid table"
base: "antalya-25.8"
pr_state: null
title: "Hybrid table over ALIAS conversion columns throws parse errors as expected"
verdict: "expected"
status: "active"
agreed: true
source_kind: "issue"
components: ["hybrid"]
paths: []
settings: ["allow_experimental_hybrid_table"]
keywords: ["Hybrid", "ALIAS column", "toInt32", "toDate", "CANNOT_PARSE", "hybrid table"]
applies_to: ["antalya-25.8"]
finding_source: "issue"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/issues/1333"
responder: "alsugiliazova"
response_url: "https://github.com/Altinity/ClickHouse/issues/1333#issuecomment-3786018835"
decided_at: "2026-01-22"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1333: Hybrid table over ALIAS conversion columns throws parse errors as expected

## Finding

Selecting a column from a Hybrid table whose underlying tables define it as `ALIAS toInt32(value_str)` (or `ALIAS toDate(date_str)`) fails with a parse exception.

## Developer response

The ALIAS expression is evaluated on the underlying data, and strings like '' or letters cannot be converted by `toInt32`/`toDate`, so the error is the normal conversion error, not a Hybrid engine bug. The reporter retracted it.

## Quote

> I am wrong, this is expected.

## Guidance for auditors

Do not report conversion errors from ALIAS columns like `toInt32(value_str)` read through a Hybrid table: they come from evaluating the alias on unconvertible data.
