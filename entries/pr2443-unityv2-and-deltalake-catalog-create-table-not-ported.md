---
id: "pr2443-unityv2-and-deltalake-catalog-create-table-not-ported"
pr: 2443
pr_title: "Antalya 26.8: Native `CREATE TABLE` / `DROP TABLE` for DataLakeCatalog; optionally prune on `DROP`"
base: "antalya-26.8"
pr_state: "merged"
title: "UnityV2 and DeltaLake catalog CREATE TABLE not ported"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "description"
components: ["datalake-catalog", "delta-lake"]
paths: []
settings: []
keywords: ["CREATE TABLE", "UnityV2", "DeltaLake catalog", "DataLakeCatalog", "backport"]
applies_to: ["antalya-26.8"]
finding_source: "description"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2443"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2443"
decided_at: "2026-10-12"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2443: UnityV2 and DeltaLake catalog CREATE TABLE not ported

## Finding

Native CREATE TABLE for DataLakeCatalog on antalya-26.8 lacks UnityV2 catalog support and DeltaLake catalog registration/createTable.

## Developer response

Those parts depend on upstream UnityV2 and DeltaLake catalog features not present on antalya-26.8.

## Quote

> UnityV2 catalog support (UnityV2Catalog.{h,cpp}, its CREATE TABLE branches, integration test) — depends on the upstream UnityV2 catalog feature not on antalya-26.8

## Guidance for auditors

Do not flag missing UnityV2 or DeltaLake catalog CREATE TABLE on antalya-26.8; they depend on absent upstream features.
