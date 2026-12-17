---
id: "pr1731-iceberg-time-decoded-with-timezone-dependent-conversion"
pr: 1731
pr_title: "Support for 'time' type in Iceberg, read and write"
base: "antalya-26.1"
pr_state: "closed"
title: "Iceberg TIME decoded with timezone-dependent conversion"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "parquet"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/SchemaProcessor.cpp"]
settings: ["input_format_parquet_local_time_as_utc"]
keywords: ["Time64", "TIME", "timezone offset", "Parquet logical TIME", "non-UTC"]
applies_to: ["antalya-26.1"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1731#discussion_r3190614315"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1731#discussion_r3194141991"
decided_at: "2026-05-06"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1731: Iceberg TIME decoded with timezone-dependent conversion

## Finding

Mapping Iceberg `time` to `Time64(6)` routes Parquet TIME through the decoder that infers `DateTime64` and then casts to `Time64`, applying a timezone offset so values shift in non-UTC server timezones.

## Developer response

Whether Parquet local time is interpreted as UTC is controlled by an existing setting, so the behavior is configurable and intended.

## Quote

> It is controlled by setting `input_format_parquet_local_time_as_utc`.

## Guidance for auditors

Do not flag timezone shifts when reading Iceberg/Parquet TIME as Time64 without checking `input_format_parquet_local_time_as_utc`, which controls this.
