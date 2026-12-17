---
id: "pr3112-upstream-draft-pr-ci-rule-undone"
pr: 3112
pr_title: "Antalya 26.11: Run full CI for draft PRs"
base: "antalya-26.11"
pr_state: "merged"
title: "Upstream draft-PR CI rule undone"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["ci"]
paths: []
settings: []
keywords: ["draft PR", "full CI", "upstream rule", "revert"]
applies_to: ["antalya-26.11"]
finding_source: "description"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/3112"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/3112"
decided_at: "2026-12-14"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #3112: Upstream draft-PR CI rule undone

## Finding

The fork undoes upstream's draft-PR rule (ClickHouse#130857) and runs full CI for draft PRs.

## Developer response

Altinity deliberately wants full CI on draft PRs, so the upstream commits are reverted.

## Quote

> Undo the upstream draft-PR rule (ClickHouse/ClickHouse#130857: a6dda15c515, cffd9b09746)

## Guidance for auditors

Do not flag that Altinity CI runs the full pipeline on draft PRs contrary to upstream; it is deliberate.
