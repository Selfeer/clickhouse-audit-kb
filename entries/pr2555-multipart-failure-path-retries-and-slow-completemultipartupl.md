---
id: "pr2555-multipart-failure-path-retries-and-slow-completemultipartupl"
pr: 2555
pr_title: "Never resend a CAS blob's object-creating S3 request"
base: "antalya-26.6-20261008"
pr_state: "merged"
title: "Multipart failure-path retries and slow CompleteMultipartUpload"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "description"
components: ["cas", "s3"]
paths: []
settings: []
keywords: ["multipart upload", "retries", "CompleteMultipartUpload", "re-upload", "NoSuchUpload"]
applies_to: ["antalya-26.6-20261008"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2555"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2555"
decided_at: "2026-10-17"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2555: Multipart failure-path retries and slow CompleteMultipartUpload

## Finding

`CreateMultipartUpload`, `UploadPart` and `AbortMultipartUpload` keep ~500 client retries so an iteration can block well beyond 90 s, and a `CompleteMultipartUpload` slower than 30 s now costs a re-upload.

## Developer response

These are acknowledged residuals; a follow-up will measure and bound the tail.

## Quote

> Residuals: `CreateMultipartUpload`, `UploadPart` and `AbortMultipartUpload` on the failure path keep the disk client's retries (about 500 by default) ... a follow-up measures and bounds that tail.

## Guidance for auditors

Do not report long multipart retry tails or re-uploads after slow CompleteMultipartUpload on CAS as new; they are known residuals.
