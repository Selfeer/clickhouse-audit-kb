---
id: "pr1810-ttl-export-destination-validation-skipped-under-allow-suspic"
pr: 1810
pr_title: "Antalya-26.3 Added support for TTL EXPORT"
base: "antalya-26.3"
pr_state: "closed"
title: "TTL EXPORT destination validation skipped under allow_suspicious_ttl_expressions"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["ttl", "export-partition", "merge-tree"]
paths: ["src/Storages/TTLDescription.cpp"]
settings: ["allow_suspicious_ttl_expressions"]
keywords: ["TTL EXPORT", "EXPORT TO TABLE", "is_attach", "allow_suspicious_ttl_expressions", "DDL validation"]
applies_to: ["antalya-26.3"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1810#discussion_r3280007904"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1810#discussion_r3280052080"
decided_at: "2026-05-21"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1810: TTL EXPORT destination validation skipped under allow_suspicious_ttl_expressions

## Finding

Codex claimed that `EXPORT TO TABLE` destination-compatibility checks in `TTLDescription` are skipped behind `if (!is_attach)`, and since the flag is also set by `allow_suspicious_ttl_expressions`, CREATE/ALTER can accept incompatible TTL EXPORT definitions that fail later at runtime.

## Developer response

Every other TTL mode is validated the same way under this setting; enabling `allow_suspicious_ttl_expressions` is an explicit user opt-in to skip such checks.

## Quote

> This should be fine as the same is true for every other TTL mode under the same setting, and it's explicitly a user opt-in.

## Guidance for auditors

Do not flag TTL EXPORT validation being bypassed when `allow_suspicious_ttl_expressions` is enabled: it matches all other TTL modes and is an explicit opt-in.
