---
id: "pr2422-empty-pool-gc-round-costing-hundreds-of-operations-was-a-cou"
pr: 2422
pr_title: "Issue: CAS: an explicit GC round on an empty pool still issues hundreds of object-store operations"
base: "antalya-26.6"
pr_state: null
title: "Empty-pool GC round costing hundreds of operations was a counting error"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "issue"
components: ["cas"]
paths: []
settings: []
keywords: ["SYSTEM CAS GC RUN", "empty pool", "object-store operations", "CASRequestAttempt", "profile events", "GC cost"]
applies_to: ["antalya-26.6"]
finding_source: "issue"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2422"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/issues/2422#issuecomment-5812012061"
decided_at: "2026-09-24"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2422: Empty-pool GC round costing hundreds of operations was a counting error

## Finding

`SYSTEM CAS GC RUN` on a pool that `cas-fsck` reports clean issued 349 CAS operations in one round, while an empty pool should be a cheap no-op.

## Developer response

The check summed every `CAS*` profile event, double-counting physical requests (`CASRequestAttempt`) with typed counters. A truly empty pool costs 14 HTTP calls per round (GC lease plus change check). The spike was the exact-token deletes of 24 objects still in the deletion pipeline, seen from both replicas; fsck reported `pending_gc=0` one round early. Some baseline operations are inherent.

## Quote

> Some amount of operations are needed to take the GC lease, to list if there were any changes since last run etc.

## Guidance for auditors

Do not measure CAS GC cost by summing all `CAS*` profile events: count physical S3 calls (`S3GetObject`, `S3PutObject`, ...), and expect about 14 calls per idle round for the lease and change check.
