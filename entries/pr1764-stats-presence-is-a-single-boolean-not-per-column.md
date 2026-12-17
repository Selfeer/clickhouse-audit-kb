---
id: "pr1764-stats-presence-is-a-single-boolean-not-per-column"
pr: 1764
pr_title: "Fix Iceberg read optimization returning NULLs for stats-less manifests (#1545)"
base: "antalya-26.1"
pr_state: "closed"
title: "Stats presence is a single boolean, not per column"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["iceberg"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/ManifestFile.cpp"]
settings: []
keywords: ["any_stats_field_present", "stats-less manifest", "NULLs", "read optimization", "schema evolution"]
applies_to: ["antalya-26.1"]
finding_source: "description"
auditor: "il9ue"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1764"
responder: "il9ue"
response_url: "https://github.com/Altinity/ClickHouse/pull/1764"
decided_at: "2026-05-20"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1764: Stats presence is a single boolean, not per column

## Finding

`any_stats_field_present` is a single boolean per data file rather than a per-column presence set.

## Developer response

Schema evolution is already handled upstream of the optimization by `getInitialSchemaByPath`, so a per-column set is unnecessary.

## Quote

> A per-column presence set was considered but is unnecessary because schema evolution is already handled upstream of the optimization; the boolean is sufficient.

## Guidance for auditors

Do not demand a per-column stats presence set for the Iceberg absent-NULL optimization; the boolean gate was chosen deliberately.
