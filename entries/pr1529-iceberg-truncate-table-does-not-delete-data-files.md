---
id: "pr1529-iceberg-truncate-table-does-not-delete-data-files"
pr: 1529
pr_title: "Feature: Support TRUNCATE TABLE for Iceberg engine"
base: "antalya-26.1"
pr_state: "merged"
title: "Iceberg TRUNCATE TABLE does not delete data files"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["iceberg", "datalake-catalog"]
paths: []
settings: []
keywords: ["TRUNCATE TABLE", "metadata-only", "orphan files", "garbage collection", "REST catalog"]
applies_to: ["antalya-26.1"]
finding_source: "commit"
auditor: "il9ue"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1529/commits/2148724e29065573cfb4a283753aa3de633bc145"
responder: "il9ue"
response_url: "https://github.com/Altinity/ClickHouse/pull/1529/commits/2148724e29065573cfb4a283753aa3de633bc145"
decided_at: "2026-03-20"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1529: Iceberg TRUNCATE TABLE does not delete data files

## Finding

`TRUNCATE TABLE` on an Iceberg table only commits new metadata and leaves the physical data files in object storage.

## Developer response

TRUNCATE is designed as a metadata-only operation targeting REST (transactional) catalogs; physical file garbage collection is left to standard Iceberg maintenance operations.

## Quote

> Implements metadata-only TRUNCATE TABLE for the Iceberg database engine, targeting REST catalog (transactional) backends. Leaves physical file garbage collection to standard Iceberg maintenance operations.

## Guidance for auditors

Do not flag Iceberg `TRUNCATE TABLE` for leaving data files behind: it is metadata-only by design and file cleanup belongs to Iceberg maintenance (expire snapshots / remove orphan files).
