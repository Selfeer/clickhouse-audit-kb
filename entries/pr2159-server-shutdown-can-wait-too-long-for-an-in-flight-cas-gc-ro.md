---
id: "pr2159-server-shutdown-can-wait-too-long-for-an-in-flight-cas-gc-ro"
pr: 2159
pr_title: "[experimental] CAS (Content-addressed storage) over shared object storage for antalya-26.6"
base: "antalya-26.6"
pr_state: "merged"
title: "Server shutdown can wait too long for an in-flight CAS GC round"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["cas"]
paths: []
settings: []
keywords: ["CAS GC", "shutdown", "Server died", "liveness", "MSan"]
applies_to: ["antalya-26.6"]
finding_source: "qa-review"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2159#issuecomment-5424064984"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2159#issuecomment-5424064984"
decided_at: "2026-08-26"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2159: Server shutdown can wait too long for an in-flight CAS GC round

## Finding

With CAS, server shutdown can block indefinitely or past the harness deadline while a GC round is in flight, which surfaces as `Server died` in MSan CAS stateless jobs.

## Developer response

The author acknowledged this as a real shutdown-liveness defect but decided not to block the experimental CAS PR on it and to track it as a known issue.

## Quote

> The actionable issue is that shutdown can wait indefinitely, or for too long, for an in-flight GC operation. It can be tracked as a known issue for now.

## Guidance for auditors

Treat slow shutdown waiting on an in-flight CAS GC round as a known, tracked issue of the initial CAS PR rather than a new finding.
