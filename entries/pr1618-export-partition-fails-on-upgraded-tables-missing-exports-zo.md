---
id: "pr1618-export-partition-fails-on-upgraded-tables-missing-exports-zo"
pr: 1618
pr_title: "Export partition to apache iceberg"
base: "antalya-26.1"
pr_state: "merged"
title: "EXPORT PARTITION fails on upgraded tables missing exports ZooKeeper node"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper", "replication"]
paths: []
settings: []
keywords: ["exports node", "ZooKeeper", "NONODE", "upgrade", "restart", "table initialization"]
applies_to: ["antalya-26.1"]
finding_source: "qa-review"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4307064867"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4307650158"
decided_at: "2026-04-23"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1618: EXPORT PARTITION fails on upgraded tables missing exports ZooKeeper node

## Finding

Tables created before export support have no `exports` node in their ZooKeeper tree, so EXPORT PARTITION fails with a no-such-node error when it tries to create a child under it.

## Developer response

The test was wrong: the `exports` nodes are created at table initialization, so a server restart after upgrade is required before exporting.

## Quote

> Discussed this internally and it was an err on test side. A re-start is required as the nodes are created upon initialization

## Guidance for auditors

Do not flag a missing `exports` ZooKeeper node on pre-existing tables unless the server was restarted after upgrade; the node is created at table startup.
