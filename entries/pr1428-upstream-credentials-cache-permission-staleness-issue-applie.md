---
id: "pr1428-upstream-credentials-cache-permission-staleness-issue-applie"
pr: 1428
pr_title: "25.8 Antalya backport of #90825: Add role-based access to Glue catalog"
base: "antalya-25.8"
pr_state: "merged"
title: "Upstream credentials-cache permission staleness issue applied to Glue backport"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["datalake-catalog", "s3"]
paths: []
settings: ["aws_role_arn", "aws_role_session_name"]
keywords: ["Glue", "AssumeRole", "CredentialsProviderCache", "STS", "role-based access", "stale permissions"]
applies_to: ["antalya-25.8"]
finding_source: "qa-review"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1428#issuecomment-3965058952"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/1428#issuecomment-3965753017"
decided_at: "2026-02-26"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1428: Upstream credentials-cache permission staleness issue applied to Glue backport

## Finding

QA asked whether upstream issue ClickHouse/ClickHouse#97858 (stale role permissions due to credentials caching in Glue role-based access) blocks verification of the 25.8 backport.

## Developer response

The backport does not include `CredentialsProviderCache` (added upstream in 25.11/25.12 and out of scope), so the issue does not apply; permission changes take effect after recreating the database. The developer also did not consider the behavior a problem.

## Quote

> This PR does not have S3 credentials cache (It was added in 25.11 and 25.12 and not in the scope of this backport), so, performance may differ from latest upstream.

## Guidance for auditors

Do not apply upstream `CredentialsProviderCache` issues to the 25.8 Glue role-based access backport: that cache is not present there and its backport was out of scope.
