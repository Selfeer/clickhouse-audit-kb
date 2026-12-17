---
id: "pr2385-partial-port-of-upstream-lldb-changes"
pr: 2385
pr_title: "CI: lldb stack budget by build flavor, and keep lldb's JIT breakpoint out of the server"
base: "antalya-26.6"
pr_state: "merged"
title: "Partial port of upstream lldb changes"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["ci"]
paths: []
settings: []
keywords: ["lldb", "stacktrace", "timeout budget", "partial port"]
applies_to: ["antalya-26.6"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2385"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2385"
decided_at: "2026-09-18"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2385: Partial port of upstream lldb changes

## Finding

The port of upstream lldb changes omits the stacktrace log files, truncation marker and the removal of the on-demand lldb install.

## Developer response

Only the timeout selection was needed; the on-demand lldb install is kept because the fork's images still need it.

## Quote

> Not ported: the stacktrace log files and truncation marker, and the removal of the on-demand lldb install (the fork's images still need it).

## Guidance for auditors

Do not flag the retained on-demand lldb install or missing stacktrace log files in fork CI; they were intentionally not ported.
