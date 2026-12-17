---
id: "pr2446-converteruuid-statistics-keep-raw-pointers-into-a-reused-buf"
pr: 2446
pr_title: "Antalya 25.8 - Backport of #99521 Parquet UUID support"
base: "antalya-25.8"
pr_state: "merged"
title: "ConverterUUID statistics keep raw pointers into a reused buffer"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "audit"
components: ["parquet", "formats"]
paths: []
settings: []
keywords: ["ConverterUUID", "StatisticsFixedStringRef", "swapped_buf", "dangling pointer", "Parquet statistics", "UUID"]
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

# PR #2446: ConverterUUID statistics keep raw pointers into a reused buffer

## Finding

The Parquet writer's `ConverterUUID` stores min/max statistics as `StatisticsFixedStringRef` pointing into `swapped_buf`, which `getBatch` rewrites every batch, so page and column-chunk statistics can reference overwritten bytes.

## Developer response

The code is copied unchanged from the original upstream PR; the backport did not introduce the issue.

## Quote

> Both comments describe code copied unchanged from the original pull request. The backport did not introduce either bug.

## Guidance for auditors

Do not attribute the `ConverterUUID` statistics pointer issue to the Parquet UUID backport: it is identical to upstream ClickHouse code and should be raised upstream.
