---
id: "pr1673-export-idempotency-is-lost-after-the-zookeeper-entry-ttl-exp"
pr: 1673
pr_title: "Add design for ALTER TABLE EXPORT + design review skill"
base: "antalya-26.1"
pr_state: "merged"
title: "Export idempotency is lost after the ZooKeeper entry TTL expires"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "review"
components: ["export-partition", "keeper", "iceberg"]
paths: ["antalya/docs/design/alter-table-export-part-partition.md"]
settings: []
keywords: ["idempotency", "TTL", "re-export", "zookeeper manifest", "transaction id"]
applies_to: ["antalya-26.1"]
finding_source: "review"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1673#discussion_r3124299576"
responder: "hodgesrm"
response_url: "https://github.com/Altinity/ClickHouse/pull/1673#discussion_r3132957439"
decided_at: "2026-04-23"
last_verified_at: null
followup: null
documented_in: "antalya/docs/design/alter-table-export-part-partition.md"
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1673: Export idempotency is lost after the ZooKeeper entry TTL expires

## Finding

Re-issuing an export partition is rejected only while the ZooKeeper entry exists. After the TTL expires, the system forgets the export and cannot guarantee idempotency.

## Developer response

The design accepts that the system forgets an export after the TTL (default 180 seconds, to be extended). A failed ZooKeeper commit after an Iceberg commit can be recovered from the transaction id in Iceberg metadata. Long outages that outlive the transaction file are covered only by documentation.

## Quote

> After the TTL expires, we forget that the partition and its parts were exported. ... This is not handled except by documentation.

## Guidance for auditors

Do not report that re-exporting a partition after the export manifest TTL expires is not deduplicated: the design accepts this and handles it through documentation.
