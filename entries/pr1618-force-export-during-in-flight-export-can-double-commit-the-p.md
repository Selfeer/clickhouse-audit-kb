---
id: "pr1618-force-export-during-in-flight-export-can-double-commit-the-p"
pr: 1618
pr_title: "Export partition to apache iceberg"
base: "antalya-26.1"
pr_state: "merged"
title: "force_export during in-flight export can double-commit the partition"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "iceberg"]
paths: []
settings: []
keywords: ["force_export", "double commit", "in-flight export", "duplicate data"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "vzakaznikov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4269318321"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4269627054"
decided_at: "2026-04-17"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1618: force_export during in-flight export can double-commit the partition

## Finding

Issuing a forced export while a previous export of the same partition is still in flight can commit the partition twice to the Iceberg destination.

## Developer response

Force is an explicit user override; by using it the user accepts the consequences, and the corner case should only be documented.

## Quote

> this might be true, but the user is acknowledging to force an operation. The best we can do is to document such corner case

## Guidance for auditors

Do not flag double commits caused by `force_export` over an in-flight export; forcing is an explicit user decision.
