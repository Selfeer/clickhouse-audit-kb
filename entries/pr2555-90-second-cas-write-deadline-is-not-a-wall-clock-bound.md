---
id: "pr2555-90-second-cas-write-deadline-is-not-a-wall-clock-bound"
pr: 2555
pr_title: "Never resend a CAS blob's object-creating S3 request"
base: "antalya-26.6-20261008"
pr_state: "merged"
title: "90-second CAS write deadline is not a wall-clock bound"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["cas", "s3"]
paths: []
settings: ["request_timeout_ms"]
keywords: ["90 seconds", "deadline", "wall-clock", "retry", "object-creating request"]
applies_to: ["antalya-26.6-20261008"]
finding_source: "ai-audit"
auditor: "k-morozov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2555#pullrequestreview-5549865728"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2555#issuecomment-6225304523"
decided_at: "2026-10-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2555: 90-second CAS write deadline is not a wall-clock bound

## Finding

The documentation promises a 90-second wall-clock bound on CAS blob writes that the code does not enforce; an operation can run longer.

## Developer response

The 90 s is intended as a deadline for starting new attempts, not a total wall-clock limit: an attempt already started can run up to `request_timeout_ms` and part uploads keep their own retries. The docs were corrected to say so, and bounding the longer tail is a follow-up.

## Quote

> The 90 s is a deadline for starting attempts, not a wall-clock bound: no new attempt starts after it, but an attempt already started can run longer

## Guidance for auditors

Do not flag CAS blob writes for exceeding 90 seconds: the 90 s limit only stops new attempts from starting, and in-flight attempts may legitimately run longer.
