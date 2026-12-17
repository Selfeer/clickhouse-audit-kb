---
id: "pr2970-shared-ref-log-flush-misreads-leader-s-cancellation-cause-as"
pr: 2970
pr_title: "Give each CAS request its own window; let the owner stop CAS work"
base: "antalya-26.8"
pr_state: "merged"
title: "Shared ref-log flush misreads leader's cancellation cause as store answer"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["cas", "s3"]
paths: []
settings: []
keywords: ["isQueryStoredCause", "OwnerScope::shared", "ref-log", "QueryCancellationBlocker", "settling read", "READONLY"]
applies_to: ["antalya-26.8"]
finding_source: "review"
auditor: "k-morozov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2970#pullrequestreview-6114600123"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2970#issuecomment-7286943593"
decided_at: "2026-11-30"
last_verified_at: null
followup: "https://github.com/Altinity/ClickHouse/pull/2974"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2970: Shared ref-log flush misreads leader's cancellation cause as store answer

## Finding

Inside `OwnerScope::shared`, `isQueryStoredCause` is always false, so a leader query's stored cancellation cause (e.g. `READONLY`) is taken as a definite S3 refusal; no settling read is done, a landed PUT is missed, the transaction id is reused and the ref-log lane faults.

## Developer response

The finding is correct, but the clean fix depends on porting upstream `ThreadStatus::QueryCancellationBlocker`, which is done in the next PR; fixing it here would require distinguishing substituted causes in 19 call sites.

## Quote

> The finding is correct and important. I propose to fix it in https://github.com/Altinity/ClickHouse/pull/2974, not here.

## Guidance for auditors

When auditing PR 2970 alone, do not report the `isQueryStoredCause` shared-flush issue as new: it is fixed in PR 2974 via `QueryCancellationBlocker`.
