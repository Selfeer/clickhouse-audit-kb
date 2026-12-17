---
id: "pr2239-magnitude-heuristic-converts-timestamp-bounds-above-1e18-to"
pr: 2239
pr_title: "Fix iceberg partition pruning by nanoseconds"
base: "antalya-26.6"
pr_state: "merged"
title: "Magnitude heuristic converts timestamp bounds above 1e18 to nanoseconds"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergFieldParseHelpers.cpp"]
settings: []
keywords: ["nanosecond bounds", "timestamp_ns", "min/max pruning", "1e18 threshold", "fail open", "deserializeDateTime64FromBinaryRepr"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2239#discussion_r3811305235"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2239#discussion_r3811560483"
decided_at: "2026-08-19"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2239: Magnitude heuristic converts timestamp bounds above 1e18 to nanoseconds

## Finding

Dividing Iceberg `timestamp` manifest bounds above 1e18 by 1000 assumes nanoseconds based on magnitude alone; corrupt or differently encoded bounds could produce a fake range and prune files with matching data, so such bounds should be treated as unavailable.

## Developer response

The ambiguous band (1e16, 1e18] already fails open; values above 1e18 are far outside any valid microsecond timestamp (beyond `DateTime64(6)` range) and match the real customer nanosecond layout. Failing open there would disable min/max pruning for those tables, defeating the fix; corrupt non-nanosecond values above 1e18 are an unrealistic residual.

## Quote

> Fail-opening that band as well would keep query results correct (files scanned) but would disable min/max pruning again for those tables ... That undoes the point of this heuristic.

## Guidance for auditors

Do not flag the >1e18 nanosecond-to-microsecond conversion of Iceberg timestamp bounds as unsafe guessing; it is a deliberate heuristic, with the ambiguous band already failing open.
