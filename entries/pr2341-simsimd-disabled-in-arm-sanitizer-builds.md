---
id: "pr2341-simsimd-disabled-in-arm-sanitizer-builds"
pr: 2341
pr_title: "Antalya-26.6 - Do not build SimSIMD for ARM sanitizer builds"
base: "antalya-26.6"
pr_state: "merged"
title: "SimSIMD disabled in ARM sanitizer builds"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "commit"
components: ["build", "ci"]
paths: []
settings: []
keywords: ["SimSIMD", "SVE", "SIGILL", "arm_tsan", "sanitizer", "_simsimd_capabilities_arm"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "CarlosFelipeOR"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2341/commits/b315734b2ac3df90be5d03c72b381e4ae9b51983"
responder: "CarlosFelipeOR"
response_url: "https://github.com/Altinity/ClickHouse/pull/2341/commits/b315734b2ac3df90be5d03c72b381e4ae9b51983"
decided_at: "2026-09-10"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2341: SimSIMD disabled in ARM sanitizer builds

## Finding

ARM sanitizer builds do not include SimSIMD, so vector distance functions use a different code path there than in release builds.

## Developer response

SimSIMD's ARM capability probe is compiled with SVE and sanitizer codegen emits an SVE instruction, causing SIGILL on CPUs without SVE; the exclusion is a workaround to drop once the probe is fixed upstream.

## Quote

> Drop this once the probe is fixed upstream.

## Guidance for auditors

Do not flag SimSIMD being excluded from ARM sanitizer builds: it is a temporary workaround for an SVE SIGILL in the upstream capability probe.
