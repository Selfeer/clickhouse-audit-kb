---
id: "pr1618-zero-row-export-dereferences-null-writer-internals-in-finali"
pr: 1618
pr_title: "Export partition to apache iceberg"
base: "antalya-26.1"
pr_state: "merged"
title: "Zero-row export dereferences null writer internals in finalize"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-part", "export-partition", "iceberg"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergWrites.cpp", "src/Storages/ObjectStorage/DataLakes/Iceberg/MultipleFileWriter.cpp"]
settings: []
keywords: ["zero rows", "empty part", "finalize", "null dereference", "IcebergImportSink", "MultipleFileWriter"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4309679661"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4309746358"
decided_at: "2026-04-24"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1618: Zero-row export dereferences null writer internals in finalize

## Finding

`IcebergImportSink::finalizeBuffers` always calls `MultipleFileWriter::finalize`, which dereferences `output_format`/`buffer` that are only initialized when a file is started, so an export producing zero rows (e.g. all rows masked by deletes) would crash.

## Developer response

A part with zero rows cannot be constructed, so the export pipeline always opens at least one file; the same finding from Codex was dismissed as not needed.

## Quote

> It can't happen, there is no way to construct a zero row part afaik

## Guidance for auditors

Do not flag a null dereference in `MultipleFileWriter::finalize` for zero-row part exports; MergeTree parts are never empty.
