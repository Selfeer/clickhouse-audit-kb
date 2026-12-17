---
id: "pr2577-deduplication-block-id-recorded-before-the-cas-commit"
pr: 2577
pr_title: "Say whether a failed CAS ref-log commit can still take effect"
base: "antalya-26.6"
pr_state: "merged"
title: "Deduplication block id recorded before the CAS commit"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["cas", "merge-tree"]
paths: []
settings: ["non_replicated_deduplication_window"]
keywords: ["deduplication", "block id", "ref-log commit", "retry", "lost rows", "precommit"]
applies_to: ["antalya-26.6"]
finding_source: "ai-audit"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2577#issuecomment-6362633949"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2577#issuecomment-6624229034"
decided_at: "2026-11-04"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2577: Deduplication block id recorded before the CAS commit

## Finding

The insert deduplication block id is recorded before the CAS ref-log commit, so a retry within `non_replicated_deduplication_window` after a durable-but-unacknowledged or ambiguous error is skipped as a duplicate and rows can be lost.

## Developer response

The PR only changes error messages; the proper fix is to record the block id in the same ref-log transaction as the part, which is a separate change. The troubleshooting guide now documents the row loss.

## Quote

> Not fixed in this PR: a retry inside `non_replicated_deduplication_window` after such an error is skipped as a duplicate... The fix is to record the block id in the same ref-log transaction as the part; that is a separate change.

## Guidance for auditors

Do not block CAS ref-log error-message PRs on the dedup block id being recorded before the CAS commit; it is a known, documented separate change.
