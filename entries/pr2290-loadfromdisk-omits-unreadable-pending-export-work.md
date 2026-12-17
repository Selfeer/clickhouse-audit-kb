---
id: "pr2290-loadfromdisk-omits-unreadable-pending-export-work"
pr: 2290
pr_title: "Plain merge tree partition exports"
base: "antalya-26.6"
pr_state: "merged"
title: "loadFromDisk omits unreadable PENDING export work"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "merge-tree"]
paths: []
settings: []
keywords: ["loadFromDisk", "PENDING", "unreadable", "export state", "skip", "corrupt file"]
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

# PR #2290: loadFromDisk omits unreadable PENDING export work

## Finding

When loading plain MergeTree partition export state from disk, entries that cannot be read are skipped (only logged), so PENDING exports silently disappear.

## Developer response

If the persisted state cannot be read there is nothing meaningful to do besides logging it; skipping is the only sane handling.

## Quote

> Honestly, I think that's the only sane way of handling this. If we can't read it, what can we do about it aside from logging?

## Guidance for auditors

Do not flag `loadFromDisk` skipping unreadable PENDING export entries with a log message: this is the intended handling.
