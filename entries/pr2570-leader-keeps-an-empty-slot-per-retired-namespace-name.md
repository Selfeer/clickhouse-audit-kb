---
id: "pr2570-leader-keeps-an-empty-slot-per-retired-namespace-name"
pr: 2570
pr_title: "CAS: refuse to republish a namespace life retired during a cold admission"
base: "antalya-26.6"
pr_state: "closed"
title: "Leader keeps an empty slot per retired namespace name"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["cas"]
paths: []
settings: []
keywords: ["ref_name_slots", "retired name", "empty slot", "memory growth", "cold admission", "retirement record"]
applies_to: ["antalya-26.6"]
finding_source: "ai-audit"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2570#issuecomment-6363072159"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2570#issuecomment-6624226727"
decided_at: "2026-11-04"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2570: Leader keeps an empty slot per retired namespace name

## Finding

Low finding: after a namespace life is retired, the GC leader keeps an empty `ref_name_slots` entry per retired name so the retirement count survives, which grows without bound.

## Developer response

The small per-name record is needed to remember retirements; every server now keeps one small record per dropped and evicted name, and bounding it is tracked as a follow-up.

## Quote

> Not changed here; with Medium 2 every server keeps one small record per name it dropped and evicted. Tracked as a follow-up.

## Guidance for auditors

Do not report the per-retired-name slot record in CAS ref_name_slots as a new leak; it is an intentional retirement marker with a tracked follow-up.
