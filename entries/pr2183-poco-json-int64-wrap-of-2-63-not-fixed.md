---
id: "pr2183-poco-json-int64-wrap-of-2-63-not-fixed"
pr: 2183
pr_title: "Iceberg deletion vector support (attempt #2)"
base: "antalya-26.6"
pr_state: "merged"
title: "Poco JSON Int64 wrap of 2^63 not fixed"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "description"
components: ["iceberg"]
paths: []
settings: []
keywords: ["Poco JSON", "Int64", "overflow", "2^63", "deletion vector"]
applies_to: ["antalya-26.6"]
finding_source: "description"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2183"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2183"
decided_at: "2026-08-21"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2183: Poco JSON Int64 wrap of 2^63 not fixed

## Finding

Poco JSON wraps `Int64` values of `2^63` / `2^63+1` when parsing deletion vector metadata.

## Developer response

Explicitly declared out of scope and deferred; not a defect to fix in this PR.

## Quote

> Explicitly **out of scope / deferred** (workspace rule): Poco JSON `Int64` wrap of `2^63` / `2^63+1` — do not treat as a defect to fix in this PR.

## Guidance for auditors

Do not report Poco JSON Int64 overflow at 2^63 against the deletion vector PRs; it is explicitly out of scope.
