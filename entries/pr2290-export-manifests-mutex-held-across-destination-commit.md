---
id: "pr2290-export-manifests-mutex-held-across-destination-commit"
pr: 2290
pr_title: "Plain merge tree partition exports"
base: "antalya-26.6"
pr_state: "merged"
title: "export_manifests_mutex held across destination commit"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition"]
paths: []
settings: []
keywords: ["export_manifests_mutex", "lock contention", "destination commit", "last part", "mutex held across I/O"]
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

# PR #2290: export_manifests_mutex held across destination commit

## Finding

Completion of the last part holds `export_manifests_mutex` while performing the destination commit, serializing other export work behind remote I/O.

## Developer response

Acknowledged, but locking and threading will not be optimized until an actual performance problem is observed.

## Quote

> This is true, but I would rather not optimize locking and threading until we face an actual performance issue.

## Guidance for auditors

Do not flag `export_manifests_mutex` being held across the destination commit as a defect unless there is a measured performance impact.
