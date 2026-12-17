---
id: "pr1529-iceberg-truncate-leaves-orphaned-files-on-catalog-commit-fai"
pr: 1529
pr_title: "Feature: Support TRUNCATE TABLE for Iceberg engine"
base: "antalya-26.1"
pr_state: "merged"
title: "Iceberg TRUNCATE leaves orphaned files on catalog commit failure"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "datalake-catalog"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergMetadata.cpp"]
settings: []
keywords: ["TRUNCATE", "orphaned files", "cleanup", "updateMetadata", "catalog commit failure", "manifest list"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1529#issuecomment-4127047805"
responder: "il9ue"
response_url: "https://github.com/Altinity/ClickHouse/pull/1529#issuecomment-4159226619"
decided_at: "2026-03-31"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1529: Iceberg TRUNCATE leaves orphaned files on catalog commit failure

## Finding

Audit claimed `IcebergMetadata::truncate` writes the empty manifest list and new `metadata.json` before `catalog->updateMetadata`, with no cleanup lambda like `Mutations.cpp`, so a failed catalog commit permanently orphans both files.

## Developer response

The author acknowledged the missing cleanup but chose to track it in a separate issue (to be opened by QA) with a TODO in the code rather than fixing it in this PR.

## Quote

> Please go ahead and create one for the orphaned file cleanup on catalog commit failure. Happy to link it from the PR description and add a TODO comment in the code pointing to it.

## Guidance for auditors

Do not re-report missing orphan-file cleanup after a failed catalog commit in Iceberg TRUNCATE as new; it is a known deferred follow-up.
