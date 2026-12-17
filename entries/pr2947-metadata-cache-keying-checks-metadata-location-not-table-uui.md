---
id: "pr2947-metadata-cache-keying-checks-metadata-location-not-table-uui"
pr: 2947
pr_title: "Iceberg: key the metadata files cache on the first read by the catalog `table-uuid`"
base: "antalya-26.8"
pr_state: "merged"
title: "Metadata cache keying checks metadata location, not table UUID"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg", "datalake-catalog", "cache"]
paths: ["src/Databases/DataLake/DatabaseDataLake.cpp"]
settings: []
keywords: ["table-uuid", "metadata-location", "Glue", "metadata files cache", "iceberg_table_uuid"]
applies_to: ["antalya-26.8"]
finding_source: "review"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2947#discussion_r4740606213"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2947#discussion_r4752141559"
decided_at: "2026-12-01"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2947: Metadata cache keying checks metadata location, not table UUID

## Finding

`DatabaseDataLake` checks `iceberg_metadata_file_location` instead of `iceberg_table_uuid` before using catalog-provided table properties.

## Developer response

Glue has no table UUIDs, so the UUID can be empty while the metadata location is set. Both fields are filled only when `metadata-location` is present, so checking the location is more consistent.

## Quote

> It is possible that `iceberg_table_uuid` is empty with filled `iceberg_metadata_file_location`. Glue catalog does not have table UUIDs.

## Guidance for auditors

Do not suggest gating catalog table properties on a non-empty `iceberg_table_uuid`: Glue provides no UUID, and the metadata location is the consistent check.
