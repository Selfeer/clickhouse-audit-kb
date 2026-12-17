---
id: "pr860-bucket-uri-redirect-discovered-via-getobject"
pr: 860
pr_title: "Antalya 25.3: Support different warehouses behind Iceberg REST catalog"
base: "antalya-25.3"
pr_state: "merged"
title: "Bucket URI redirect discovered via GetObject"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["s3", "iceberg", "datalake-catalog"]
paths: ["src/IO/S3/Client.cpp"]
settings: []
keywords: ["301 redirect", "HeadObject", "ListObjects", "GetObject", "S3 Tables", "region endpoint"]
applies_to: ["antalya-25.3"]
finding_source: "review"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/860#discussion_r2161548147"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/860#discussion_r2163290394"
decided_at: "2025-06-24"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #860: Bucket URI redirect discovered via GetObject

## Finding

`updateURIForBucketForHead` does not seem to update anything, and the method name does not match its behavior.

## Developer response

The correct endpoint arrives in the body of a 301 redirect, which the AWS SDK parses. HEAD responses have no body, and upstream used ListObjects instead, but S3 Tables do not support ListObjects, so GetObject is used.

## Quote

> To get proper URI we must make some request to get 301 redirect. ... And ListObjests request is not supported by S3 Tables. That's why I changes it to GetObject for now.

## Guidance for auditors

Do not flag the GetObject request in `updateURIForBucketForHead` as useless: it triggers the 301 redirect whose body carries the regional endpoint, and S3 Tables lack ListObjects.
