---
id: "pr2074-unnamed-tuple-partition-key-vs-named-destination-is-not-supp"
pr: 2074
pr_title: "Export partition - allow non matching partition expressions in case we can prove the destination expression does not split the data"
base: "antalya-26.3"
pr_state: "merged"
title: "Unnamed tuple partition key vs named destination is not supported"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["export-partition", "export-part"]
paths: ["src/Storages/MergeTree/ExportPartitionUtils.cpp"]
settings: []
keywords: ["unnamed tuple", "named tuple", "partition key", "name check", "removed test"]
applies_to: ["antalya-26.3"]
finding_source: "review"
auditor: "k-morozov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2074#discussion_r3828766016"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2074#discussion_r3830291216"
decided_at: "2026-08-21"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2074: Unnamed tuple partition key vs named destination is not supported

## Finding

The partition-key name check rejects an unnamed Tuple (or Array) source partition key matched against a named destination, and the test `test_export_part_unnamed_tuple_partition_key_owner_matching_named_destination_is_allowed` was removed.

## Developer response

The author drew a "good enough" line to fix the common cases. Unnamed versus named tuple partition keys are left for later.

## Quote

> The main reason I removed that test ... is to draw a line of "good enough" and move on. This PR needs to get merged so that we fix the broader and more common use cases, we can worry about named tuples later.

## Guidance for auditors

Do not report the rejected export of an unnamed-tuple partition key to a named-tuple destination as a regression: it was deliberately postponed.
