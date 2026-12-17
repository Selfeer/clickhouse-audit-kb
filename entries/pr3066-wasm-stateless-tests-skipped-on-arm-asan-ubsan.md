---
id: "pr3066-wasm-stateless-tests-skipped-on-arm-asan-ubsan"
pr: 3066
pr_title: "Stable 26.8 - Skip WASM stateless tests on arm_asan_ubsan"
base: "stable-26.8"
pr_state: "merged"
title: "WASM stateless tests skipped on arm_asan_ubsan"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "description"
components: ["ci", "functions"]
paths: []
settings: []
keywords: ["WASM", "wasmtime", "ASan", "aarch64", "skipped tests"]
applies_to: ["stable-26.8"]
finding_source: "description"
auditor: "CarlosFelipeOR"
finding_url: "https://github.com/Altinity/ClickHouse/pull/3066"
responder: "CarlosFelipeOR"
response_url: "https://github.com/Altinity/ClickHouse/pull/3066"
decided_at: "2026-12-10"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #3066: WASM stateless tests skipped on arm_asan_ubsan

## Finding

WASM stateless tests are skipped on `arm_asan_ubsan` instead of fixing the crash.

## Developer response

Since the upstream wasmtime v50 bump, a WASM trap makes ASan abort the server on aarch64, taking down the rest of the shard.

## Quote

> Since the wasmtime v50 bump (upstream #128834, backported to 26.8 in #132679), a WASM trap makes ASan abort the server on aarch64.

## Guidance for auditors

Do not flag skipped WASM tests on arm ASan builds; the abort comes from upstream wasmtime under ASan.
