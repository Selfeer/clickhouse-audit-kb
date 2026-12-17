---
id: "pr2567-shutdown-race-skips-decommission-farewell"
pr: 2567
pr_title: "CAS: decommission keeps a member's control objects; owner life and epoch nonce"
base: "antalya-26.6"
pr_state: "merged"
title: "Shutdown race skips decommission farewell"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "description"
components: ["cas"]
paths: []
settings: []
keywords: ["decommission", "farewell", "shutdown race", "member_retired", "renewal"]
applies_to: ["antalya-26.6"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2567"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2567"
decided_at: "2026-11-04"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2567: Shutdown race skips decommission farewell

## Finding

A stop that lands after a renewal write was sent ends the renewer and skips the farewell, so decommission reports `member_retired = 0`.

## Developer response

The race is fail-safe: decommission asks for a rerun that waits for GC to fence the slot; shutdown waiting for in-flight renewal is a follow-up.

## Quote

> **Known shutdown race, not fixed here.** ... This is fail-safe ... Follow-up: shutdown waits for an in-flight renewal.

## Guidance for auditors

Do not report the CAS decommission farewell shutdown race as a new bug; it is known, fail-safe and has a follow-up.
