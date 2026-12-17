---
id: "pr1618-transactional-truncate-builds-double-prefixed-metadata-locat"
pr: 1618
pr_title: "Export partition to apache iceberg"
base: "antalya-26.1"
pr_state: "merged"
title: "Transactional truncate builds double-prefixed metadata location"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "datalake-catalog"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergMetadata.cpp", "src/Storages/ObjectStorage/DataLakes/Iceberg/FileNamesGenerator.cpp"]
settings: []
keywords: ["truncate", "transactional catalog", "metadata location", "double prefix", "generateMetadataName"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4309679661"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4309746358"
decided_at: "2026-04-24"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1618: Transactional truncate builds double-prefixed metadata location

## Finding

In the Iceberg `truncate` flow for transactional catalogs, `metadata_name` from `FileNamesGenerator` is already prefixed with the table location, but the code prepends the location again, producing a malformed metadata URI.

## Developer response

The code belongs to the separate Iceberg TRUNCATE feature, not to export partition.

## Quote

> Truncate related

## Guidance for auditors

Do not raise Iceberg TRUNCATE metadata-location issues on export partition PRs; report them against the truncate feature.
