---
id: "pr2749-near-epoch-nanosecond-bounds-on-iceberg-timestamp-become-wro"
pr: 2749
pr_title: "Fix alias error in distributed calls, simplification for nanoseconds in Iceberg"
base: "antalya-26.6"
pr_state: "merged"
title: "Near-epoch nanosecond bounds on Iceberg timestamp become wrong constants"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergFieldParseHelpers.cpp"]
settings: ["allow_experimental_iceberg_read_optimization"]
keywords: ["nanoseconds", "microseconds", "timestamp bounds", "1e16", "near-epoch", "constant column"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2749#discussion_r4445394546"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2749#discussion_r4445563756"
decided_at: "2026-11-02"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2749: Near-epoch nanosecond bounds on Iceberg timestamp become wrong constants

## Finding

Codex claimed that for Iceberg `timestamp` manifests carrying nanosecond statistics, near-epoch values with `|ticks| < 1e18` (e.g. `86400000000000` ns = 1970-01-02) are returned as microseconds, so a constant-range file gets substituted with a wrong constant (a 1972 timestamp) without reading Parquet.

## Developer response

Values below 1e16 are by design interpreted only as microseconds; the example value is below 1e16 so the microsecond reading is the correct one. The test was adjusted to avoid the misunderstanding.

## Quote

> `86400000000000`  is less than 1e16, must be interpreted as microsoconds only.

## Guidance for auditors

Do not flag Iceberg `timestamp` bounds below 1e16 being read as microseconds: the heuristic deliberately treats that band as microseconds only.
