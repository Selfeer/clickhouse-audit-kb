---
id: "pr2974-error-log-line-per-cancelled-multipart-part-task"
pr: 2974
pr_title: "CAS: pace part uploads and stop them on KILL QUERY"
base: "antalya-26.8"
pr_state: "merged"
title: "Error log line per cancelled multipart part task"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "description"
components: ["s3", "cas"]
paths: []
settings: []
keywords: ["TaskTracker", "safeWaitAll", "error log", "multipart", "KILL QUERY"]
applies_to: ["antalya-26.8"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2974"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2974"
decided_at: "2026-12-03"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2974: Error log line per cancelled multipart part task

## Finding

A stopped upload logs one `<Error>` line per cancelled multipart part task (19 to 26 lines for a 740 MB part).

## Developer response

The same lines appear upstream from `TaskTracker::safeWaitAll`; not changed here.

## Quote

> A stopped upload logs one `<Error>` line per cancelled multipart part task (`TaskTracker::safeWaitAll`, 19 to 26 lines for a 740 MB part). The same lines appear upstream; not changed here.

## Guidance for auditors

Do not flag noisy Error lines from cancelled multipart uploads after KILL QUERY; upstream logs the same.
