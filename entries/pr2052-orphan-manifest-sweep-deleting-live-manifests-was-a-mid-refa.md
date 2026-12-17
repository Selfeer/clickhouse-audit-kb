---
id: "pr2052-orphan-manifest-sweep-deleting-live-manifests-was-a-mid-refa"
pr: 2052
pr_title: "Issue: CAS: orphan-manifest sweep deletes live part manifests -> fsck reports dangling=2 after basic CAS replication smoke"
base: "antalya-26.6"
pr_state: null
title: "Orphan-manifest sweep deleting live manifests was a mid-refactor transient"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "issue"
components: ["cas"]
paths: ["src/Disks/DiskObjectStorage/MetadataStorages/ContentAddressed/Gc/CasOrphanManifestSweep.cpp"]
settings: []
keywords: ["orphan-manifest sweep", "dangling", "fsck", "manifest_delete", "ref snapshot log", "eligible unowned"]
applies_to: ["antalya-26.6"]
finding_source: "issue"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2052"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/issues/2052#issuecomment-5004257885"
decided_at: "2026-07-17"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2052: Orphan-manifest sweep deleting live manifests was a mid-refactor transient

## Finding

The CAS orphan-manifest sweep (`CasOrphanManifestSweep.cpp`) classifies freshly committed part manifests as eligible+unowned and exact-token-deletes them, so `fsck` reports `dangling=2` after a basic two-replica smoke test.

## Developer response

The build was taken mid-cutover to the ref snapshot+log layout, before GC/sweep ref intake was switched to read published refs from the new layout. On the branch head the same smoke and a 20-minute soak report `dangling=0`, so there is nothing to fix for this report.

## Quote

> So: nothing to fix on head for this specific report — it was a transient during the ref-log migration.

## Guidance for auditors

Do not re-raise orphan-manifest sweep deleting live manifests based on builds from the ref snapshot+log cutover window: GC ref intake on the new layout fixed it.
