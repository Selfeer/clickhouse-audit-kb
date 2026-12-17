---
id: "pr2666-shredded-parquet-variants-not-supported"
pr: 2666
pr_title: "Antalya 26.8: Backport of #117106 support dynamic type in parquet reader"
base: "antalya-26.8"
pr_state: "merged"
title: "Shredded Parquet variants not supported"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "description"
components: ["parquet", "formats"]
paths: []
settings: []
keywords: ["VARIANT", "shredded", "Dynamic", "Parquet", "Spark 4.0"]
applies_to: ["antalya-26.8"]
finding_source: "description"
auditor: "subkanthi"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2666"
responder: "subkanthi"
response_url: "https://github.com/Altinity/ClickHouse/pull/2666"
decided_at: "2026-10-26"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2666: Shredded Parquet variants not supported

## Finding

The Parquet reader does not support shredded VARIANT columns.

## Developer response

The backported upstream feature only supports unshredded variants; shredded support is not implemented yet upstream.

## Quote

> Shredded variants are not supported yet.

## Guidance for auditors

Do not flag missing shredded VARIANT support in the Parquet Dynamic reader; it is an upstream limitation.
