---
id: "pr1808-s3-tables-credential-refresh-fails-open-on-empty-iam-credent"
pr: 1808
pr_title: "Antalya 26.3: S3 tables iceberg support"
base: "antalya-26.3"
pr_state: "merged"
title: "S3 Tables credential refresh fails open on empty IAM credentials"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["datalake-catalog", "s3", "iceberg"]
paths: ["src/Databases/DataLake/S3TablesCredentialRefresh.cpp", "src/Databases/DataLake/S3TablesCatalog.cpp"]
settings: []
keywords: ["getCatalogIAMCredentials", "credential refresh", "stale credentials", "S3TablesCatalog", "nullptr"]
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

# PR #1808: S3 Tables credential refresh fails open on empty IAM credentials

## Finding

On the catalog-IAM path, when the provider returns empty credentials during refresh, `getCatalogIAMCredentials` returns `nullptr` and the S3 client silently keeps expired credentials, unlike the initial attach which throws `BAD_ARGUMENTS`.

## Developer response

The author acknowledged the low-severity findings and moved them to a follow-up issue: https://github.com/Altinity/ClickHouse/issues/1866.

## Quote

> created https://github.com/Altinity/ClickHouse/issues/1866 to address the low defects reported in audit-review.

## Guidance for auditors

Do not re-report the fail-open S3 Tables credential refresh on empty IAM creds as new; it is tracked in https://github.com/Altinity/ClickHouse/issues/1866.
