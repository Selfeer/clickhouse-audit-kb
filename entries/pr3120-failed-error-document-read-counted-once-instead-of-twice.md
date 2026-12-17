---
id: "pr3120-failed-error-document-read-counted-once-instead-of-twice"
pr: 3120
pr_title: "Do not count declared S3 404 and 412 answers as errors"
base: "antalya-26.8"
pr_state: "merged"
title: "Failed error-document read counted once instead of twice"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["s3", "cas"]
paths: []
settings: []
keywords: ["S3_ERROR", "404", "412", "error counters", "Expect404ResponseScope"]
applies_to: ["antalya-26.8"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/3120"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/3120"
decided_at: "2026-12-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #3120: Failed error-document read counted once instead of twice

## Finding

For callers that declare nothing, an attempt whose error document read fails with a network error or timeout is now counted once, whereas the base counted it twice.

## Developer response

This is the one intended behavior difference; declared 404/412 answers are silent while undeclared callers count as before.

## Quote

> One intended difference for callers that declare nothing: when reading the error document of a failed attempt fails with a network error or a timeout, the attempt counts once. The base counted it twice.

## Guidance for auditors

Do not flag the changed S3 error count for failed error-document reads, or silent declared 404/412 answers; both are intended.
