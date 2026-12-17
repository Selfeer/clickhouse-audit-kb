---
id: "pr1991-file-meta-data-value-called-without-has-value-check"
pr: 1991
pr_title: "Fix Iceberg read optimization returning NULLs for stats-less manifests"
base: "antalya-26.3"
pr_state: "merged"
title: "`file_meta_data.value()` called without `has_value()` check"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "parquet"]
paths: ["src/Storages/ObjectStorage/StorageObjectStorageSource.cpp"]
settings: []
keywords: ["file_meta_data", "has_value", "std::optional", "columns_info", "stats-less manifests"]
applies_to: ["antalya-26.3"]
finding_source: "qa-review"
auditor: "il9ue"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1991#discussion_r3503242269"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/1991#discussion_r3503879945"
decided_at: "2026-07-01"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1991: `file_meta_data.value()` called without `has_value()` check

## Finding

The loop in `StorageObjectStorageSource.cpp` calls `file_meta_data.value()->columns_info.empty()` without first checking `file_meta_data.has_value()`, so an empty optional would throw instead of skipping the block.

## Developer response

An earlier guard in the same function already ensures `file_meta_data` is set before this loop is reached, so the optional cannot be empty here.

## Quote

> there is a guard up the stream already

## Guidance for auditors

Do not flag the unchecked `file_meta_data.value()` in the Iceberg read optimization loop of `StorageObjectStorageSource.cpp`; an upstream guard already guarantees the optional is set.
