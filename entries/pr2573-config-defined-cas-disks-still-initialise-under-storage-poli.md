---
id: "pr2573-config-defined-cas-disks-still-initialise-under-storage-poli"
pr: 2573
pr_title: "Create custom disks outside storage_policies_mutex"
base: "antalya-26.6"
pr_state: "merged"
title: "Config-defined CAS disks still initialise under storage_policies_mutex"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["cas", "settings"]
paths: []
settings: []
keywords: ["storage_policies_mutex", "custom disk", "config-defined disk", "stale mount", "startup lock"]
applies_to: ["antalya-26.6"]
finding_source: "ai-audit"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2573#issuecomment-6363142539"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2573#issuecomment-6624227849"
decided_at: "2026-11-04"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2573: Config-defined CAS disks still initialise under storage_policies_mutex

## Finding

Medium finding: only custom disks created by `disk(...)` are moved out of `storage_policies_mutex`; config-defined CAS disks still mount under the lock, so a stale mount still blocks disk lookups during startup.

## Developer response

The PR intentionally covers only custom disks created by `disk(...)`; the description and changelog were narrowed to say so, and config-defined disks are not part of this change.

## Quote

> Not changed in code; the PR now claims only what it does. The description and the changelog entry say the change covers custom disks created by `disk(...)`

## Guidance for auditors

Do not flag config-defined CAS disks initialising under `storage_policies_mutex` against this change; it only targets custom `disk(...)` disks.
