---
id: "pr2483-janitor-batch-deletes-not-capped-by-storage-batch-limit"
pr: 2483
pr_title: "CAS GC: batch the namespace janitor's deletes under a soft time budget"
base: "antalya-26.6"
pr_state: "merged"
title: "Janitor batch deletes not capped by storage batch limit"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "description"
components: ["cas", "s3"]
paths: []
settings: ["cas_gc_io_concurrency", "objects_chunk_size_to_delete"]
keywords: ["namespace janitor", "batch delete", "DeleteObjects", "chunk size"]
applies_to: ["antalya-26.6"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2483"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2483"
decided_at: "2026-10-08"
last_verified_at: null
followup: "https://github.com/Altinity/ClickHouse/pull/2484"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2483: Janitor batch deletes not capped by storage batch limit

## Finding

The namespace janitor splits a 1000-key page into up to `cas_gc_io_concurrency` requests and does not cap by `objects_chunk_size_to_delete`; stores without batch delete waste one refused call per job.

## Developer response

Capping by the storage's batch-delete limit is handled in a separate PR.

## Quote

> Capping by the storage's batch-delete limit (`objects_chunk_size_to_delete`) is a separate PR.

## Guidance for auditors

Do not flag the janitor's uncapped batch deletes in this PR; capping by `objects_chunk_size_to_delete` is a separate change.
