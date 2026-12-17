---
id: "pr2508-encrypted-disk-over-cas-takes-whole-object-native-copy-on-ba"
pr: 2508
pr_title: "Antalya 26.8 BACKUP of CAS tables to S3 on the same endpoint"
base: "antalya-26.8"
pr_state: "merged"
title: "Encrypted disk over CAS takes whole-object native copy on BACKUP"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["cas", "backup", "s3"]
paths: ["src/Backups/BackupIO_S3.cpp", "src/Disks/IDisk.h", "src/Disks/DiskEncrypted.h"]
settings: ["decrypt_files_from_encrypted_disks"]
keywords: ["DiskEncrypted", "isContentAddressed", "CopyObject", "CAS envelope", "native copy", "encrypted over CAS"]
applies_to: ["antalya-26.8"]
finding_source: "ai-audit"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2508#issuecomment-6606169268"
responder: "k-morozov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2508#issuecomment-6629527936"
decided_at: "2026-11-04"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2508: Encrypted disk over CAS takes whole-object native copy on BACKUP

## Finding

`DiskEncrypted` does not forward `isContentAddressed()`, so an encrypted disk over a CAS disk passes the native-copy guards and BACKUP to a same-endpoint `S3(...)` uses whole-object `CopyObject`, storing the CAS envelope; on 26.8 inserts into encrypted-over-CAS succeed, making this reachable.

## Developer response

Encrypted-over-CAS was never supposed to work; inserts started succeeding only because fake transactions were dropped, which is unrelated to this PR.

## Quote

> This issue isn't caused by the PR. It's because inserts into CAS + encrypt started working, which is a scenario that wasn't supposed to work. It's related to dropping fake transactions.

## Guidance for auditors

Do not attribute encrypted-over-CAS BACKUP native-copy problems to the CAS backup PR: encrypted disks over CAS are unsupported, and inserts working there is a separate regression from dropping fake transactions.
