---
id: "pr2010-auth-token-event-counted-on-successful-use-not-on-cache-hit"
pr: 2010
pr_title: "Datalake catalog auth token profile events"
base: "antalya-26.3"
pr_state: "closed"
title: "Auth token event counted on successful use, not on cache hit"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["datalake-catalog", "token-auth"]
paths: ["src/Databases/DataLake/RestCatalog.cpp"]
settings: []
keywords: ["profile events", "auth token", "cache hits", "revoked token", "used_cache"]
applies_to: ["antalya-26.3"]
finding_source: "review"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2010#discussion_r3614355600"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2010#discussion_r3757747912"
decided_at: "2026-08-11"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2010: Auth token event counted on successful use, not on cache hit

## Finding

`DataLakeRestCatalogAuthTokenCacheHits` should be incremented where the token cache is hit, instead of passing a `used_cache` flag around.

## Developer response

The event counts token requests, not cache lookups. A cached token may have been revoked, so the counter increases only after the token is successfully used in `BuilderRWBufferFromHTTP`. Otherwise a new token has to be requested.

## Quote

> `getAuthHeaders` can return cached token, but we don't know if it correct or not, it can be revoked. So counter increased only when token is successfully used in `BuilderRWBufferFromHTTP`.

## Guidance for auditors

Do not flag that the REST catalog token cache-hit event is not incremented at cache lookup: it intentionally counts only tokens that were used successfully.
