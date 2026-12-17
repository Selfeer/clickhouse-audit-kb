---
id: "pr2680-cluster-read-turns-the-aggregate-states-setting-off-for-the"
pr: 2680
pr_title: "Support aggregate function states in Parquet and Iceberg"
base: "antalya-26.8"
pr_state: "merged"
title: "Cluster read turns the aggregate-states setting off for the whole query"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "aggregate-states", "object-storage-cluster", "settings"]
paths: []
settings: ["allow_aggregate_function_states_in_open_formats", "object_storage_cluster"]
keywords: ["cluster rewrite", "object_storage_cluster", "setting override", "uniqMerge", "shards"]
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

# PR #2680: Cluster read turns the aggregate-states setting off for the whole query

## Finding

When the Iceberg table's setting is off but the query enables it, the `object_storage_cluster` rewrite sends `allow_aggregate_function_states_in_open_formats = 0` to shards, so `file`/`s3` in the same query lose state annotations and `uniqMerge` fails.

## Developer response

The developer judged this edge case non-blocking and deferred it to a follow-up PR.

## Quote

> none of these are blockers. they can go in a follow-up PR

## Guidance for auditors

Do not block the aggregate-states PR on the cluster rewrite overriding the setting for other table functions in the query; it is a known follow-up.
