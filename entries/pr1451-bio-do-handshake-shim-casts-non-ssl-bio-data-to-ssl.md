---
id: "pr1451-bio-do-handshake-shim-casts-non-ssl-bio-data-to-ssl"
pr: 1451
pr_title: "25.3.8-fips: openssl-cmake: shim fixes for MongoDB"
base: "releases/25.3.8-fips"
pr_state: "merged"
title: "BIO_do_handshake shim casts non-SSL BIO data to SSL"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["build", "fips"]
paths: ["contrib/openssl-cmake/include/evp_API_shim.h"]
settings: []
keywords: ["BIO_do_handshake", "BIO_get_data", "SSL BIO", "aws-lc shim", "MongoDB", "FIPS"]
applies_to: ["releases/25.3.8-fips"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1451#discussion_r2863514157"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1451#discussion_r2863553244"
decided_at: "2026-02-27"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1451: BIO_do_handshake shim casts non-SSL BIO data to SSL

## Finding

The `BIO_do_handshake` shim assumes `b` is an SSL BIO and casts `BIO_get_data(b)` to `SSL *`; if called on a chain head (filter/connect BIO above SSL) it would dereference an invalid pointer.

## Developer response

The only call site is `mongoc-stream-tls-openssl.c:569`, and the BIO passed there is the SSL BIO created by `BIO_new_ssl`, so the non-SSL case cannot occur.

## Quote

> The only call site for this function in the entire codebase is `mongoc-stream-tls-openssl.c:569`, and `openssl->bio` is assigned at line 793 from `bio_ssl`, which is the SSL BIO created by `BIO_new_ssl`.

## Guidance for auditors

Do not flag the FIPS `BIO_do_handshake` shim for assuming an SSL BIO: its sole caller (MongoDB driver) always passes the BIO from `BIO_new_ssl`.
