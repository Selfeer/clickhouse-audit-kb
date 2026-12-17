---
id: "pr2881-insert-path-has-the-same-ambiguous-commit-cleanup-bug-as-com"
pr: 2881
pr_title: " Antalya 26.8: Fix bug in iceberg manifest compaction when the catalog update fails"
base: "antalya-26.8"
pr_state: "merged"
title: "INSERT path has the same ambiguous-commit cleanup bug as compaction"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "datalake-catalog"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/Compaction.cpp", "src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergWrites.cpp"]
settings: []
keywords: ["INSERT path", "commit state unknown", "cleanup", "manifest compaction", "Glue", "REST catalog"]
applies_to: ["antalya-26.8"]
finding_source: "qa-review"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2881#issuecomment-7131008891"
responder: "subkanthi"
response_url: "https://github.com/Altinity/ClickHouse/pull/2881#issuecomment-7131008891"
decided_at: "2026-11-24"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2881: INSERT path has the same ambiguous-commit cleanup bug as compaction

## Finding

The reviewer noted the PR fixes ambiguous catalog-commit cleanup only in the manifest compaction path, while the regular Iceberg INSERT path (and mutations, drop partition) still deletes files after an ambiguous commit outcome, and asked for consistency.

## Developer response

The developer acknowledged the INSERT flow has the same issue but proposed handling it in a separate PR aimed at upstream, keeping this PR scoped to compaction.

## Quote

> Yes the `INSERT` flow has the same issue , can that be a separate PR that we create for upstream?

## Guidance for auditors

Do not block the compaction fix because INSERT/mutation paths still clean up after ambiguous catalog commits; that is deferred to a separate PR.
