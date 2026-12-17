---
id: "pr1082-join-rewrite-only-handles-the-cluster-table-on-the-left"
pr: 1082
pr_title: "25.8 Antalya: Fix joins with Iceberg tables"
base: "antalya-25.8"
pr_state: "merged"
title: "Join rewrite only handles the cluster table on the left"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["object-storage-cluster", "iceberg", "analyzer"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: []
keywords: ["join", "left table", "right table", "s3Cluster", "icebergCluster", "local join"]
applies_to: ["antalya-25.8"]
finding_source: "review"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1082#discussion_r2527327299"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1082#discussion_r2527893949"
decided_at: "2025-11-14"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1082: Join rewrite only handles the cluster table on the left

## Finding

The join handling in `IStorageCluster` assumes the Iceberg or s3Cluster table is always the left side of the join, and does not handle a local table on the left with an Iceberg table on the right.

## Developer response

Only queries whose left table is an s3Cluster, icebergCluster or Iceberg table reach this code. When a local table is on the left, ClickHouse plans a local join and reads the right table at the final stage without sending the left table to remote nodes, so that case needs no change.

## Quote

> When join with local table on the left and iceberg on the right clickhouse processes query as local join and only on final stage reads right table without attempts to send left to remote nodes as part of the subquery, so I did not touch that case.

## Guidance for auditors

Do not flag the left-side-only assumption in the `IStorageCluster` join rewrite: a right-side Iceberg table with a local left table never reaches this code.
