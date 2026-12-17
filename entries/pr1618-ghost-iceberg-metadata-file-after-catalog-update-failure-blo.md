---
id: "pr1618-ghost-iceberg-metadata-file-after-catalog-update-failure-blo"
pr: 1618
pr_title: "Export partition to apache iceberg"
base: "antalya-26.1"
pr_state: "merged"
title: "Ghost Iceberg metadata file after catalog update failure blocks future commits"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "export-partition", "datalake-catalog"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergMetadata.cpp"]
settings: []
keywords: ["ghost metadata file", "catalog update failure", "transactional catalog", "blocked commits"]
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

# PR #1618: Ghost Iceberg metadata file after catalog update failure blocks future commits

## Finding

For transactional catalogs, a metadata file written before a failed catalog update supposedly remains as a ghost file and permanently blocks future Iceberg commits.

## Developer response

The developer considers the scenario a hallucination that does not match the code, and a second AI review agreed with him.

## Quote

> this does not seem right to be, looks like an hallucination. Ran it through Opus 4.7 and it agrees with me

## Guidance for auditors

Do not claim that a failed catalog update leaves a ghost metadata file that permanently blocks Iceberg export commits without a concrete reproduction.
