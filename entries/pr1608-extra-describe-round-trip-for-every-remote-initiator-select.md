---
id: "pr1608-extra-describe-round-trip-for-every-remote-initiator-select"
pr: 1608
pr_title: "Antalya 26.1; Remote initiator improvements 2"
base: "antalya-26.1"
pr_state: "merged"
title: "Extra DESCRIBE round-trip for every remote-initiator SELECT"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "distributed"]
paths: ["src/Storages/IStorageCluster.cpp", "tests/integration/test_s3_cluster/test.py"]
settings: ["object_storage_remote_initiator"]
keywords: ["DESCRIBE", "round-trip", "remote initiator", "schema resolution", "latency"]
applies_to: ["antalya-26.1"]
finding_source: "qa-review"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1608#issuecomment-4305350174"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1608#issuecomment-4305605108"
decided_at: "2026-04-23"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1608: Extra DESCRIBE round-trip for every remote-initiator SELECT

## Finding

Usability audit claimed every remote-initiator SELECT issues an additional `DESCRIBE TABLE` query to the remote host (initial + describe + remote), as asserted in `test_s3_cluster/test.py`.

## Developer response

The author stated the extra describe round-trip is known behavior.

## Quote

> 1.6 - known.

## Guidance for auditors

Do not flag the extra `DESCRIBE TABLE` round-trip in remote-initiator queries; it is known behavior.
