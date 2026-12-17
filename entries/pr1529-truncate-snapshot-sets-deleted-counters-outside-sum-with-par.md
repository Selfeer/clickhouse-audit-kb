---
id: "pr1529-truncate-snapshot-sets-deleted-counters-outside-sum-with-par"
pr: 1529
pr_title: "Feature: Support TRUNCATE TABLE for Iceberg engine"
base: "antalya-26.1"
pr_state: "merged"
title: "Truncate snapshot sets deleted counters outside sum_with_parent_snapshot"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/MetadataGenerator.cpp"]
settings: []
keywords: ["truncate", "snapshot summary", "deleted_records", "deleted_data_files", "sum_with_parent_snapshot"]
applies_to: ["antalya-26.1"]
finding_source: "review"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1529#discussion_r2994760339"
responder: "il9ue"
response_url: "https://github.com/Altinity/ClickHouse/pull/1529#discussion_r2998611551"
decided_at: "2026-03-27"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1529: Truncate snapshot sets deleted counters outside sum_with_parent_snapshot

## Finding

TRUNCATE snapshot summary fields are set separately instead of reusing `sum_with_parent_snapshot`.

## Developer response

`sum_with_parent_snapshot` already zeroes the cumulative totals for truncate. `deleted_records` and `deleted_data_files`, however, must be taken from the parent snapshot because they describe what was removed, so they are set separately.

## Quote

> However deleted_records and deleted_data_files are different: they need to be populated from the parent snapshot's values (not zero), since they represent what was removed.

## Guidance for auditors

Do not flag that the Iceberg truncate snapshot fills `deleted_records`/`deleted_data_files` from the parent: they must reflect what was removed, while totals are zeroed.
