---
id: "pr2508-a-cas-disk-cannot-be-a-backup-destination"
pr: 2508
pr_title: "Antalya 26.8 BACKUP of CAS tables to S3 on the same endpoint"
base: "antalya-26.8"
pr_state: "merged"
title: "A CAS disk cannot be a backup destination"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["backup", "s3", "cas"]
paths: []
settings: []
keywords: ["CAS", "BACKUP", "backup destination", "copyS3FileRange", "UploadPartCopy", "same endpoint"]
applies_to: ["antalya-26.8"]
finding_source: "commit"
auditor: "k-morozov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2508/commits/a845af9d496b7fe70b253ccba5b6b80b6bb9e7ff"
responder: "k-morozov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2508/commits/a845af9d496b7fe70b253ccba5b6b80b6bb9e7ff"
decided_at: "2026-10-27"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2508: A CAS disk cannot be a backup destination

## Finding

BACKUP of CAS tables does not support a CAS disk as the backup destination, and the server-side copy inside S3 is used only when the endpoint matches.

## Developer response

The docs state these as intended limits: only the endpoint must match for an in-S3 ranged copy (another bucket is fine), a blob that cannot be copied inside S3 is read as a payload range by the `copyS3FileRange` fallback, and a CAS disk is not a supported backup destination.

## Quote

> Also say that only the endpoint has to match for the copy inside `S3` (the backup can be in another bucket), and that a `CAS` disk cannot be a backup destination.

## Guidance for auditors

Do not report that BACKUP to a CAS disk is unsupported or that in-S3 copy requires the same endpoint: both are documented limits of CAS backups.
