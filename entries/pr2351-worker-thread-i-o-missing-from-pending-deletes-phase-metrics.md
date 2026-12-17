---
id: "pr2351-worker-thread-i-o-missing-from-pending-deletes-phase-metrics"
pr: 2351
pr_title: "CAS: parallel delete blobs"
base: "antalya-26.6"
pr_state: "merged"
title: "Worker-thread I/O missing from pending_deletes phase metrics"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["cas", "system-tables"]
paths: ["src/Disks/DiskObjectStorage/MetadataStorages/ContentAddressed/Gc/CasGc.cpp"]
settings: ["cas_gc_redelete_concurrency"]
keywords: ["GcPhaseTimer", "ProfileEvents", "cas_gc_log", "pending_deletes", "worker threads", "metrics"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2351#discussion_r3988763920"
responder: "k-morozov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2351#discussion_r3988848149"
decided_at: "2026-09-11"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2351: Worker-thread I/O missing from pending_deletes phase metrics

## Finding

With parallel re-delete, blob HEAD and conditional DELETE run on pool threads while `GcPhaseTimer` snapshots only the round thread's ProfileEvents, so the `pending_deletes` row in `system.cas_gc_log` omits request and retry counters.

## Developer response

It only regresses when the feature is enabled, is a known limitation shared with read-ahead, and will be fixed for both places in a separate PR.

## Quote

> This is a regression only when the feature is enabled. It is a known limitation that read-ahead also has, and it will be fixed in a separate PR for both places at once.

## Guidance for auditors

Do not re-raise missing worker-thread ProfileEvents in `system.cas_gc_log` phase rows for parallel GC I/O as new: it is a known limitation shared with read-ahead, deferred to a separate fix.
