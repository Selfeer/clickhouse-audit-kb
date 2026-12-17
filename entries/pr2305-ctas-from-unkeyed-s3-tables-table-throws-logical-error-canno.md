---
id: "pr2305-ctas-from-unkeyed-s3-tables-table-throws-logical-error-canno"
pr: 2305
pr_title: "Native `CREATE TABLE` / `DROP TABLE` for DataLakeCatalog; optionally prune on `DROP`"
base: "antalya-26.6"
pr_state: "merged"
title: "CTAS from unkeyed S3 Tables table throws LOGICAL_ERROR 'Cannot set engine'"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["datalake-catalog", "iceberg"]
paths: ["src/Databases/DataLake/DatabaseDataLake.cpp", "src/Interpreters/InterpreterCreateQuery.cpp"]
settings: []
keywords: ["CREATE TABLE AS", "S3 Tables", "Cannot set engine", "LOGICAL_ERROR", "managesTableLocation", "unkeyed table"]
applies_to: ["antalya-26.6"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2305#issuecomment-5999014441"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2305#issuecomment-6012939313"
decided_at: "2026-10-06"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2305: CTAS from unkeyed S3 Tables table throws LOGICAL_ERROR 'Cannot set engine'

## Finding

For a location-managed (S3 Tables) catalog table without PARTITION BY and ORDER BY, `getCreateTableQueryImpl` returns a create query with no storage clause, so engine-less `CREATE TABLE ... AS` hits the `Cannot set engine, it's a bug` LOGICAL_ERROR branch in `InterpreterCreateQuery::setEngine`.

## Developer response

The author judged the findings non-blocking and will fix them in subsequent PRs, most likely when porting to 26.8.

## Quote

> None of those findings are really blocking us, and I will fix them in subsequent PRs, most likely when porting onto 26.8

## Guidance for auditors

Before re-raising the engine-less CTAS LOGICAL_ERROR for unkeyed S3 Tables sources on 26.6, check whether the 26.8 port fixed it; it was knowingly deferred.
