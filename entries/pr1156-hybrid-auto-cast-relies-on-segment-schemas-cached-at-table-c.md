---
id: "pr1156-hybrid-auto-cast-relies-on-segment-schemas-cached-at-table-c"
pr: 1156
pr_title: "engine=Hybrid improvements"
base: "antalya-25.8"
pr_state: "merged"
title: "Hybrid auto-cast relies on segment schemas cached at table creation"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["distributed", "hybrid"]
paths: ["src/Storages/StorageDistributed.cpp"]
settings: ["hybrid_table_auto_cast_columns"]
keywords: ["Hybrid", "auto cast", "setHybridLayout", "stale schema", "actual_columns", "ALTER segment"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1156#discussion_r2546929535"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/1156#discussion_r2547019224"
decided_at: "2025-11-20"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1156: Hybrid auto-cast relies on segment schemas cached at table creation

## Finding

The `hybrid_table_auto_cast_columns` path builds its cast list from `segment.actual_columns` / `base_segment_columns`, populated once in `setHybridLayout` and never refreshed, so after an ALTER of a segment the casts are stale and queries still fail with header/type mismatches.

## Developer response

Re-discovering segment headers per query is costly (remote / Iceberg segments) and a cache with invalidation adds complexity; segment schemas are expected to be static. Users who change schemas can refresh via DETACH/ATTACH or CREATE OR REPLACE of the Hybrid table.

## Quote

> Did not want to embed some complex logic here just for that.  But i expect those schemes to be static so rather  it's a minor issue

## Guidance for auditors

Do not flag stale cached segment schemas in Hybrid auto-cast as a bug: it is a deliberate trade-off, and DETACH/ATTACH or CREATE OR REPLACE refreshes them.
