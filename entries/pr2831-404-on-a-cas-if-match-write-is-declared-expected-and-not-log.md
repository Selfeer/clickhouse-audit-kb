---
id: "pr2831-404-on-a-cas-if-match-write-is-declared-expected-and-not-log"
pr: 2831
pr_title: "CAS improvements for antalya-26.8"
base: "antalya-26.8"
pr_state: "merged"
title: "404 on a CAS If-Match write is declared expected and not logged as Error"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["cas", "s3"]
paths: []
settings: []
keywords: ["If-Match", "404", "Expect404ResponseScope", "nativeConditionalPut", "finalizeConditionalWrite", "conditional write"]
applies_to: ["antalya-26.8"]
finding_source: "commit"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2831/commits/3c14e5546ea3d64475df054f6659f47876c2420d"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2831/commits/3c14e5546ea3d64475df054f6659f47876c2420d"
decided_at: "2026-11-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2831: 404 on a CAS If-Match write is declared expected and not logged as Error

## Finding

A 404 answer to a CAS `If-Match` conditional write is suppressed from Error-level logging, possibly hiding real failures.

## Developer response

The 404 happens when GC deletes the `.meta` marker between the writer's read and its write; `finalizeConditionalWrite` maps it to a lost precondition and the writer retries, so it is a normal outcome and the request is sent under `Expect404ResponseScope`.

## Quote

> A writer that replaces a blob's `.meta` marker with `If-Match` gets 404 when GC deletes the marker between the writer's read and its write. `finalizeConditionalWrite` maps that to a lost precondition and the writer starts over

## Guidance for auditors

Do not flag the `Expect404ResponseScope` around CAS `If-Match` writes as hiding errors: the 404 is a handled lost-precondition race.
