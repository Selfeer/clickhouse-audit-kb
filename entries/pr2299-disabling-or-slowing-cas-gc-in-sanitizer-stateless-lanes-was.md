---
id: "pr2299-disabling-or-slowing-cas-gc-in-sanitizer-stateless-lanes-was"
pr: 2299
pr_title: "Issue: CAS-S3 ASan stateless hits MEMORY_LIMIT_EXCEEDED with `cas_gc_interval_sec` 60"
base: "antalya-26.6"
pr_state: null
title: "Disabling or slowing CAS GC in sanitizer stateless lanes was rejected"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "issue"
components: ["cas", "ci"]
paths: ["tests/config/config.d/cas_s3_storage_policy_for_merge_tree_by_default.xml"]
settings: ["cas_gc_interval_sec", "cas_gc_enabled"]
keywords: ["MEMORY_LIMIT_EXCEEDED", "ASan", "disable GC", "gc_interval_sec", "sanitizer lane", "CAS-S3"]
applies_to: ["antalya-26.6"]
finding_source: "issue"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2299"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/issues/2299#issuecomment-5539546339"
decided_at: "2026-09-04"
last_verified_at: null
followup: "https://github.com/Altinity/ClickHouse/pull/2300"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2299: Disabling or slowing CAS GC in sanitizer stateless lanes was rejected

## Finding

ASan CAS-S3 stateless shards hit MEMORY_LIMIT_EXCEEDED with background GC at 60 s; the proposed fix was to lengthen or disable background GC for the sanitizer lane.

## Developer response

Tuning GC will not speed it up and disabling it removes sanitizer coverage of code that actually runs. The real fix is GC performance and per-disk thread usage, addressed in #2300 and #2384.

## Quote

> disabling it - will decrease the tests coverage (and asan is important to capture use after free and other types of issues in the code which is EXECUTED).

## Guidance for auditors

Do not propose disabling or lengthening CAS background GC in sanitizer CI lanes to avoid memory failures: GC coverage under ASan is kept on purpose.
