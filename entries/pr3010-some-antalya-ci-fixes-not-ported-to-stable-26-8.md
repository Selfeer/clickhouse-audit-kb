---
id: "pr3010-some-antalya-ci-fixes-not-ported-to-stable-26-8"
pr: 3010
pr_title: "Stable 26.8 - Port CI fixes from Antalya-26.8"
base: "stable-26.8"
pr_state: "merged"
title: "Some Antalya CI fixes not ported to stable-26.8"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["ci", "cas"]
paths: []
settings: []
keywords: ["stable-26.8", "CI port", "CAS log", "replica macro"]
applies_to: ["stable-26.8"]
finding_source: "description"
auditor: "strtgbb"
finding_url: "https://github.com/Altinity/ClickHouse/pull/3010"
responder: "strtgbb"
response_url: "https://github.com/Altinity/ClickHouse/pull/3010"
decided_at: "2026-12-04"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #3010: Some Antalya CI fixes not ported to stable-26.8

## Finding

The stable-26.8 CI port omits the CAS log workaround (#2890), the CAS shard split (#2926) and the unique replica macro (#2556).

## Developer response

These are left out on purpose: CAS is Antalya-only, the shard split PR was closed, and the replica macro has no matching second cluster on stable-26.8.

## Quote

> Left out on purpose: the CAS log workaround (https://github.com/Altinity/ClickHouse/pull/2890) and the closed CAS shard split (https://github.com/Altinity/ClickHouse/pull/2926).

## Guidance for auditors

Do not flag missing CAS CI workarounds or the unique replica macro on stable-26.8; they were intentionally not ported.
