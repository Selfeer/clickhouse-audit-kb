---
id: "pr2329-shared-v1-config-across-forwarded-user-identities"
pr: 2329
pr_title: "Antalya 26.6: Forward auth tokens to data lake catalogs"
base: "antalya-26.6"
pr_state: "merged"
title: "Shared /v1/config across forwarded user identities"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["datalake-catalog", "token-auth", "oauth", "iceberg"]
paths: ["src/Databases/DataLake/RestCatalog.cpp"]
settings: ["oauth_forward_user_token"]
keywords: ["/v1/config", "config_loaded", "per-user config", "token forwarding", "prefix", "loadConfigIfNeeded"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2329#discussion_r4142663974"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2329#discussion_r4184070743"
decided_at: "2026-10-05"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2329: Shared /v1/config across forwarded user identities

## Finding

With token forwarding, the first authenticated user loads `/v1/config` and sets a single shared `config_loaded` flag, so later users reuse that user's prefix and default storage location; catalogs returning per-principal config would route users to the wrong tenant or warehouse.

## Developer response

The catalogs checked (Polaris, Lakekeeper, Unity Catalog, Nessie, Gravitino, Iceberg reference server) derive `/v1/config` from the warehouse only, not the user. Every subsequent request carries the caller's own token and is authorized by the catalog, so a shared prefix grants no extra access.

## Quote

> The catalogs I checked (Polaris, Lakekeeper, Unity Catalog, Nessie, Gravitino, the Iceberg reference server) build `/v1/config` from `warehouse` only, so it is the same for every user.

## Guidance for auditors

Do not flag the shared `/v1/config` snapshot under `oauth_forward_user_token` as cross-tenant: real catalogs build config per warehouse, and each request is still authorized with the caller's own token.
