---
id: "pr1354-getzookeeper-keeps-an-unused-log-parameter"
pr: 1354
pr_title: "s3queue: auxiliary ZooKeeper support"
base: "releases/25.8.15"
pr_state: "closed"
title: "getZooKeeper keeps an unused log parameter"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["s3", "keeper"]
paths: []
settings: []
keywords: ["s3queue", "getZooKeeper", "unused parameter", "auxiliary zookeeper"]
applies_to: ["releases/25.8.15"]
finding_source: "description"
auditor: "lesandie"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1354"
responder: "lesandie"
response_url: "https://github.com/Altinity/ClickHouse/pull/1354"
decided_at: "2026-01-29"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1354: getZooKeeper keeps an unused log parameter

## Finding

The S3Queue `getZooKeeper` signature has an unused log parameter.

## Developer response

The upstream signature is kept on purpose in the Altinity build to reduce divergence, even though the parameter is unused.

## Quote

> keeps upstream getZooKeeper signature with unused log parameter in Altinity build.

## Guidance for auditors

Do not flag the unused log parameter of S3Queue `getZooKeeper`; it preserves the upstream signature.
