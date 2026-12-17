---
id: "pr1895-no-test-for-stats-less-manifests-with-read-optimization-disa"
pr: 1895
pr_title: "Fix Iceberg read optimization returning NULLs for stats-less manifests"
base: "antalya-26.3"
pr_state: "closed"
title: "No test for stats-less manifests with read optimization disabled"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "commit"
components: ["iceberg"]
paths: []
settings: ["allow_experimental_iceberg_read_optimization"]
keywords: ["stats-less manifest", "columns_info", "read optimization", "NULLs", "pyiceberg"]
applies_to: ["antalya-26.3"]
finding_source: "commit"
auditor: "il9ue"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1895/commits/056eb1a3ec8926a0a1a9541cf767571b4e9219b5"
responder: "il9ue"
response_url: "https://github.com/Altinity/ClickHouse/pull/1895/commits/056eb1a3ec8926a0a1a9541cf767571b4e9219b5"
decided_at: "2026-06-22"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1895: No test for stats-less manifests with read optimization disabled

## Finding

The fix for NULLs on stats-less Iceberg manifests has no test with `allow_experimental_iceberg_read_optimization=0`.

## Developer response

The fix only changes behavior when the optimization is enabled, so the disabled path is unrelated; the test was dropped following review and belongs in a separate PR if at all.

## Quote

> The fix only changes behavior when the optimization is enabled, so the disabled path is unrelated to this change and belongs in a separate PR if at all.

## Guidance for auditors

Do not ask for disabled-optimization coverage in the stats-less manifest fix: only the enabled `allow_experimental_iceberg_read_optimization` path is changed.
