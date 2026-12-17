---
id: "pr1546-iceberg-time-bounds-not-rescaled-to-microseconds"
pr: 1546
pr_title: "Support for 'time' type in Iceberg, reading only"
base: "antalya-25.8"
pr_state: "closed"
title: "Iceberg time bounds not rescaled to microseconds"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergWrites.cpp"]
settings: []
keywords: ["Time64", "time type", "microseconds", "lower_bounds", "upper_bounds", "dumpFieldToBytes"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1546#discussion_r2961500570"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1546#discussion_r3000477690"
decided_at: "2026-03-27"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1546: Iceberg time bounds not rescaled to microseconds

## Finding

Codex claimed `dumpFieldToBytes` writes raw ClickHouse `Time`/`Time64` units into manifest `lower_bounds`/`upper_bounds`, while Iceberg `time` bounds must be microseconds, causing mis-scaled bounds and wrong pruning.

## Developer response

Per the Iceberg spec, `time` values always have microsecond precision, so values coming from Iceberg are already in microseconds and no rescaling is needed.

## Quote

> Time value from Iceberg always has microseconds, see spec - https://iceberg.apache.org/spec/#primitive-types

## Guidance for auditors

Do not flag Iceberg `time` bound serialization as mis-scaled; Iceberg time columns are always microsecond precision.
