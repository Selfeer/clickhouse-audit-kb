---
id: "pr2555-failed-single-attempt-s3-object-creation-logged-at-debug-not"
pr: 2555
pr_title: "Never resend a CAS blob's object-creating S3 request"
base: "antalya-26.6-20261008"
pr_state: "merged"
title: "Failed single-attempt S3 object creation logged at Debug, not Error"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["cas", "s3"]
paths: ["src/IO/WriteBufferFromS3.cpp", "src/IO/S3/copyS3File.cpp"]
settings: []
keywords: ["single-attempt", "makeSinglepartUpload", "copyS3File", "log level", "Debug", "NO_SUCH_KEY"]
applies_to: ["antalya-26.6-20261008"]
finding_source: "commit"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2555/commits/95964caf9c4eea6306e85cb7aa800323df37fc84"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2555/commits/95964caf9c4eea6306e85cb7aa800323df37fc84"
decided_at: "2026-10-15"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2555: Failed single-attempt S3 object creation logged at Debug, not Error

## Finding

Failures of single-attempt object-creating S3 requests (single-part upload, multipart copy, abort after lost completion) are logged at `Debug`/`Information` instead of an error level.

## Developer response

The caller of a single-attempt creation request resolves the outcome and retries itself, so one failed attempt is not an operator error; the 404 of an abort after a lost completion is expected.

## Quote

> The caller of a single-attempt object-creating request resolves the outcome and retries, so one failed attempt is not an operator error

## Guidance for auditors

Do not flag the lowered log level of failed single-attempt S3 creation requests: the CAS caller resolves and retries them.
