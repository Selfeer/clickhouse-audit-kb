---
id: "pr1168-join-mode-setting-used-in-a-test-that-has-no-join"
pr: 1168
pr_title: "Fix IN with Iceberg table"
base: "antalya-25.8"
pr_state: "merged"
title: "Join-mode setting used in a test that has no JOIN"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "object-storage-cluster"]
paths: ["tests/integration/test_database_iceberg/test.py"]
settings: ["object_storage_cluster_join_mode"]
keywords: ["IN subquery", "join mode", "Iceberg", "local table", "cluster join"]
applies_to: ["antalya-25.8"]
finding_source: "qa-review"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1168#discussion_r2612328495"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1168#discussion_r2612360907"
decided_at: "2025-12-11"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1168: Join-mode setting used in a test that has no JOIN

## Finding

QA questioned why the integration test sets `object_storage_cluster_join_mode` for a query that is not a JOIN query.

## Developer response

The query uses `IN` with a local table, and `SELECT ... WHERE y IN local_table` follows practically the same logic as a JOIN with that table, so the join-mode setting applies to it.

## Quote

> It's query with `IN`. Logic in query `SELECT * FROM iceberg_table WHERE y IN local_table` is very close to `SELECT * FROM  iceberg_table JOIN local_table`.

## Guidance for auditors

Do not flag `object_storage_cluster_join_mode` as irrelevant for `IN <table>` queries over object storage clusters: IN with a table is handled like a JOIN.
