---
id: "pr2271-non-puffin-deletion-vector-containers-bypass-footer-identity"
pr: 2271
pr_title: "Support for Databricks deletion vectors"
base: "antalya-26.6"
pr_state: "merged"
title: "Non-Puffin deletion vector containers bypass footer identity checks"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "delta-lake"]
paths: ["src/Storages/ObjectStorage/DataLakes/PuffinDeletionVectorReader.cpp"]
settings: []
keywords: ["detectIcebergDeletionVectorContainer", "non-Puffin", "deletion-vector-v1 envelope", "fail-closed", "UniForm"]
applies_to: ["antalya-26.6"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2271#issuecomment-5477798886"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2271#issuecomment-5478323004"
decided_at: "2026-08-31"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2271: Non-Puffin deletion vector containers bypass footer identity checks

## Finding

Audit finding (Medium): any object not starting with `PFA1` is accepted as `SliceOnly` if bytes at `content_offset` look like a `deletion-vector-v1` envelope, bypassing `bindDeletionVectorBlob` checks of the referenced data file and footer metadata, risking silent incorrect filtering.

## Developer response

Same as the Codex finding: without a clear specification of non-Puffin DV files, the reader accepts all valid envelopes and will only reject specific layouts once reported.

## Quote

> I did not find strong description what can and can't be in non-puffin DV files. So prefer to accept all, until report about specific files that must be declined.

## Guidance for auditors

Do not report acceptance of non-Puffin deletion vector wrappers without footer validation as a defect; permissive handling of Databricks-style `.bin` files is intended.
