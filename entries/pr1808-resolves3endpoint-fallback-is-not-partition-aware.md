---
id: "pr1808-resolves3endpoint-fallback-is-not-partition-aware"
pr: 1808
pr_title: "Antalya 26.3: S3 tables iceberg support"
base: "antalya-26.3"
pr_state: "merged"
title: "resolveS3Endpoint fallback is not partition-aware"
verdict: "deferred"
agreed: true
source_kind: "audit"
components: ["datalake-catalog", "s3", "iceberg"]
paths: ["src/IO/S3/URI.cpp", "src/IO/S3/URI.h"]
settings: []
keywords: ["resolveS3Endpoint", "GovCloud", "amazonaws.com.cn", "endpoint fallback", "S3 Tables"]
finding_source: "ai-audit"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1808#issuecomment-4593778059"
responder: "subkanthi"
response_url: "https://github.com/Altinity/ClickHouse/pull/1808#issuecomment-4615866642"
decided_at: "2026-06-03"
followup: null
documented_in: null
added: "2026-12-17"
---

# PR #1808: resolveS3Endpoint fallback is not partition-aware

## Finding

When the AWS SDK endpoint resolver fails, `DB::S3::resolveS3Endpoint` falls back to `https://s3.<region>.amazonaws.com`, which is wrong for China (`amazonaws.com.cn`) and GovCloud regions, contradicting the header comment.

## Developer response

The author acknowledged the low-severity findings and moved them to a follow-up issue instead of fixing them in this PR: https://github.com/Altinity/ClickHouse/issues/1866.

## Quote

> created https://github.com/Altinity/ClickHouse/issues/1866 to address the low defects reported in audit-review.

## Guidance for auditors

Do not re-report the partition-incorrect `resolveS3Endpoint` fallback as new; it is tracked in https://github.com/Altinity/ClickHouse/issues/1866.
