---
id: "pr1814-iceberg-manifests-without-column-stats-are-valid"
pr: 1814
pr_title: "Fix Iceberg read optimization returning NULLs for stats-less manifests (#1545) — antalya-26.3"
base: "antalya-26.3"
pr_state: "closed"
title: "Iceberg manifests without column stats are valid"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg"]
paths: ["src/Storages/ObjectStorage/DataLakes/Common/AvroForIcebergDeserializer.cpp"]
settings: []
keywords: ["column stats", "manifest", "pyiceberg", "optional fields", "stats-less", "NULLs"]
applies_to: ["antalya-26.3"]
finding_source: "review"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1814#discussion_r3288494749"
responder: "il9ue"
response_url: "https://github.com/Altinity/ClickHouse/pull/1814#discussion_r3301794483"
decided_at: "2026-05-26"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1814: Iceberg manifests without column stats are valid

## Finding

Avro manifest entries with no per-column statistics might be invalid and should not be accepted.

## Developer response

The Iceberg spec makes all per-file stats fields optional, and writers such as pyiceberg (default settings) and various v1 writers omit them. The schema lives in table metadata, not in manifest stats. A missing stat therefore means "unknown", not "column absent".

## Quote

> per the Iceberg spec, the per-file column stats fields on data_file (value_counts, column_sizes, null_value_counts, lower_bounds, upper_bounds, nan_value_counts) are all optional. The manifest is valid without any of them

## Guidance for auditors

Do not treat Iceberg manifests without per-file column stats as malformed, and do not infer from missing stats that columns are absent.
