---
id: "pr2970-no-cancellation-mask-for-cas-finalizers"
pr: 2970
pr_title: "Give each CAS request its own window; let the owner stop CAS work"
base: "antalya-26.8"
pr_state: "merged"
title: "No cancellation mask for CAS finalizers"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "description"
components: ["cas", "s3"]
paths: []
settings: []
keywords: ["cancellation mask", "finalizer", "KILL QUERY", "404", "412", "tableRemovalResumesAfterRestart"]
applies_to: ["antalya-26.8"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2970"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2970"
decided_at: "2026-12-01"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2970: No cancellation mask for CAS finalizers

## Finding

The S3 client still replaces an expected 404 or 412 with a killed query's exception in finalizers, and the catalog drop worker has no explicit 'removal is retried' signal.

## Developer response

Both need shared code outside the CAS directory and were left out on purpose.

## Quote

> Two things that need shared code are left out on purpose: a cancellation mask for finalizers (the S3 client still replaces an expected 404 or 412 with a killed query's exception, as before this change), and an explicit "this removal is retried" signal

## Guidance for auditors

Do not flag killed-query exceptions replacing expected 404/412 in CAS finalizers, or the inferred drop-retry signal; they were deliberately left out.
