---
id: "pr2440-single-flight-follower-can-return-a-stale-manifest-view-afte"
pr: 2440
pr_title: "CAS: answer directory probes inside a part from the part manifest, no LIST per part file"
base: "antalya-26.6"
pr_state: "merged"
title: "Single-flight follower can return a stale manifest view after repoint"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["cas", "cache"]
paths: ["src/Disks/DiskObjectStorage/MetadataStorages/ContentAddressed/ContentAddressedMetadataStorage.cpp", "src/Disks/DiskObjectStorage/MetadataStorages/ContentAddressed/Parts/PartFolderAccess.cpp"]
settings: []
keywords: ["single-flight", "CachedForLoad", "ForceFresh", "manifest id", "repoint", "stale view", "existsDirectory"]
applies_to: ["antalya-26.6"]
finding_source: "ai-audit"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2440#issuecomment-5867885153"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2440#issuecomment-5907110482"
decided_at: "2026-09-30"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2440: Single-flight follower can return a stale manifest view after repoint

## Finding

In `CachedPartFolderAccess::buildView`, a follower joining an in-flight cold `CachedForLoad` build keyed only by `PartRefKey` returns the leader's view without comparing its manifest id, so a probe started after a ref repoint can observe the previous manifest in `existsDirectory`/`listDirectory`.

## Developer response

The single-flight path predates this PR (added with the Parts layer) and is untouched here; `CachedForLoad` is documented as stale-tolerant while freshness-sensitive reads use `ForceFresh`, the next access rebuilds on id mismatch, and the follower check is tracked separately.

## Quote

> It is not introduced by this PR, so I am not changing it here

## Guidance for auditors

Do not attribute the CAS `CachedForLoad` single-flight stale-view race to PRs that only add `getView(..., CachedForLoad)` call sites: it is pre-existing, stale-tolerant by contract, and tracked separately.
