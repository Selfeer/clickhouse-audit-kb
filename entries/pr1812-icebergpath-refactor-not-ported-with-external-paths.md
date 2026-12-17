---
id: "pr1812-icebergpath-refactor-not-ported-with-external-paths"
pr: 1812
pr_title: "Antalya 26.3: support external paths in Iceberg tables"
base: "antalya-26.3"
pr_state: "merged"
title: "IcebergPath refactor not ported with external paths"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "description"
components: ["iceberg"]
paths: []
settings: []
keywords: ["external paths", "IcebergPath", "path_resolver", "backport", "raw String"]
applies_to: ["antalya-26.3"]
finding_source: "description"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1812"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/1812"
decided_at: "2026-05-30"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1812: IcebergPath refactor not ported with external paths

## Finding

The port of upstream #90740 uses raw `String` paths and lacks the upstream `IcebergPath` / `path_resolver` abstraction.

## Developer response

The upstream refactor (#100420) is ~1500 LoC unrelated to the feature, so it was not ported and the feature was adapted to raw strings.

## Quote

> That refactor brings ~1500 LoC unrelated to the feature itself, so it is **not** ported here — instead, PR 90740 is adapted to use raw `String` paths.

## Guidance for auditors

Do not flag missing `IcebergPath`/`path_resolver` code in the antalya-26.3 external paths port; it was intentionally excluded.
