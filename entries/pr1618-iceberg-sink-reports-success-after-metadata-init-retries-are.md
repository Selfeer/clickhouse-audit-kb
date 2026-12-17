---
id: "pr1618-iceberg-sink-reports-success-after-metadata-init-retries-are"
pr: 1618
pr_title: "Export partition to apache iceberg"
base: "antalya-26.1"
pr_state: "merged"
title: "Iceberg sink reports success after metadata-init retries are exhausted"
verdict: "out_of_scope"
status: "active"
agreed: false
source_kind: "audit"
components: ["iceberg", "export-partition"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergWrites.cpp"]
settings: []
keywords: ["MAX_TRANSACTION_RETRIES", "initializeMetadata", "retry exhausted", "silent success", "IcebergStorageSink", "metadata conflict"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "vzakaznikov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4269318321"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4269627054"
decided_at: "2026-04-17"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1618: Iceberg sink reports success after metadata-init retries are exhausted

## Finding

In `IcebergStorageSink::finalizeBuffers`/`onFinish`, the loop retrying `initializeMetadata()` up to `MAX_TRANSACTION_RETRIES` has no terminal failure check, so after exhausting retries the write completes without advancing the Iceberg snapshot.

## Developer response

The retry loop is part of the existing Iceberg writes implementation, not the export partition feature added by this PR.

## Quote

> Not an issue of export partitionn - this is related to Iceberg writes implementation

## Guidance for auditors

Do not report the `initializeMetadata()` retry-exhaustion path in `IcebergStorageSink` as an export-partition defect; it belongs to the general Iceberg write path.
