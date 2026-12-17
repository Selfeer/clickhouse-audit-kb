---
id: "pr2831-cas-gc-drops-outcome-audit-rows-above-a-per-shard-size-estim"
pr: 2831
pr_title: "CAS improvements for antalya-26.8"
base: "antalya-26.8"
pr_state: "merged"
title: "CAS GC drops outcome audit rows above a per-shard size estimate"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["cas"]
paths: []
settings: []
keywords: ["CAS GC", "outcome log", "outcome_rows_dropped", "256 MiB", "decoder cap", "pending_deletes"]
applies_to: ["antalya-26.8"]
finding_source: "commit"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2831/commits/9ece501b97e9fbc1b214eb88a4074d982e6bce81"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2831/commits/9ece501b97e9fbc1b214eb88a4074d982e6bce81"
decided_at: "2026-11-13"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2831: CAS GC drops outcome audit rows above a per-shard size estimate

## Finding

The CAS GC round outcome log can lose rows: rows are dropped once a shard's estimated log size reaches 128 MiB, so the audit trail is incomplete.

## Developer response

With an entry budget of 0 one shard could write an outcome object past the 256 MiB decoder cap. Dropping audit rows past a conservative 128 MiB estimate keeps the object decodable; deletes are unaffected, a warning and `outcome_rows_dropped` report the loss, and `RoundReport` counters stay accurate.

## Quote

> A row is dropped once a conservative estimate of the shard's log (192 bytes plus 6 per token character, per row) reaches 128 MiB in a round. Deletes are unaffected, a warning names the shard and the dropped count

## Guidance for auditors

Do not flag dropped CAS GC outcome rows as data loss: the cap keeps the outcome object under the 256 MiB decoder limit and the drop is reported in `outcome_rows_dropped`.
