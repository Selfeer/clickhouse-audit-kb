---
id: "pr2577-durable-cas-promote-is-not-rolled-back-when-the-checkpoint-p"
pr: 2577
pr_title: "Say whether a failed CAS ref-log commit can still take effect"
base: "antalya-26.6"
pr_state: "merged"
title: "Durable CAS promote is not rolled back when the checkpoint publish fails"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["cas", "replication", "merge-tree"]
paths: ["src/Disks/DiskObjectStorage/MetadataStorages/ContentAddressed/Pool/CasRefLedger.cpp"]
settings: []
keywords: ["CAS", "ref-log commit", "checkpoint publish", "detached ignored", "durable promote", "rollback"]
applies_to: ["antalya-26.6"]
finding_source: "review"
auditor: "k-morozov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2577#discussion_r4468668265"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2577#discussion_r4487093589"
decided_at: "2026-11-05"
last_verified_at: null
followup: null
documented_in: "part-lifecycle.md"
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2577: Durable CAS promote is not rolled back when the checkpoint publish fails

## Finding

For ReplicatedMergeTree, if the CAS promote is durable but checkpoint publication fails, the part never reaches Keeper and is moved to `detached/ignored_` on restart. Its rows do not come back, although the error message promised that they would.

## Developer response

The analysis was confirmed. The error message was corrected to claim only that the write may take effect and that a retry may duplicate it. Rolling back a part whose promote is durable is a separate fix, tracked for both engines.

## Quote

> The behaviour itself (rolling back a part whose promote is durable) is a separate fix, tracked for both engines.

## Guidance for auditors

When a CAS part with a durable promote ends up detached after a checkpoint-publish failure on ReplicatedMergeTree, report it as the known tracked rollback gap, not as a new finding.
