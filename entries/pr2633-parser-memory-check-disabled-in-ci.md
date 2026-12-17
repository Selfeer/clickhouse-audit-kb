---
id: "pr2633-parser-memory-check-disabled-in-ci"
pr: 2633
pr_title: "Antalya 26.8 - Port CICD fixes from stable 26.8"
base: "antalya-26.8"
pr_state: "merged"
title: "parser_memory_check disabled in CI"
verdict: "expected"
agreed: true
source_kind: "description"
components: ["ci"]
paths: []
settings: []
keywords: ["parser_memory_check", "disabled job", "clickhouse-examples", "upstream S3"]
finding_source: "description"
auditor: "strtgbb"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2633"
responder: "strtgbb"
response_url: "https://github.com/Altinity/ClickHouse/pull/2633"
decided_at: "2026-10-22"
followup: null
documented_in: null
added: "2026-12-17"
---

# PR #2633: parser_memory_check disabled in CI

## Finding

The `parser_memory_check` CI check is turned off.

## Developer response

The check fails on Altinity PRs because it looks up master `clickhouse-examples` on upstream S3.

## Quote

> Turn off `parser_memory_check`, which fails on Altinity pull requests. It looks up master `clickhouse-examples` on upstream S3.

## Guidance for auditors

Do not flag the disabled `parser_memory_check` job; it depends on upstream S3 resources unavailable to Altinity PRs.
