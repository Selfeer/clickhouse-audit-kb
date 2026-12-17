---
id: "pr2714-write-data-path-honored-only-by-icebergstoragesink"
pr: 2714
pr_title: "Antalya 26.3 Backport of #98162 - Improve iceberg writes for unity catalog"
base: "antalya-26.3"
pr_state: "merged"
title: "write.data.path honored only by IcebergStorageSink"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg", "export-partition", "export-part", "datalake-catalog"]
paths: []
settings: []
keywords: ["write.data.path", "setDataLocation", "IcebergImportSink", "IcebergStorageSink", "Unity catalog", "EXPORT PARTITION"]
applies_to: ["antalya-26.3"]
finding_source: "ai-audit"
auditor: "subkanthi"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2714#issuecomment-6585009068"
responder: "xieandrew"
response_url: "https://github.com/Altinity/ClickHouse/pull/2714#issuecomment-6589002709"
decided_at: "2026-11-02"
last_verified_at: null
followup: "https://github.com/Altinity/ClickHouse/issues/2757"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2714: write.data.path honored only by IcebergStorageSink

## Finding

The backport adds `setDataLocation` / `write.data.path` but wires it only into `IcebergStorageSink`; `IcebergImportSink` (EXPORT PART/PARTITION) ignores it, so the property is applied inconsistently.

## Developer response

The gap also exists in upstream 98162 and in 26.6/26.8; the Antalya-specific EXPORT PART/PARTITION case was split into a separate issue instead of being fixed in this backport.

## Quote

> I created an issue for write.data.path specifically for EXPORT PART/PARTITION here #2757. This issue still exists in 26.6 and 26.8. There are other instances of this but they affect non-Antalya upstream as mentioned.

## Guidance for auditors

Do not report `write.data.path` being ignored by the Iceberg import/export sink as a new defect: it is tracked in issue 2757 and partly inherited from upstream.
