---
id: "pr2680-alter-with-the-setting-off-freezes-a-stale-annotation"
pr: 2680
pr_title: "Support aggregate function states in Parquet and Iceberg"
base: "antalya-26.8"
pr_state: "merged"
title: "ALTER with the setting off freezes a stale annotation"
verdict: "deferred"
agreed: true
source_kind: "audit"
components: ["iceberg", "aggregate-states", "alter"]
paths: []
settings: ["allow_aggregate_function_states_in_open_formats"]
keywords: ["ADD COLUMN", "stale annotation", "clickhouse.type", "ICEBERG_SPECIFICATION_VIOLATION", "setting off"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2680#issuecomment-7315252949"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2680#issuecomment-7316995062"
decided_at: "2026-12-01"
followup: null
documented_in: null
added: "2026-12-17"
---

# PR #2680: ALTER with the setting off freezes a stale annotation

## Finding

With the setting off, `ALTER TABLE ... ADD COLUMN` copies a stale inherited `clickhouse.type` annotation onto the new schema as its own property, after which a read with the setting on fails with `ICEBERG_SPECIFICATION_VIOLATION`.

## Developer response

The developer judged this edge case non-blocking and deferred it to a follow-up PR.

## Quote

> none of these are blockers. they can go in a follow-up PR

## Guidance for auditors

Do not block the aggregate-states PR on ADD COLUMN freezing stale inherited annotations with the setting off; it is a known follow-up.
