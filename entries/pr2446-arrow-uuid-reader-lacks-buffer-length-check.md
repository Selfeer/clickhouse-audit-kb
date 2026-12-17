---
id: "pr2446-arrow-uuid-reader-lacks-buffer-length-check"
pr: 2446
pr_title: "Antalya 25.8 - Backport of #99521 Parquet UUID support"
base: "antalya-25.8"
pr_state: "merged"
title: "Arrow UUID reader lacks buffer-length check"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "audit"
components: ["parquet", "formats"]
paths: []
settings: []
keywords: ["readColumnWithUUIDFromFixedBinaryData", "validateChunksBeforeReserve", "bounds check", "Arrow", "UUID", "memcpy"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2446#issuecomment-5900819672"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2446#issuecomment-5901192271"
decided_at: "2026-09-29"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2446: Arrow UUID reader lacks buffer-length check

## Finding

`readColumnWithUUIDFromFixedBinaryData` reserves from `arrow_column->length()`, checks only `byte_width() == 16`, and memcpys from `GetValue(i)` without validating chunk buffer lengths, unlike other fixed-binary readers that call `validateChunksBeforeReserve`.

## Developer response

The function is identical to the original upstream PR; `validateChunksBeforeReserve` was not in the file upstream changed, so the new reader was never written to use it.

## Quote

> readColumnWithUUIDFromFixedBinaryData in the original commit reserves from arrow_column->length(), checks only byte_width() == 16, then memcpys from GetValue(i). There is no buffer-length check. The backport function is the same.

## Guidance for auditors

Do not attribute the missing bounds check in `readColumnWithUUIDFromFixedBinaryData` to the backport: it matches upstream ClickHouse code.
