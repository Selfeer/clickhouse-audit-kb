---
id: "pr1868-s3tablescatalog-droptable-increments-rest-catalog-profile-ev"
pr: 1868
pr_title: "Profile events for Iceberg catalogs"
base: "antalya-26.3"
pr_state: "merged"
title: "S3TablesCatalog::dropTable increments REST catalog profile events"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["datalake-catalog", "iceberg", "s3"]
paths: ["src/Databases/DataLake/S3TablesCatalog.cpp", "src/Common/ProfileEvents.cpp"]
settings: []
keywords: ["ProfileEvents", "DataLakeRestCatalogDropTable", "S3TablesCatalog", "metrics attribution", "dropTable"]
applies_to: ["antalya-26.3"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1868#issuecomment-4648993065"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1868#issuecomment-4668623494"
decided_at: "2026-06-10"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1868: S3TablesCatalog::dropTable increments REST catalog profile events

## Finding

The audit claimed `S3TablesCatalog::dropTable` incrementing `DataLakeRestCatalogDropTable` / `DataLakeRestCatalogDropTableMicroseconds` pollutes REST-catalog metrics, and S3 Tables should have its own events.

## Developer response

`S3TablesCatalog` is a subclass of `RestCatalog` that overrides only `dropTable`; all its other operations already count into `DataLakeRestCatalog*` events, so using the REST drop event is consistent.

## Quote

> `S3TablesCatalog` is a subclass of `RestCatalog`, and overrides only `dropTable` method, all other operations are from parent class, and all other events are calculated into `DataLakeRestCatalog...` events.

## Guidance for auditors

Do not flag S3 Tables operations counting into `DataLakeRestCatalog*` profile events: `S3TablesCatalog` is a `RestCatalog` subclass and shares its metrics by design.
