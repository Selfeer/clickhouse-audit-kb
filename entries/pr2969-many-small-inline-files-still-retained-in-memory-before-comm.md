---
id: "pr2969-many-small-inline-files-still-retained-in-memory-before-comm"
pr: 2969
pr_title: "Spill excess inline files before publishing a CAS manifest"
base: "antalya-26.8"
pr_state: "merged"
title: "Many small inline files still retained in memory before commit"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "description"
components: ["cas"]
paths: []
settings: []
keywords: ["inline files", "manifest", "memory", "transaction budget", "spill"]
applies_to: ["antalya-26.8"]
finding_source: "description"
auditor: "k-morozov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2969"
responder: "k-morozov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2969"
decided_at: "2026-12-01"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2969: Many small inline files still retained in memory before commit

## Finding

One disk transaction finalizing many files smaller than 1 MiB still retains tens of MiB in memory before commit (e.g. 37.76 MiB for 64 x 600 KiB).

## Developer response

A shared 16 MiB per-transaction inline budget is proposed and will be developed and benchmarked in a separate PR.

## Quote

> The remaining case is one disk transaction that finalizes many files smaller than 1 MiB. ... The transaction budget will be developed and benchmarked in a separate PR.

## Guidance for auditors

Do not report memory retained by many small inline CAS files per transaction as new; a transaction budget is a planned follow-up.
