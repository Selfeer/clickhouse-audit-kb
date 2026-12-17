---
id: "pr1659-hybrid-watermark-cannot-be-removed-or-have-its-type-changed"
pr: 1659
pr_title: "Antalya 26.1 - Add ALTER TABLE MODIFY SETTING support for Hybrid watermarks "
base: "antalya-26.1"
pr_state: "merged"
title: "Hybrid watermark cannot be removed or have its type changed without recreating the table"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["distributed", "alter", "settings"]
paths: ["src/Storages/StorageDistributed.cpp"]
settings: []
keywords: ["RESET SETTING", "watermark type", "hybridParam", "recreate table", "Hybrid engine"]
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

# PR #1659: Hybrid watermark cannot be removed or have its type changed without recreating the table

## Finding

`ALTER TABLE ... RESET SETTING hybrid_watermark_*` is rejected and the watermark type is locked into predicates, so removing a watermark or changing its type requires recreating the table.

## Developer response

Removing a watermark or changing its type changes the predicates and thus the table definition itself, so recreating the table is the intended path.

## Quote

> This should be fine as this ultimately changes the table itself. In that case it should be re-created from scratch.

## Guidance for auditors

Do not flag the inability to RESET a Hybrid watermark or change its type via ALTER; that requires recreating the table by design.
