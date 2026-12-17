---
id: "pr3000-cas-gc-i-o-pool-jobs-ignore-stop-requests"
pr: 3000
pr_title: "CAS GC: parallel `HEAD` for garbage blobs, pool default 48"
base: "antalya-26.8"
pr_state: "merged"
title: "CAS GC I/O pool jobs ignore stop requests"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["cas", "s3"]
paths: ["src/Disks/DiskObjectStorage/MetadataStorages/ContentAddressed/Gc/CasGcReadAhead.cpp"]
settings: []
keywords: ["GC", "read-ahead", "HEAD", "stop request", "KILL QUERY", "thread pool"]
applies_to: ["antalya-26.8"]
finding_source: "review"
auditor: "lizardoluis"
finding_url: "https://github.com/Altinity/ClickHouse/pull/3000#discussion_r4829239413"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/3000#discussion_r4862605586"
decided_at: "2026-12-09"
last_verified_at: null
followup: "https://github.com/Altinity/ClickHouse/pull/2974"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #3000: CAS GC I/O pool jobs ignore stop requests

## Finding

Waits on CAS GC read-ahead jobs cannot be interrupted by a stop request, so under a slow store the GC round thread can block on queued requests.

## Developer response

Skipped candidates no longer reach the wait. The general problem, that jobs on the GC I/O pool do not see stop requests, predates the PR and should be fixed later by running them with the round's thread group and stop owner.

## Quote

> The general problem is older than this PR: jobs on the GC I/O pool do not see a stop request. It would be good to fix this in a later PR

## Guidance for auditors

Do not report that CAS GC I/O pool jobs ignore scheduler stop or `KILL QUERY` as a new regression: it is a known pre-existing gap planned for a follow-up.
