---
id: "pr2749-nanosecond-interpretation-not-preserved-for-iceberg-timestam"
pr: 2749
pr_title: "Fix alias error in distributed calls, simplification for nanoseconds in Iceberg"
base: "antalya-26.6"
pr_state: "merged"
title: "Nanosecond interpretation not preserved for Iceberg timestamp bounds below 1e16"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergFieldParseHelpers.cpp"]
settings: ["use_iceberg_partition_pruning"]
keywords: ["nanoseconds", "timestamp bounds", "1e16", "min/max pruning", "heuristic", "fail open"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2749#discussion_r4445394567"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2749#discussion_r4445626223"
decided_at: "2026-11-02"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2749: Nanosecond interpretation not preserved for Iceberg timestamp bounds below 1e16

## Finding

Codex claimed that for `timestamp` manifests with nanosecond statistics, near-epoch bounds below 1e16 enable only the microsecond range, so min/max pruning compares against a date years later and can discard files with matching rows; pruning should fail open or keep the nanosecond reading in that band.

## Developer response

The code is a heuristic for tables already written incorrectly (nanosecond bounds on a microsecond column) and cannot be 100% accurate. Treating every value below 1e16 as possibly nanoseconds would break pruning for all normal microsecond tables; for broken tables pruning and constant-column optimization should be turned off.

## Quote

> If we though that any time less 1e16 can be nanoseconds, all normal tables with microseconds can't be pruned correctly.

## Guidance for auditors

Do not demand a nanosecond reading for Iceberg `timestamp` bounds below 1e16: that would disable pruning for spec-compliant microsecond tables; broken writers must disable pruning instead.
