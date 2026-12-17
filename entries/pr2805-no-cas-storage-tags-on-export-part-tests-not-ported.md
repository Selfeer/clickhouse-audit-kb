---
id: "pr2805-no-cas-storage-tags-on-export-part-tests-not-ported"
pr: 2805
pr_title: "Antalya 26.8: port the CAS PRs merged into antalya-26.6 after the PR 2540 cut"
base: "antalya-26.8"
pr_state: "merged"
title: "no-cas-storage tags on EXPORT PART tests not ported"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["cas", "export-part", "ci"]
paths: []
settings: []
keywords: ["no-cas-storage", "EXPORT PART", "test tags", "CAS disk"]
applies_to: ["antalya-26.8"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2805"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2805"
decided_at: "2026-11-12"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2805: no-cas-storage tags on EXPORT PART tests not ported

## Finding

The `no-cas-storage` tags of the EXPORT PART stateless tests are missing on antalya-26.8.

## Developer response

26.8 removed them on purpose when it allowed every partition command, including EXPORT PART, on a CAS disk.

## Quote

> The `no-cas-storage` tags of the EXPORT PART stateless tests. 26.8 removed them on purpose in 5a1ffb222a5

## Guidance for auditors

Do not flag missing `no-cas-storage` tags on EXPORT PART tests in antalya-26.8; EXPORT PART is supported on CAS there.
