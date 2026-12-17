---
id: "pr3120-declared-s3-404-and-412-answers-are-not-counted-in-request-e"
pr: 3120
pr_title: "Do not count declared S3 404 and 412 answers as errors"
base: "antalya-26.8"
pr_state: "merged"
title: "Declared S3 404 and 412 answers are not counted in request error counters"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["s3", "cas"]
paths: []
settings: []
keywords: ["S3RequestsErrors", "DiskS3RequestsErrors", "412", "404", "ExpectedAnswers", "conditional write", "error counters"]
applies_to: ["antalya-26.8"]
finding_source: "commit"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/3120/commits/59eca53da80efc65124647d4a12517ad4068a79b"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/3120/commits/59eca53da80efc65124647d4a12517ad4068a79b"
decided_at: "2026-12-14"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #3120: Declared S3 404 and 412 answers are not counted in request error counters

## Finding

`S3*RequestsErrors` and `DiskS3*RequestsErrors` no longer count some 404 and 412 responses, under-reporting S3 errors.

## Developer response

A 412 to a conditional write and a declared 404 are answers the caller asked for; counting them made healthy conditional-write workloads look like failing ones. Every other answer of 300 and above still counts.

## Quote

> A 412 to a conditional write and a 404 inside `Expect404ResponseScope` are answers the caller asked for. Counting them in `S3*RequestsErrors` and `DiskS3*RequestsErrors` made healthy conditional-write workloads look like failing ones.

## Guidance for auditors

Do not flag S3 error counters skipping declared 404/412 answers: only answers the caller explicitly declared as expected are excluded.
