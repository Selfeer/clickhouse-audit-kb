---
id: "pr2290-persist-then-apply-kills-a-completed-export-when-the-local-w"
pr: 2290
pr_title: "Plain merge tree partition exports"
base: "antalya-26.6"
pr_state: "merged"
title: "Persist-then-apply kills a completed export when the local write fails"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "merge-tree"]
paths: []
settings: []
keywords: ["persist-then-apply", "split brain", "local write failure", "completed export killed", "state persistence"]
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

# PR #2290: Persist-then-apply kills a completed export when the local write fails

## Finding

With persist-then-apply, if persisting the success state to local disk throws after the destination commit succeeded, the in-memory success is dropped and an already completed export is killed.

## Developer response

This is an inherent split-brain case between destination and local state with no real fix, and the window is very narrow.

## Quote

> The first one is about killing an already completed export because the write to disk has ffailed. It doesn't really have a fix afaict, it is a split brain issue. The case is very narrow.

## Guidance for auditors

Do not flag a failed local state write after a successful destination commit marking the export as failed: it is an accepted narrow split-brain case.
