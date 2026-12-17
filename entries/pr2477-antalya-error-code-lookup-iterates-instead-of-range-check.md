---
id: "pr2477-antalya-error-code-lookup-iterates-instead-of-range-check"
pr: 2477
pr_title: "Antalya 26.6: Separate Antalya error codes from upstream allocations"
base: "antalya-26.6"
pr_state: "closed"
title: "Antalya error code lookup iterates instead of range check"
verdict: "expected"
status: "active"
agreed: false
source_kind: "review"
components: ["error-codes"]
paths: ["src/Common/ErrorCodes.cpp"]
settings: []
keywords: ["error codes", "ANTALYA_ERROR_CODE_BASE", "range check", "gaps", "code reuse"]
applies_to: ["antalya-26.6"]
finding_source: "review"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2477#discussion_r4182807938"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/2477#discussion_r4203417574"
decided_at: "2026-10-07"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2477: Antalya error code lookup iterates instead of range check

## Finding

Antalya error code lookups loop over registered entries even though codes are contiguous from `ANTALYA_ERROR_CODE_BASE`, so a simple range check would do.

## Developer response

Contiguity is not an invariant. Codes of removed features must never be reused, so gaps may appear, and the lookup checks registered entries instead of assuming that code minus base equals the index.

## Quote

> They are contiguous today, but contiguity is not an invariant: IDs may have gaps and must never be reused.

## Guidance for auditors

Do not flag the entry-scanning lookup for Antalya error codes as unnecessary: gaps are allowed because codes are never reused.
