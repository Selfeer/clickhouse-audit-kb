---
id: "pr1560-fips-build-requires-ssl-acvp-harness-on-non-x86-64-aarch64-t"
pr: 1560
pr_title: "SSL/ACVP Test Integration for FIPS - second try"
base: "releases/25.3.8-fips"
pr_state: "merged"
title: "FIPS build requires SSL/ACVP harness on non-x86_64/aarch64 targets"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["build", "fips"]
paths: ["contrib/openssl-cmake/CMakeLists.txt"]
settings: []
keywords: ["FIPS", "ACVP", "ssl-shim", "posix_spawn_2.c", "ppc64le", "s390x", "riscv64", "aws-lc"]
applies_to: ["releases/25.3.8-fips"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1560#discussion_r2965544838"
responder: "Enmk"
response_url: "https://github.com/Altinity/ClickHouse/pull/1560#discussion_r2968427361"
decided_at: "2026-03-20"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1560: FIPS build requires SSL/ACVP harness on non-x86_64/aarch64 targets

## Finding

Codex claimed adding the harness archives to `build-awslc` makes every `FIPS_CLICKHOUSE=1` build compile `posix_spawn_2.c`, which hard-errors on ppc64le/riscv64/s390x, breaking FIPS builds on those architectures.

## Developer response

FIPS builds are only supported on x86_64 and aarch64, so breakage on other architectures is irrelevant.

## Quote

> We are not going to support non-x86_64/aarch64 build, so this is not relevant.

## Guidance for auditors

Do not flag FIPS build failures on architectures other than x86_64/aarch64; those targets are not supported for FIPS builds.
