---
id: "pr1402-export-part-long-retries-executor-rejection-and-no-part-expo"
pr: 1402
pr_title: "Issue: EXPORT PART background tasks block executor indefinitely when S3 destination is unreachable"
base: "antalya-26.1"
pr_state: null
title: "EXPORT PART long retries, executor rejection and no part-export cancel"
verdict: "expected"
status: "active"
agreed: true
source_kind: "issue"
components: ["export-part", "s3"]
paths: []
settings: ["s3_retry_attempts"]
keywords: ["EXPORT PART", "S3 unreachable", "retries", "background executor", "cancel export", "s3_retry_attempts"]
applies_to: ["antalya-26.1"]
finding_source: "issue"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/issues/1559"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/issues/1559#issuecomment-4092927093"
decided_at: "2026-03-19"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1402: EXPORT PART long retries, executor rejection and no part-export cancel

## Finding

When the S3 destination is unreachable, EXPORT PART background tasks retry for about 50 minutes each and occupy all executor slots, further exports are hard-rejected, and part exports cannot be cancelled.

## Developer response

The retry count is governed by `s3_retry_attempts` and can be tuned; hard rejection when the executor is full is expected; cancelling a part export is not implemented yet (only partition export). Table settings are honored for the table's lifetime by design, so retries must be set at table creation or via the export-to-table-function path.

## Quote

> 1. Starting with the most obvious: the 500 retries. This is controlled by `s3_retry_attempts` - if you don't like it, tweak it.
> 2. Regarding canceling a part export - it is not implemented for now, only export partition.

## Guidance for auditors

Do not report long EXPORT PART retries during an S3 outage, executor-full rejection, or missing part-export cancellation as bugs: retries follow the destination table's `s3_retry_attempts`, and cancel exists only for export partition.
