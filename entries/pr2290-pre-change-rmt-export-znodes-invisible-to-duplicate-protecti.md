---
id: "pr2290-pre-change-rmt-export-znodes-invisible-to-duplicate-protecti"
pr: 2290
pr_title: "Plain merge tree partition exports"
base: "antalya-26.6"
pr_state: "merged"
title: "Pre-change RMT export znodes invisible to duplicate protection"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "replication", "keeper"]
paths: []
settings: []
keywords: ["export partition", "znode", "duplicate protection", "upgrade", "backward compatibility", "experimental"]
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

# PR #2290: Pre-change RMT export znodes invisible to duplicate protection

## Finding

Export znodes created for ReplicatedMergeTree partition exports before this change use the old layout, so the new duplicate-export protection does not see them and the same partition can be exported again after upgrade.

## Developer response

Acknowledged as true, but partition export is still experimental, so a breaking change is preferred over adding a conversion layer for old znodes.

## Quote

> True, but the feature is still marked as experimental. Adding a conversion layer adds complexity, I think it is better to make this a breaking change.

## Guidance for auditors

Do not flag missing compatibility with pre-upgrade export partition znodes: the experimental feature intentionally takes a breaking change instead of a conversion layer.
