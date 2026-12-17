---
id: "pr2300-single-attempt-s3-client-failures-logged-below-error"
pr: 2300
pr_title: "CAS improvements"
base: "antalya-26.6"
pr_state: "merged"
title: "Single-attempt S3 client failures logged below Error"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["cas", "s3"]
paths: []
settings: []
keywords: ["getSingleAttemptClient", "SingleAttemptRetryStrategy", "log level", "Error", "conditional write"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2300/commits/438e063e7d79002997d600847b0a94c37e13fc9c"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2300/commits/438e063e7d79002997d600847b0a94c37e13fc9c"
decided_at: "2026-09-04"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2300: Single-attempt S3 client failures logged below Error

## Finding

Failed attempts of the single-attempt S3 client (`SingleAttemptRetryStrategy`) are no longer logged at Error level, potentially hiding S3 failures.

## Developer response

That client serves CAS conditional writes, where a failed attempt is not final: the request engine resolves the outcome by a read and reissues, so logging it as Error was misleading.

## Quote

> a failed attempt there is not the final answer — `CasOperation::writeLoop` resolves the outcome by a read and reissues

## Guidance for auditors

Do not flag the lowered log level for single-attempt S3 client failures: the CAS request engine handles and retries them.
