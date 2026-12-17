---
id: "pr1581-prewhere-fails-on-iceberg-files-written-before-a-column-rena"
pr: 1581
pr_title: "Antalya 26.1 Backport of #95476, #98360, #100361 - enable prewhere for iceberg (and fixes)"
base: "antalya-26.1"
pr_state: "merged"
title: "PREWHERE fails on Iceberg files written before a column rename"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg", "parquet"]
paths: ["src/Storages/ObjectStorage/StorageObjectStorageSource.cpp", "src/Storages/ObjectStorage/StorageObjectStorage.cpp"]
settings: []
keywords: ["prewhere", "schema evolution", "column rename", "Not found column", "initial_header"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1581#issuecomment-4133252928"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1581#issuecomment-4133252928"
decided_at: "2026-03-26"
last_verified_at: null
followup: null
documented_in: "src/Storages/ObjectStorage/StorageObjectStorage.cpp"
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1581: PREWHERE fails on Iceberg files written before a column rename

## Finding

With PREWHERE enabled for Iceberg, files predating a column rename get an `initial_header` with old column names while `prewhere_info` uses current names, so `preparePrewhere` throws "Not found column".

## Developer response

The defect comes verbatim from upstream PR #95476 and is already noted in a TODO in `StorageObjectStorage.cpp`; it is not introduced by the backport.

## Quote

> This defect is **NOT introduced by this Altinity PR**. It originates from upstream PR #95476

## Guidance for auditors

Do not attribute Iceberg PREWHERE failures after schema evolution (column renames) to the Antalya backport: the issue is inherited from upstream #95476 and tracked by an in-code TODO.
