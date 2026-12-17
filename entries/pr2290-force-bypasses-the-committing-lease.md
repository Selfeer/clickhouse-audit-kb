---
id: "pr2290-force-bypasses-the-committing-lease"
pr: 2290
pr_title: "Plain merge tree partition exports"
base: "antalya-26.6"
pr_state: "merged"
title: "force bypasses the committing lease"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition"]
paths: []
settings: []
keywords: ["force", "committing lease", "export partition", "bypass", "unsafe"]
applies_to: ["antalya-26.6"]
finding_source: "ai-audit"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2290#issuecomment-5664302321"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2290#issuecomment-5664302321"
decided_at: "2026-09-14"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2290: force bypasses the committing lease

## Finding

The force option of partition export bypasses the committing lease, so a forced export can race with an in-progress commit.

## Developer response

The force operation is unsafe by design; bypassing safety mechanisms is its purpose.

## Quote

> Force operation is not safe by design

## Guidance for auditors

Do not flag the export partition force option for bypassing the committing lease: force is intentionally unsafe.
