---
id: "pr2074-icebergs3-create-table-with-timezone-literal-in-temporal-tra"
pr: 2074
pr_title: "Export partition - allow non matching partition expressions in case we can prove the destination expression does not split the data"
base: "antalya-26.3"
pr_state: "merged"
title: "`IcebergS3` CREATE TABLE with timezone literal in temporal transform fails with BAD_GET"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "export-partition"]
paths: ["src/Storages/MergeTree/ExportPartitionUtils.cpp", "src/Storages/ObjectStorage/DataLakes/Iceberg/Utils.cpp"]
settings: ["iceberg_partition_timezone", "allow_experimental_insert_into_iceberg"]
keywords: ["toRelativeDayNum", "timezone literal", "BAD_GET", "day transform UTC", "IcebergS3 PARTITION BY"]
applies_to: ["antalya-26.3"]
finding_source: "qa-review"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2074#issuecomment-5104936953"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2074#issuecomment-5109199381"
decided_at: "2026-07-28"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2074: `IcebergS3` CREATE TABLE with timezone literal in temporal transform fails with BAD_GET

## Finding

`CREATE TABLE ... ENGINE = IcebergS3(...) PARTITION BY toRelativeDayNum(event_time, 'UTC')` fails with `BAD_GET` (has String, requested Int64), while the bare `toRelativeDayNum(event_time)` with `iceberg_partition_timezone` works; the auditor asked whether the timezone-literal form should be supported.

## Developer response

The Iceberg `day` transform is always UTC per the Iceberg spec, so parsing a timezone argument in the transform does not make sense; the supported way to change the timezone is the `iceberg_partition_timezone` setting, which export partition respects.

## Quote

> As far as I could understand from apache iceberg docs and articles, the `day` transform is always UTC. Therefore, it does not make sense to parse the timezone argument in those functions.

## Guidance for auditors

Do not report the timezone-literal form of temporal transforms in `IcebergS3` `PARTITION BY` as an export partition bug; Iceberg date transforms are UTC and `iceberg_partition_timezone` is the supported mechanism.
