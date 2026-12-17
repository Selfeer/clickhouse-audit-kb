---
id: "pr1894-lone-dotted-array-column-still-collapsed-by-getsubcolumnsofn"
pr: 1894
pr_title: "Fix Iceberg ARRAY columns with dot-separated names returning empty lists"
base: "antalya-26.3"
pr_state: "closed"
title: "Lone dotted Array column still collapsed by getSubcolumnsOfNested"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "commit"
components: ["iceberg", "parquet"]
paths: []
settings: []
keywords: ["getSubcolumnsOfNested", "dotted column", "Nested", "Array", "SIGSEGV"]
applies_to: ["antalya-26.3"]
finding_source: "commit"
auditor: "il9ue"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1894/commits/b0b731ee88ab58155222b8ae519c06391f403db8"
responder: "il9ue"
response_url: "https://github.com/Altinity/ClickHouse/pull/1894/commits/b0b731ee88ab58155222b8ae519c06391f403db8"
decided_at: "2026-06-10"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1894: Lone dotted Array column still collapsed by getSubcolumnsOfNested

## Finding

`Nested::getSubcolumnsOfNested` treats a single dotted `Array(T)` column (e.g. `a.b`) as part of a synthetic `Nested`; a `>= 2` prefix-count gate would prevent that.

## Developer response

The gate caused a server crash (SIGSEGV) and broke existing mutation behavior, and the Iceberg fix does not need it, so `getSubcolumnsOfNested` was restored byte-identical to base.

## Quote

> That gate is the root cause of a server crash and breaks existing mutation behavior, and it is unnecessary for the Iceberg fix.

## Guidance for auditors

Do not suggest adding a prefix-count gate to `getSubcolumnsOfNested` for lone dotted Array columns: it was tried, crashed the server and is not needed for the Iceberg fix.
