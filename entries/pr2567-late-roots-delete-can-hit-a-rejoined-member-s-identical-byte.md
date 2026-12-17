---
id: "pr2567-late-roots-delete-can-hit-a-rejoined-member-s-identical-byte"
pr: 2567
pr_title: "CAS: decommission keeps a member's control objects; owner life and epoch nonce"
base: "antalya-26.6"
pr_state: "merged"
title: "Late roots delete can hit a rejoined member's identical bytes"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["cas"]
paths: []
settings: []
keywords: ["decommission", "roots delete", "rejoin", "late delete", "epoch", "frozen format"]
applies_to: ["antalya-26.6"]
finding_source: "ai-audit"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2567#issuecomment-6362597801"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2567#issuecomment-6618553652"
decided_at: "2026-11-03"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2567: Late roots delete can hit a rejoined member's identical bytes

## Finding

Low finding: a delayed delete of a decommissioned member's roots object can land after the member has rejoined and rewritten identical bytes, deleting the rejoined member's roots.

## Developer response

Fixing it requires scoping roots keys by epoch, which changes the frozen on-store format, or a separate design for refusing late deletes; tracked as a follow-up.

## Quote

> Not in this PR. Scoping the roots keys by epoch changes the format, which is frozen; refusing a late delete needs its own design. Tracked as a follow-up.

## Guidance for auditors

Do not re-raise the late roots delete hitting a rejoined CAS member as a new defect in decommission PRs; it is a known follow-up blocked by the frozen format.
