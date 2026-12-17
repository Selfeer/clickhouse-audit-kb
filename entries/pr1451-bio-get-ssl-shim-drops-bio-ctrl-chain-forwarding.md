---
id: "pr1451-bio-get-ssl-shim-drops-bio-ctrl-chain-forwarding"
pr: 1451
pr_title: "25.3.8-fips: openssl-cmake: shim fixes for MongoDB"
base: "releases/25.3.8-fips"
pr_state: "merged"
title: "BIO_get_ssl shim drops BIO_ctrl chain forwarding"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["build", "fips"]
paths: ["contrib/openssl-cmake/include/evp_API_shim.h"]
settings: []
keywords: ["BIO_get_ssl", "BIO_ctrl", "BIO chain", "aws-lc shim", "MongoDB", "FIPS"]
applies_to: ["releases/25.3.8-fips"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1451#discussion_r2863514169"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1451#discussion_r2863544995"
decided_at: "2026-02-27"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1451: BIO_get_ssl shim drops BIO_ctrl chain forwarding

## Finding

Replacing `BIO_get_ssl` with direct `BIO_get_data(b)` only works when `b` is the SSL BIO itself; on chained BIOs it would return the top BIO's private data instead of the SSL object.

## Developer response

In the only consumer (MongoDB contrib), every `BIO_get_ssl` call is made directly on the SSL BIO right after `BIO_new_ssl`, so chain forwarding is never needed.

## Quote

> In our use case (MongoDB contrib), every call for `BIO_get_ssl` is proven to be on the SSL BIO directly and called right after `BIO_new_ssl`

## Guidance for auditors

Do not flag the FIPS `BIO_get_ssl` shim for lacking `BIO_ctrl` chain semantics: all callers in MongoDB contrib use it directly on a fresh SSL BIO.
