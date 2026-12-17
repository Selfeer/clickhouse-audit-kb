---
id: "pr2181-windowstep-serialization-has-no-version-guard"
pr: 2181
pr_title: "[Experiment] Antalya 26.6: Parquet v3 constant column skip"
base: "antalya-26.6"
pr_state: "open"
title: "WindowStep serialization has no version guard"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["distributed"]
paths: []
settings: ["make_distributed_plan"]
keywords: ["WindowStep", "serialization", "version guard", "distributed plan", "window functions"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "UnamedRus"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2181/commits/9ab3e8eb46b8c37d8b5c8a4fa4a07ca25be9d4b9"
responder: "UnamedRus"
response_url: "https://github.com/Altinity/ClickHouse/pull/2181/commits/9ab3e8eb46b8c37d8b5c8a4fa4a07ca25be9d4b9"
decided_at: "2026-08-21"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2181: WindowStep serialization has no version guard

## Finding

The ported `WindowStep` serialize/deserialize for `make_distributed_plan` drops upstream's version gating, so mixed-version clusters are not protected.

## Developer response

The antalya tree's plan serialization structures have no `version` field; all antalya nodes run the same serialization version, so the guard would be a no-op.

## Quote

> All antalya nodes run the same serialization version, so the guard is a no-op anyway - remove both guards

## Guidance for auditors

Do not flag the missing `ctx.version` guard in the antalya `WindowStep` serialization: the antalya plan serialization has no version field.
