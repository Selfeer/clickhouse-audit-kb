---
id: "pr2534-batch-delete-probe-expects-gone-for-an-absent-key-on-aws"
pr: 2534
pr_title: "Batch conditional CAS GC blob deletes on S3"
base: "antalya-26.8"
pr_state: "merged"
title: "Batch delete probe expects Gone for an absent key on AWS"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "review"
components: ["cas", "s3"]
paths: ["src/Disks/DiskObjectStorage/MetadataStorages/ContentAddressed/Backend/CasProbe.cpp"]
settings: ["objects_chunk_size_to_delete"]
keywords: ["DeleteObjects", "conditional delete", "ETag", "Gone", "batch probe", "GC"]
applies_to: ["antalya-26.8"]
finding_source: "review"
auditor: "lizardoluis"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2534#discussion_r4842351766"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2534#discussion_r4898298391"
decided_at: "2026-12-12"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2534: Batch delete probe expects Gone for an absent key on AWS

## Finding

The conditional batch delete probe expects `Gone` for an already-deleted key, but AWS `DeleteObjects` reports absent keys as `Deleted`, so the probe would fail on AWS and silently disable batching.

## Developer response

Verified on AWS S3: the probe passes, because an absent key with an `ETag` condition gets a per-key error that maps to `Gone`, and GC sends batches there. A mismatch would also be logged, not silent.

## Quote

> Checked on AWS S3: the probe passes there. ... So AWS answers an absent key that carries an `ETag` condition with a per-key error, which maps to `Gone`, and not with `Deleted`.

## Guidance for auditors

Do not claim that the CAS conditional batch delete probe fails on AWS S3 because absent keys return `Deleted`: with an `ETag` condition, AWS returns a per-key error that maps to `Gone`.
