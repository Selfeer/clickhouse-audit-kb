---
id: "pr1808-s3-tables-warehouse-encoding-fallback-produces-malformed-res"
pr: 1808
pr_title: "Antalya 26.3: S3 tables iceberg support"
base: "antalya-26.3"
pr_state: "merged"
title: "S3 Tables warehouse-encoding fallback produces malformed REST prefix"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["datalake-catalog", "s3", "iceberg"]
paths: ["src/Databases/DataLake/S3TablesCatalog.cpp"]
settings: []
keywords: ["config.prefix", "Poco::URI::encode", "warehouse ARN", "S3TablesCatalog", "percent-encoding"]
applies_to: ["antalya-26.3"]
finding_source: "ai-audit"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1808#issuecomment-4593778059"
responder: "subkanthi"
response_url: "https://github.com/Altinity/ClickHouse/pull/1808#issuecomment-4615866642"
decided_at: "2026-06-03"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1808: S3 Tables warehouse-encoding fallback produces malformed REST prefix

## Finding

In the `S3TablesCatalog` constructor, when the catalog `config` response omits `prefix`, `Poco::URI::encode(warehouse_, "", ...)` leaves `:` and `/` of the ARN unescaped, producing a broken REST prefix (AWS itself always supplies `prefix`).

## Developer response

The author acknowledged the low-severity findings and moved them to a follow-up issue: https://github.com/Altinity/ClickHouse/issues/1866.

## Quote

> created https://github.com/Altinity/ClickHouse/issues/1866 to address the low defects reported in audit-review.

## Guidance for auditors

Do not re-report the unescaped ARN in the S3 Tables `config.prefix` fallback as new; it is tracked in https://github.com/Altinity/ClickHouse/issues/1866.
