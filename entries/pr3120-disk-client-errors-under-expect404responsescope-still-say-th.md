---
id: "pr3120-disk-client-errors-under-expect404responsescope-still-say-th"
pr: 3120
pr_title: "Do not count declared S3 404 and 412 answers as errors"
base: "antalya-26.8"
pr_state: "merged"
title: "Disk client errors under Expect404ResponseScope still say \"This error is expected\""
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["s3"]
paths: []
settings: []
keywords: ["Expect404ResponseScope", "This error is expected for S3 disk", "error message", "loadChecksums", "getObjectInfo"]
applies_to: ["antalya-26.8"]
finding_source: "commit"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/3120/commits/4a34edcb41ae61e7707ccd64d47a8830d5df89cc"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/3120/commits/4a34edcb41ae61e7707ccd64d47a8830d5df89cc"
decided_at: "2026-12-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #3120: Disk client errors under Expect404ResponseScope still say "This error is expected"

## Finding

Inside `Expect404ResponseScope` a disk client error such as a 500 or a missing bucket is still labeled "This error is expected for S3 disk.", which is misleading.

## Developer response

An earlier commit narrowed the wording, but it was restored to the base-branch behavior for callers (`loadChecksums`, `getObjectInfo`, archive reads) that open the scope without declaring expected answers, so they keep the base text.

## Quote

> A disk client error under `Expect404ResponseScope` says "This error is expected for S3 disk." again, as on the base branch, also for a 500 or a missing bucket.

## Guidance for auditors

Do not flag the "This error is expected for S3 disk." message on non-404 errors under `Expect404ResponseScope`: the base-branch wording was kept deliberately for callers that declare nothing.
