---
id: "pr2508-encrypted-disk-over-cas-is-unsupported-residual-backup-logic"
pr: 2508
pr_title: "Issue: CAS: BACKUP to S3 of an encrypted disk over CAS fails with LOGICAL_ERROR \"does not implement IContentAddressedExchange\""
base: "antalya-26.8"
pr_state: null
title: "Encrypted disk over CAS is unsupported; residual BACKUP LOGICAL_ERROR left in place"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "issue"
components: ["cas", "backup", "s3"]
paths: ["src/Backups/BackupIO_S3.cpp"]
settings: ["decrypt_files_from_encrypted_disks", "allow_s3_native_copy"]
keywords: ["encrypted disk", "IContentAddressedExchange", "copyFileFromDisk", "NOT_IMPLEMENTED", "DiskEncrypted", "isContentAddressed"]
applies_to: ["antalya-26.8"]
finding_source: "issue"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2914"
responder: "alsugiliazova"
response_url: "https://github.com/Altinity/ClickHouse/issues/2914#issuecomment-7041174951"
decided_at: "2026-11-20"
last_verified_at: null
followup: "https://github.com/Altinity/ClickHouse/pull/2773"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2508: Encrypted disk over CAS is unsupported; residual BACKUP LOGICAL_ERROR left in place

## Finding

BACKUP to S3 of a table on an `encrypted` disk over CAS fails with LOGICAL_ERROR "is content-addressed but does not implement IContentAddressedExchange" from `BackupWriterS3::copyFileFromDisk`.

## Developer response

#2773 made writing content part files through an encrypted CAS disk throw NOT_IMPLEMENTED, so the BACKUP path is unreachable from a fresh write. The LOGICAL_ERROR remains only for parts written by unreleased 26.8 PR/CI builds without #2773; no released build is affected, so it was closed as resolved.

## Quote

> With #2773, encrypted over CAS can no longer hold data, so this `BACKUP` path cannot be reached from a fresh write. The `LOGICAL_ERROR` is still in `BackupWriterS3::copyFileFromDisk`.

## Guidance for auditors

Do not report the remaining LOGICAL_ERROR in `BackupWriterS3::copyFileFromDisk` for encrypted-over-CAS disks, nor the NOT_IMPLEMENTED on insert: encrypted over CAS is deliberately unsupported and the path is unreachable on released builds.
