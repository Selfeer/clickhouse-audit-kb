---
id: "pr2463-accepted-cas-gc-residuals-and-publisher-writer-rule"
pr: 2463
pr_title: "CAS GC: delete a condemn marker only for the condemnation that owns it"
base: "antalya-26.6"
pr_state: "merged"
title: "Accepted CAS GC residuals and publisher writer rule"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "description"
components: ["cas"]
paths: []
settings: []
keywords: ["condemn marker", "Condemned", "Clean", "gc/state", "residual"]
applies_to: ["antalya-26.6"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2463"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2463"
decided_at: "2026-10-05"
last_verified_at: null
followup: null
documented_in: "docs/superpowers/specs/2026-09-30-cas-gc-meta-delete-names-its-condemnation-design.md"
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2463: Accepted CAS GC residuals and publisher writer rule

## Finding

CAS GC still has residuals (publisher-side `Clean` write, lost `gc/state`), and the publisher can turn `Condemned` into `Clean`.

## Developer response

These residuals are accepted and listed in the design spec; the writer rule preventing `Condemned`->`Clean` is a separate PR.

## Quote

> Accepted residuals (publisher-side `Clean` write, lost `gc/state`) are listed in the spec ... the writer rule that stops the publisher from turning `Condemned` into `Clean` is a separate PR.

## Guidance for auditors

Do not report the publisher-side `Clean` write or lost `gc/state` in CAS GC as new; they are accepted residuals with a separate follow-up.
