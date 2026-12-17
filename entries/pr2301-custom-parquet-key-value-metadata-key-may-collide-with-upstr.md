---
id: "pr2301-custom-parquet-key-value-metadata-key-may-collide-with-upstr"
pr: 2301
pr_title: "Support aggregate function states in Parquet and Iceberg"
base: "antalya-26.6"
pr_state: "closed"
title: "Custom Parquet key-value metadata key may collide with upstream"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "review"
components: ["parquet", "aggregate-states", "iceberg"]
paths: ["src/Processors/Formats/Impl/Parquet/ThriftUtil.h"]
settings: []
keywords: ["key-value metadata", "AggregateFunction", "parquet metadata key", "upstream collision"]
applies_to: ["antalya-26.6"]
finding_source: "review"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2301#discussion_r4159725424"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2301#discussion_r4168412098"
decided_at: "2026-10-02"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2301: Custom Parquet key-value metadata key may collide with upstream

## Finding

The custom Parquet key-value metadata key used for aggregate function states could later be used by upstream for something else.

## Developer response

The risk is accepted because there is no alternative. The author plans to upstream the feature, which would remove the divergence.

## Quote

> well, yes, there is always a chance of something like this. but I do not see any other option actually.

## Guidance for auditors

Do not flag the custom Parquet key-value metadata key for aggregate states as a collision risk: the risk is accepted, with upstreaming planned.
