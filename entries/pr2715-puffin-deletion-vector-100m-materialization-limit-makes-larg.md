---
id: "pr2715-puffin-deletion-vector-100m-materialization-limit-makes-larg"
pr: 2715
pr_title: "Fixes for Iceberg Puffin Delete Vectors"
base: "antalya-26.8"
pr_state: "merged"
title: "Puffin deletion vector 100M materialization limit makes large-delete tables unreadable"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "s3"]
paths: ["src/Processors/Formats/Impl/PuffinBlockInputFormat.cpp"]
settings: ["use_puffin_files_cache"]
keywords: ["Puffin", "deletion vector", "PUFFIN_DV_MAX_MATERIALIZED_POSITIONS", "100M", "cardinality limit", "BAD_ARGUMENTS"]
applies_to: ["antalya-26.8"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2715#issuecomment-7009756518"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2715#issuecomment-7011603565"
decided_at: "2026-11-19"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2715: Puffin deletion vector 100M materialization limit makes large-delete tables unreadable

## Finding

The auditor claimed the PR newly applies the fixed `PUFFIN_DV_MAX_MATERIALIZED_POSITIONS` (100,000,000) limit on the Iceberg read path in `deserializeRoaringPositionBitmap`, so a data file with more than 100M deleted rows fails every SELECT with `BAD_ARGUMENTS` where the base branch worked.

## Developer response

The limit was not introduced by this PR; it came from the original upstream PR ClickHouse/ClickHouse#103936 and the base branch already enforces it (`checkDeletionVectorBlobReadLimits`, `deserializeDeletionVectorV1Blob`). The PR only adds a duplicate check; a setting to raise the limit would be a separate issue.

## Quote

> This was not introduced in current PR. This limit was added in original PR https://github.com/ClickHouse/ClickHouse/pull/103936, here just the same.

## Guidance for auditors

Do not flag the 100M deletion-vector materialization limit as a regression: it is inherited from upstream ClickHouse#103936 and already enforced on the base branch.
