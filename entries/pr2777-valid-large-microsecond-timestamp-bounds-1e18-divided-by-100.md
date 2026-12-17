---
id: "pr2777-valid-large-microsecond-timestamp-bounds-1e18-divided-by-100"
pr: 2777
pr_title: "Fix for nanoseconds in Iceberg"
base: "antalya-26.8"
pr_state: "merged"
title: "Valid large microsecond timestamp bounds (>= 1e18) divided by 1000"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergFieldParseHelpers.cpp"]
settings: ["allow_experimental_iceberg_read_optimization"]
keywords: ["nanoseconds", "1e18", "timestamp bounds", "deserializeDateTime64MinMaxRanges", "manifest-list pruning", "divide by 1000"]
applies_to: ["antalya-26.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2777#discussion_r4480611349"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2777#discussion_r4480701447"
decided_at: "2026-11-05"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2777: Valid large microsecond timestamp bounds (>= 1e18) divided by 1000

## Finding

Codex claimed that when a spec-compliant Iceberg `timestamp` bound pair has both magnitudes >= 1e16 and one reaches 1e18, the code unconditionally divides by 1000 treating them as nanoseconds, so pruning and point-range constant substitution can use the wrong value; that band should keep the microsecond reading as a second possible range.

## Developer response

1e18 microseconds is about year 33658, while 1e18 nanoseconds is 2001; real 2026 nanosecond bounds sit above 1e18 and must be divided. Both readings are already kept for pairs in [1e16, 1e18); adding a second range for >= 1e18 would stop manifest-list pruning and point-range substitution, which only work with one range. The heuristic was later removed entirely after the root cause was found in Ice (Altinity/ice#227).

## Quote

> `1e18` on an Iceberg `timestamp` is nanoseconds here on purpose.

## Guidance for auditors

Do not flag Iceberg `timestamp` bounds >= 1e18 being treated as nanoseconds in the magnitude heuristic: it was intentional, and the heuristic was later removed because the root cause was an Ice writer bug.
