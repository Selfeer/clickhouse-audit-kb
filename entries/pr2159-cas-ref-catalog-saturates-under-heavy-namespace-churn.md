---
id: "pr2159-cas-ref-catalog-saturates-under-heavy-namespace-churn"
pr: 2159
pr_title: "[experimental] CAS (Content-addressed storage) over shared object storage for antalya-26.6"
base: "antalya-26.6"
pr_state: "merged"
title: "CAS ref_catalog saturates under heavy namespace churn"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["cas", "s3"]
paths: []
settings: []
keywords: ["ref_catalog", "namespace churn", "saturation", "S3 timeout", "catalog reclamation"]
applies_to: ["antalya-26.6"]
finding_source: "qa-review"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2159#issuecomment-5424064984"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2159#issuecomment-5424064984"
decided_at: "2026-08-26"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2159: CAS ref_catalog saturates under heavy namespace churn

## Finding

High-contention CAS shards that create and drop many tables concurrently saturate `data/cas/ref_catalog` and hit S3 timeouts, because catalog reclamation is asynchronous.

## Developer response

The failures come from rapid namespace lifecycle churn and asynchronous catalog reclamation rather than leaked tables; the author marked it as needing follow-up but not blocking the PR.

## Quote

> Most of the later failures are consistent with `ref_catalog` saturation and S3 timeouts. ... This requires follow-up but does not have to block the PR.

## Guidance for auditors

Do not report ref_catalog saturation and S3 timeouts under heavy concurrent table create/drop churn as a new CAS defect: it is a known scalability follow-up.
