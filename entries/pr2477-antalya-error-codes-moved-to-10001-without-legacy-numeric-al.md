---
id: "pr2477-antalya-error-codes-moved-to-10001-without-legacy-numeric-al"
pr: 2477
pr_title: "Antalya 26.6: Separate Antalya error codes from upstream allocations"
base: "antalya-26.6"
pr_state: "closed"
title: "Antalya error codes moved to 10001+ without legacy numeric aliases"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["system-tables"]
paths: ["src/Common/ErrorCodes.cpp"]
settings: []
keywords: ["error codes", "vendor registry", "10001", "numeric alias", "system.errors", "ErrorCodes"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2477/commits/2f2b1791dec3fa7a5c9838a4f1d99a859ddedf5e"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/2477/commits/2f2b1791dec3fa7a5c9838a4f1d99a859ddedf5e"
decided_at: "2026-10-03"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2477: Antalya error codes moved to 10001+ without legacy numeric aliases

## Finding

Moving Antalya-only errors to wire codes 10001-10006 breaks clients that match the old numeric codes, since no legacy numeric aliases are provided.

## Developer response

The new append-only vendor registry deliberately keeps symbolic names and the exception packet layout but does not introduce legacy numeric aliases, so Antalya codes no longer collide with upstream allocations.

## Quote

> Move Antalya-only errors to a separate append-only registry with wire codes 10001–10006. Preserve symbolic names and the existing exception packet layout; do not introduce legacy numeric aliases.

## Guidance for auditors

Do not flag missing numeric aliases for the old Antalya error codes: the vendor registry at 10001+ intentionally preserves only symbolic names.
