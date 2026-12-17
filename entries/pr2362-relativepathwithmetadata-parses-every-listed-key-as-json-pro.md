---
id: "pr2362-relativepathwithmetadata-parses-every-listed-key-as-json-pro"
pr: 2362
pr_title: "Issue: 02435_rollback_cancelled_queries fails 1 run in 4 on the ASan + CAS-S3 lane"
base: "antalya-26.6"
pr_state: null
title: "RelativePathWithMetadata parses every listed key as JSON; proper removal deferred"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "issue"
components: ["object-storage-cluster", "swarm", "s3"]
paths: ["src/Disks/DiskObjectStorage/ObjectStorages/IObjectStorage.h"]
settings: []
keywords: ["CommandInTaskResponse", "RelativePathWithMetadata", "JSON parse", "retry_after_us", "ASan fake stack", "listObjects"]
applies_to: ["antalya-26.6"]
finding_source: "issue"
auditor: "CarlosFelipeOR"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2362"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/issues/2362#issuecomment-5713732095"
decided_at: "2026-09-17"
last_verified_at: null
followup: "https://github.com/Altinity/ClickHouse/pull/2393"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2362: RelativePathWithMetadata parses every listed key as JSON; proper removal deferred

## Finding

The string constructor of `RelativePathWithMetadata` builds `CommandInTaskResponse` and runs `Poco::JSON::Parser::parse` on every listed object key, throwing and catching a JSONException per key; under ASan this leaks fake-stack frames and slows INSERTs about 100x.

## Developer response

A workaround was applied in #2393; the proper removal of the JSON-command parsing from the base listing type is tracked as tech debt for the swarm/Iceberg code owner.

## Quote

> Workaround applied in https://github.com/Altinity/ClickHouse/pull/2393
> 
> Final solution - tech debt for @ianton-ru

## Guidance for auditors

Do not re-report the JSON parsing of listed keys in `RelativePathWithMetadata`/`CommandInTaskResponse` as new: it is known tech debt with a workaround in #2393.
