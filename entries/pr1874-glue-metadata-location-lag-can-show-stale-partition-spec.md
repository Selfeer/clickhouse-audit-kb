---
id: "pr1874-glue-metadata-location-lag-can-show-stale-partition-spec"
pr: 1874
pr_title: "Antalya 26.3: Fix empty partition_key and sorting_key in system.tables for Iceberg tables without data snapshots"
base: "antalya-26.3"
pr_state: "merged"
title: "Glue metadata_location lag can show stale partition spec"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "description"
components: ["iceberg", "datalake-catalog", "system-tables"]
paths: []
settings: []
keywords: ["Glue", "metadata_location", "partition_key", "sorting_key", "stale spec"]
applies_to: ["antalya-26.3"]
finding_source: "description"
auditor: "il9ue"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1874"
responder: "il9ue"
response_url: "https://github.com/Altinity/ClickHouse/pull/1874"
decided_at: "2026-06-11"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1874: Glue metadata_location lag can show stale partition spec

## Finding

Glue's `metadata_location` pointer can lag schema evolution, so `partition_key`/`sorting_key` in `system.tables` may reflect a stale spec.

## Developer response

This is orthogonal to the snapshot gate fixed by the PR and is not addressed here.

## Quote

> Glue's `metadata_location` pointer can lag schema-evolution events, which could surface a stale spec. Orthogonal to the snapshot gate; not addressed here.

## Guidance for auditors

Do not attribute stale Glue partition specs in `system.tables` to the snapshot-gate fix; Glue pointer lag is out of scope.
