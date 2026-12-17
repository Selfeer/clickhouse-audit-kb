---
id: "pr2680-making-an-annotated-tuple-optional-breaks-old-files"
pr: 2680
pr_title: "Support aggregate function states in Parquet and Iceberg"
base: "antalya-26.8"
pr_state: "merged"
title: "Making an annotated Tuple optional breaks old files"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "aggregate-states"]
paths: []
settings: ["allow_aggregate_function_states_in_open_formats"]
keywords: ["Tuple", "required", "optional", "schema transform", "annotation", "ICEBERG_SPECIFICATION_VIOLATION"]
applies_to: ["antalya-26.8"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2680#issuecomment-7315252949"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2680#issuecomment-7316995062"
decided_at: "2026-12-01"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2680: Making an annotated Tuple optional breaks old files

## Finding

The schema evolution transform checks an old `Tuple`/`Array`/`Map` annotation recorded for a required field against the new `required: false` flag and throws `ICEBERG_SPECIFICATION_VIOLATION`, so existing rows cannot be read.

## Developer response

The developer judged this edge case non-blocking and deferred it to a follow-up PR.

## Quote

> none of these are blockers. they can go in a follow-up PR

## Guidance for auditors

Do not block the aggregate-states PR on required-to-optional evolution of annotated Tuple/Array/Map fields; it is a known follow-up.
