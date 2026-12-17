---
id: "pr1444-fips-build-drops-postgres-sha-2-md5-sources"
pr: 1444
pr_title: "25.3.8-FIPS: enable all libraries"
base: "releases/25.3.8-fips"
pr_state: "merged"
title: "FIPS build drops postgres SHA-2/MD5 sources"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "review"
components: ["build", "fips"]
paths: ["contrib/postgres-cmake/CMakeLists.txt"]
settings: []
keywords: ["FIPS", "postgres", "sha2.c", "cryptohash_openssl", "AWS-LC", "SHA256_Transform"]
applies_to: ["releases/25.3.8-fips"]
finding_source: "review"
auditor: "Enmk"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1444#discussion_r2847821912"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1444#discussion_r2847909483"
decided_at: "2026-02-24"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1444: FIPS build drops postgres SHA-2/MD5 sources

## Finding

The FIPS build removes postgres `sha2.c`, `sha1.c`, `md5.c` and related sources, even though SHA-2 is allowed under FIPS 140-3, so the algorithms appear to be lost.

## Developer response

No algorithm is lost. In FIPS mode `cryptohash_openssl.c` replaces `cryptohash.c` and delegates to OpenSSL (AWS-LC) through `EVP_DigestInit_ex`. The internal implementations had to go because they collided with names from the preloaded shim header, such as `SHA256_Transform`, and the change mirrors the postgres Makefile.

## Quote

> With this change, I'm including `cryptohash_openssl.c` below in FIPS mode which offloads those cryptographic functions to openssl (aws-lc in our case) instead of having an internal implementation. Bottom line is that we haven't lost any algorithm due to that change.

## Guidance for auditors

Do not report that the FIPS build loses SHA-2/MD5 in postgres: the internal implementations are replaced by `cryptohash_openssl.c` backed by AWS-LC.
