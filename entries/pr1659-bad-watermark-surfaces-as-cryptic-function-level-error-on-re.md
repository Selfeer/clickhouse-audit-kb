---
id: "pr1659-bad-watermark-surfaces-as-cryptic-function-level-error-on-re"
pr: 1659
pr_title: "Antalya 26.1 - Add ALTER TABLE MODIFY SETTING support for Hybrid watermarks "
base: "antalya-26.1"
pr_state: "merged"
title: "Bad watermark surfaces as cryptic function-level error on read"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["distributed"]
paths: ["src/Storages/StorageDistributed.cpp"]
settings: []
keywords: ["hybrid watermark", "error message", "substitute_watermarks", "remote shard exception", "diagnostics"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1659#issuecomment-4280950478"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1659#issuecomment-4295215211"
decided_at: "2026-04-22"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1659: Bad watermark surfaces as cryptic function-level error on read

## Finding

After a bad watermark ALTER, reads fail with a function error (e.g. illegal argument for `dateDiff`) that does not mention which watermark or ALTER caused it; the audit suggested wrapping the exception in `substitute_watermarks`.

## Developer response

`StorageDistributed::read()` only builds the plan; the runtime function error is raised later during pipeline execution, usually on remote shards, so it cannot be enriched with watermark context there.

## Quote

> Runtime errors from the functions happen later, during pipeline execution, which almost always means they would be raised on remote shards.

## Guidance for auditors

Do not request watermark context in runtime function errors from Hybrid reads; those errors occur on shards after `read()` returns.
