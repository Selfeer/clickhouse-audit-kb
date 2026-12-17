---
id: "pr1402-drop-table-hangs-while-export-part-is-stuck-in-s3-retries"
pr: 1402
pr_title: "Issue: EXPORT PART background tasks block executor indefinitely when S3 destination is unreachable"
base: "antalya-26.1"
pr_state: null
title: "DROP TABLE hangs while EXPORT PART is stuck in S3 retries"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "issue"
components: ["export-part", "s3"]
paths: []
settings: ["s3_retry_attempts"]
keywords: ["DROP TABLE hang", "EXPORT PART", "isCancelled", "AWS retries", "S3 outage", "cancellation"]
applies_to: ["antalya-26.1"]
finding_source: "issue"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/issues/1559"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/issues/1559#issuecomment-4097759425"
decided_at: "2026-03-20"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1402: DROP TABLE hangs while EXPORT PART is stuck in S3 retries

## Finding

`DROP TABLE` on the source table hangs while EXPORT PART tasks are retrying against an unreachable S3 destination.

## Developer response

Cancellation is set-and-check: the pipeline checks `isCancelled` between iterations, but during an outage it is stuck in AWS SDK retries and never reaches the check. With S3 available, DROP cancels immediately. Mitigation is lowering `s3_retry_attempts` at table creation, since table settings are fixed by design, or exporting to a table function.

## Quote

> What happens when MinIO is out is that the pipeline gets stuck in a loop deep inside the AWS stack doing retries, it never gives the pipeline a chance to check the `isCancelled` flag.

## Guidance for auditors

Do not report DROP TABLE blocking behind EXPORT PART during an S3 outage as a new defect: cancellation cannot interrupt AWS SDK retries, and the accepted mitigation is `s3_retry_attempts` or the table-function export.
