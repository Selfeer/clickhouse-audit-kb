---
id: "pr1659-no-first-class-visibility-of-effective-watermark-values"
pr: 1659
pr_title: "Antalya 26.1 - Add ALTER TABLE MODIFY SETTING support for Hybrid watermarks "
base: "antalya-26.1"
pr_state: "merged"
title: "No first-class visibility of effective watermark values"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["distributed", "system-tables"]
paths: []
settings: []
keywords: ["watermark visibility", "SHOW CREATE TABLE", "system table", "observability", "Hybrid"]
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

# PR #1659: No first-class visibility of effective watermark values

## Finding

Current effective Hybrid watermark values are only visible via `SHOW CREATE TABLE`; there is no system-table view.

## Developer response

Low priority and several hundred lines of code; deferred to a follow-up PR (https://github.com/Altinity/ClickHouse/pull/1674).

## Quote

> I would personally defer it to a follow-up PR for the next refresh.

## Guidance for auditors

Do not flag missing watermark visibility in system tables on PR 1659; it is handled in Altinity/ClickHouse#1674.
