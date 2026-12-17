---
id: "pr2680-256-bit-integers-written-as-decimal-cannot-be-read-back-with"
pr: 2680
pr_title: "Support aggregate function states in Parquet and Iceberg"
base: "antalya-26.8"
pr_state: "merged"
title: "256-bit integers written as DECIMAL cannot be read back with annotations"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["parquet", "aggregate-states", "formats"]
paths: ["src/Processors/Formats/Impl/Parquet/PrepareForWrite.cpp"]
settings: ["output_format_parquet_wide_integer_as_decimal"]
keywords: ["UInt256", "Int256", "DECIMAL(78, 0)", "wide integer", "schema inference", "FixedString(32)"]
applies_to: ["antalya-26.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2680#discussion_r4731526947"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2680#discussion_r4737189302"
decided_at: "2026-11-30"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2680: 256-bit integers written as DECIMAL cannot be read back with annotations

## Finding

Codex P2: with `output_format_parquet_wide_integer_as_decimal=1`, `UInt256`/`Int256` are written as `DECIMAL(78,0)`/`DECIMAL(77,0)`, but the annotated read path accepts only `FixedString(32)` and inference rejects precision above 76, so `SimpleAggregateFunction(anyLast, UInt256)` cannot be read back.

## Developer response

The 256-bit decimal encoding round-trip limitation is pre-existing and not caused by this PR.

## Quote

> not caused by this PR

## Guidance for auditors

Do not attribute the 256-bit DECIMAL(77/78) Parquet read-back failure to the aggregate-state annotation work; it predates it.
