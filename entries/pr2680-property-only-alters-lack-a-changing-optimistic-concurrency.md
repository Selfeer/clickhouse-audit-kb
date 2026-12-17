---
id: "pr2680-property-only-alters-lack-a-changing-optimistic-concurrency"
pr: 2680
pr_title: "Support aggregate function states in Parquet and Iceberg"
base: "antalya-26.8"
pr_state: "merged"
title: "Property-only ALTERs lack a changing optimistic-concurrency token"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "datalake-catalog", "aggregate-states", "alter"]
paths: ["src/Databases/DataLake/RestCatalog.cpp"]
settings: []
keywords: ["assert-current-schema-id", "set-properties", "concurrent ALTER", "lost update", "REST catalog", "CAS token"]
applies_to: ["antalya-26.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2680#discussion_r4695923923"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2680#discussion_r4697146103"
decided_at: "2026-11-25"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2680: Property-only ALTERs lack a changing optimistic-concurrency token

## Finding

Codex P2: concurrent annotation-only `MODIFY COLUMN` through a REST catalog is guarded only by `assert-current-schema-id`, which does not change, so two requests can both succeed and one acknowledged DDL is silently lost when they overwrite the same `clickhouse.type.<field>.<schema>` property.

## Developer response

The Iceberg REST protocol has no requirement guarding table properties and the Java client also commits `set-properties` last-writer-wins; annotation-only changes are accepted only for `IDataType::equals`-equivalent types, so racing ALTERs end the same as sequential ones.

## Quote

> Annotation-only `MODIFY COLUMN` is accepted only when the new type is `IDataType::equals` to the current one, which is an equivalence relation. Racing ALTERs therefore end the same way as running them one after the other

## Guidance for auditors

Do not flag lost-update races for annotation-only Iceberg REST ALTERs; properties are last-writer-wins by protocol and the allowed changes are equivalent types.
