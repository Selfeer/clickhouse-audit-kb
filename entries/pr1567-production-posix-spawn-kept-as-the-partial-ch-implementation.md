---
id: "pr1567-production-posix-spawn-kept-as-the-partial-ch-implementation"
pr: 1567
pr_title: "Features/25.3/fips ch binary extended testing - third attempt"
base: "releases/25.3.8-fips"
pr_state: "merged"
title: "Production posix_spawn kept as the partial CH implementation"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "commit"
components: ["build", "fips"]
paths: []
settings: []
keywords: ["posix_spawn", "posix_spawn_2", "musl", "ACVP", "ssl-shim", "FIPS"]
applies_to: ["releases/25.3.8-fips"]
finding_source: "commit"
auditor: "Enmk"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1567/commits/0d84455ceab10bb8ad26e57fb2d1a5078e26b303"
responder: "DimensionWieldr"
response_url: "https://github.com/Altinity/ClickHouse/pull/1567/commits/0d84455ceab10bb8ad26e57fb2d1a5078e26b303"
decided_at: "2026-03-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1567: Production posix_spawn kept as the partial CH implementation

## Finding

ClickHouse's `posix_spawn` is a partial implementation lacking the safety fixes of upstream musl (pipe fd clobbering protection, close-on-exec ordering, signal blocking); only the separate `posix_spawn_2` used by SSL/ACVP tests has them.

## Developer response

The full musl implementation was first adopted, then reverted for the server; the complete version lives in a separate `posix_spawn_2` used only by the SSL/ACVP test harness, keeping the FIPS test integration from changing production process spawning.

## Quote

> Revert posix_spawn to original CH implementation; Create posix_spawn_2, used only for ssl/acvp tests

## Guidance for auditors

Do not flag that the FIPS SSL/ACVP test PR left the original `posix_spawn` in place or duplicated it as `posix_spawn_2`: the full musl version is intentionally limited to the test harness.
