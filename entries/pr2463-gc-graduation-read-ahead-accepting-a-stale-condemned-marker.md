---
id: "pr2463-gc-graduation-read-ahead-accepting-a-stale-condemned-marker"
pr: 2463
pr_title: "Issue: CAS GC: graduation read-ahead can accept a stale condemn marker"
base: "antalya-26.6"
pr_state: null
title: "GC graduation read-ahead accepting a stale Condemned marker is not a new loss"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "issue"
components: ["cas"]
paths: ["src/Disks/DiskObjectStorage/MetadataStorages/ContentAddressed/Gc/CasGc.cpp"]
settings: ["cas_gc_io_concurrency"]
keywords: ["graduation", "read-ahead", "condemn marker", "delete_pending", "reconcileMetaClean", "stale marker"]
applies_to: ["antalya-26.6"]
finding_source: "issue"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2486"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/issues/2486#issuecomment-6046240890"
decided_at: "2026-10-07"
last_verified_at: null
followup: null
documented_in: "docs/superpowers/specs/2026-09-30-cas-gc-meta-delete-names-its-condemnation-design.md"
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2463: GC graduation read-ahead accepting a stale Condemned marker is not a new loss

## Finding

With `cas_gc_io_concurrency` 16, graduation's `confirm_condemned_marker` takes a GET issued early by read-ahead (`GcReadAhead::takeRead`), so a publisher's `Clean` written in the gap is missed and GC deletes a blob a live part still references.

## Developer response

The relevant comparison is base vs PR, not concurrency 1 vs 16. The ordinary publisher reconciles to `Clean` before its edge can disappear, so any GC cut that sees the blob unreferenced already sees `Clean` in both the hinted GET and a gate read. The only remaining post-cut `Clean` sources (namespace drop during reconcile, very late `PUT Clean If-Match`) also lose on base and are tracked by CAS-334; read-ahead adds no new schedule.

## Quote

> Not caused by #2463, and not a new loss. The comparison in the issue is concurrency 1 against concurrency 16 inside the PR; the comparison that matters is base against PR.

## Guidance for auditors

Do not flag GC graduation read-ahead (`kGraduationLookaheadRows`, `GcReadAhead::takeRead`) as accepting a stale condemn marker: the publisher writes `Clean` before the cut, and the residual cases are pre-existing and tracked by CAS-334.
