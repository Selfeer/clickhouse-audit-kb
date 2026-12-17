---
id: "pr2271-unknown-non-puffin-wrappers-accepted-as-slice-only-deletion"
pr: 2271
pr_title: "Support for Databricks deletion vectors"
base: "antalya-26.6"
pr_state: "merged"
title: "Unknown non-Puffin wrappers accepted as slice-only deletion vectors"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "delta-lake"]
paths: ["src/Storages/ObjectStorage/DataLakes/PuffinDeletionVectorReader.cpp"]
settings: []
keywords: ["SliceOnly", "Databricks .bin", "deletion vector container", "PFA1", "bindDeletionVectorBlob", "permissive wrapper"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2271#discussion_r3866844845"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2271#discussion_r3869708008"
decided_at: "2026-08-27"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2271: Unknown non-Puffin wrappers accepted as slice-only deletion vectors

## Finding

`detectIcebergDeletionVectorContainer` accepts any object not starting with `PFA1` as `SliceOnly` if a valid `deletion-vector-v1` envelope is found at `content_offset`, skipping `bindDeletionVectorBlob` footer checks, so damaged or unknown containers can silently filter rows instead of being rejected.

## Developer response

There is no authoritative description of what non-Puffin (Databricks `.bin`) deletion vector files may contain, so the reader is deliberately permissive and accepts any valid envelope until a concrete file that must be rejected is reported.

## Quote

> I did not find strong description what can and can't be in non-puffin DV files. So prefer to accept all, until report about specific files that must be declined.

## Guidance for auditors

Do not flag permissive acceptance of non-Puffin deletion vector containers (unknown version byte or prefix) as a fail-open bug; it is intentional pending a spec or a concrete bad file.
