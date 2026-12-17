---
id: "pr2917-no-repair-for-corrupt-cas-gc-state-once-gc-has-run"
pr: 2917
pr_title: "CAS: replace blob markers with deletion intents (format generation 4)"
base: "antalya-26.8"
pr_state: "merged"
title: "No repair for corrupt CAS GC state once GC has run"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "description"
components: ["cas"]
paths: []
settings: []
keywords: ["GC REBUILD", "cas-gc-rebuild", "corrupt GC state", "lease", "another GC leader"]
applies_to: ["antalya-26.8"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2917"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2917"
decided_at: "2026-11-23"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2917: No repair for corrupt CAS GC state once GC has run

## Finding

`SYSTEM CAS GC REBUILD` and `clickhouse-disks cas-gc-rebuild` refuse with `another GC leader holds the lease` on a pool where GC has run, so a corrupt GC state cannot be repaired.

## Developer response

The limitation predates the change; GC stops reclaiming but stored data is unaffected, and the fix is a follow-up.

## Quote

> **No repair for a corrupt GC state on a pool where GC has run.** ... this is older than the change and is shown by a test here. GC then stops reclaiming on that pool; stored data is not affected. The fix is a follow-up.

## Guidance for auditors

Do not report CAS GC REBUILD refusing on a pool where GC has run as new; it is a pre-existing known gap with a follow-up.
