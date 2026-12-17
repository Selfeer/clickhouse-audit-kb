---
id: "pr2715-deletion-vector-etag-change-raises-bad-arguments"
pr: 2715
pr_title: "Fixes for Iceberg Puffin Delete Vectors"
base: "antalya-26.8"
pr_state: "merged"
title: "Deletion vector ETag change raises BAD_ARGUMENTS"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg", "s3"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergDeletionVector.cpp"]
settings: []
keywords: ["deletion vector", "puffin", "ETag", "BAD_ARGUMENTS", "immutable object", "retry"]
applies_to: ["antalya-26.8"]
finding_source: "review"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2715#discussion_r4629817610"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2715#discussion_r4630378364"
decided_at: "2026-11-19"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2715: Deletion vector ETag change raises BAD_ARGUMENTS

## Finding

When a deletion vector object's ETag changes during the read, the code throws `BAD_ARGUMENTS`, so callers and retry logic cannot tell it apart from a malformed deletion vector. It should use a "changed during read" code, as the S3/Azure path does.

## Developer response

Iceberg objects, including deletion vectors, are immutable, and changes are written as new objects. A changed ETag can only come from anomalous third-party activity, which means the table is broken. So the error must not be retryable.

## Quote

> Deletion Vector (as well as other Iceberg objects) must be immutable ... So changing Etag can be result only as a result of anomaly third-party activity on storage. Table is broken in this case.

## Guidance for auditors

Do not suggest a retryable "changed during read" error for an Iceberg deletion vector ETag mismatch: immutable Iceberg objects changing means the table is corrupted.
