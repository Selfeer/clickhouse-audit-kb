---
id: "pr1613-iceberg-time-mapped-to-time64-diverging-from-upstream"
pr: 1613
pr_title: "Antalya 26.1: Support for 'time' type in Iceberg, reading only"
base: "antalya-26.1"
pr_state: "closed"
title: "Iceberg time mapped to Time64, diverging from upstream"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg", "formats"]
paths: ["src/Processors/Formats/Impl/AvroRowInputFormat.cpp"]
settings: []
keywords: ["Time64", "iceberg time", "microseconds", "partition pruning", "Avro", "43200000000"]
applies_to: ["antalya-26.1"]
finding_source: "review"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1613#issuecomment-4179905221"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1613#issuecomment-4197959802"
decided_at: "2026-04-07"
last_verified_at: null
followup: "https://github.com/Altinity/ClickHouse/pull/1761"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1613: Iceberg time mapped to Time64, diverging from upstream

## Finding

The PR adds a `TypeIndex::Time64` branch in `AvroRowInputFormat` and maps Iceberg `time` to `Time64`, which is not present in upstream, although the PR is not a backport.

## Developer response

Upstream reads Iceberg `time` data as seconds while Iceberg metadata stores microseconds, which breaks partition pruning; mapping to `Time64` keeps data and metadata at the same precision. The divergence from upstream is deliberate.

## Quote

> Converting iceberg `time` to ClickHouse Time64 type instead of Int64 keeps values in both places (data columns and iceberg metadata) with the same precision.

## Guidance for auditors

Do not flag Iceberg `time` being mapped to `Time64` (and the extra Avro `Time64` branch) as an unexplained divergence from upstream: it is a deliberate fix for the seconds/microseconds mismatch.
