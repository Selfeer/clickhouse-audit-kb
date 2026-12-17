---
id: "pr3069-overridden-write-data-path-containing-the-table-root-drops-k"
pr: 3069
pr_title: "Export partition write the correct path form in Iceberg metadata files"
base: "antalya-26.8"
pr_state: "merged"
title: "Overridden write.data.path containing the table root drops key prefix"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "export-partition", "s3"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergWrites.cpp"]
settings: []
keywords: ["write.data.path", "IcebergPathResolver", "path prefix", "table root substring", "manifest", "data location override"]
applies_to: ["antalya-26.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/3069#discussion_r4913087746"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/3069#discussion_r4917682624"
decided_at: "2026-12-14"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #3069: Overridden write.data.path containing the table root drops key prefix

## Finding

When `write.data.path` places the table root beneath another directory (e.g. `s3://bucket/archive/table` with table root `table`), `IcebergPathResolver::resolve` matches the `table` substring and drops the `archive/` prefix, so export partition publishes a manifest pointing to a nonexistent object for external Iceberg readers.

## Developer response

The same path-resolution flaw exists in the regular Iceberg insert path and has been mostly fixed upstream; it is a narrow case, so the fork relies on the upcoming rebase instead of patching only export partition.

## Quote

> This issue is also present in the regular insert path, and it has been mostly fixed by upstream in https://github.com/ClickHouse/ClickHouse/pull/130082 and https://github.com/ClickHouse/ClickHouse/pull/139863. I would prefer to keep it as is (it is a narrow case afaik), and rely on the rebase.

## Guidance for auditors

Do not flag `IcebergPathResolver::resolve` dropping prefixes for `write.data.path` overrides containing the table root as an export-partition defect: it is shared with the insert path and fixed upstream in ClickHouse PRs 130082 and 139863, awaiting rebase.
