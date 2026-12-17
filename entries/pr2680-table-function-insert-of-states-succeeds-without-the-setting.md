---
id: "pr2680-table-function-insert-of-states-succeeds-without-the-setting"
pr: 2680
pr_title: "Support aggregate function states in Parquet and Iceberg"
base: "antalya-26.8"
pr_state: "merged"
title: "Table-function INSERT of states succeeds without the setting"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "aggregate-states", "settings"]
paths: []
settings: ["allow_aggregate_function_states_in_open_formats"]
keywords: ["icebergLocal", "INSERT INTO FUNCTION", "String cast", "uniqState", "setting bypass"]
applies_to: ["antalya-26.8"]
finding_source: "qa-review"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2680#issuecomment-7315121924"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2680#issuecomment-7315450399"
decided_at: "2026-12-01"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2680: Table-function INSERT of states succeeds without the setting

## Finding

Without `allow_aggregate_function_states_in_open_formats`, `INSERT INTO FUNCTION icebergLocal(...)` of `uniqState(...)` succeeds because the column is read as `String`, producing bytes identical to a write made with the setting.

## Developer response

Without the setting the column is a plain `String`, so the INSERT casts the state to `String`, which yields the same bytes as the state serializer; only columns explicitly typed `AggregateFunction` are refused.

## Quote

> Intended. Without the setting, the column is a plain String, so the INSERT casts uniqState(...) to String first. That cast produces the same bytes as the state serializer... Only columns explicitly typed AggregateFunction are refused.

## Guidance for auditors

Do not flag that aggregate states can be inserted as `String` without `allow_aggregate_function_states_in_open_formats`; only `AggregateFunction`-typed columns are gated.
