---
id: "pr2680-bad-inherited-clickhouse-type-annotation-makes-iceberg-table"
pr: 2680
pr_title: "Support aggregate function states in Parquet and Iceberg"
base: "antalya-26.8"
pr_state: "merged"
title: "Bad inherited clickhouse.type annotation makes Iceberg table unreadable"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "aggregate-states"]
paths: []
settings: ["allow_aggregate_function_states_in_open_formats"]
keywords: ["clickhouse.type", "inherited annotation", "schema evolution", "unreadable table", "type promotion"]
applies_to: ["antalya-26.8"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2680#issuecomment-7315252949"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2680#issuecomment-7316995062"
decided_at: "2026-12-01"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2680: Bad inherited clickhouse.type annotation makes Iceberg table unreadable

## Finding

A `clickhouse.type` annotation recorded for an older schema is parsed before it is ignored, so an unknown type or one Iceberg cannot store (e.g. `SimpleAggregateFunction(anyLast, IPv4)` on an `int` field later promoted to `long`) makes `SELECT` throw instead of reading the plain type.

## Developer response

The developer judged this edge case non-blocking and deferred it to a follow-up PR.

## Quote

> none of these are blockers. they can go in a follow-up PR

## Guidance for auditors

Do not block the aggregate-states PR on stale inherited `clickhouse.type` annotations breaking reads; it is a known follow-up.
