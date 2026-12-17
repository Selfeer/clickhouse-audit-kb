---
id: "pr2985-service-identity-validated-only-when-the-setting-is-explicit"
pr: 2985
pr_title: "Use service identity for background jobs like partition export on token forwarding tables"
base: "antalya-26.8"
pr_state: "merged"
title: "Service identity validated only when the setting is explicitly set"
verdict: "expected"
status: "active"
agreed: false
source_kind: "review"
components: ["oauth", "token-auth", "datalake-catalog", "export-partition"]
paths: ["src/Databases/DataLake/DatabaseDataLake.cpp"]
settings: ["oauth_background_service_identity"]
keywords: ["service identity", "token forwarding", "changed flag", "background jobs", "validation at create"]
applies_to: ["antalya-26.8"]
finding_source: "review"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2985#discussion_r4783853693"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2985#discussion_r4787190200"
decided_at: "2026-12-03"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2985: Service identity validated only when the setting is explicitly set

## Finding

Database creation checks whether `oauth_background_service_identity` was explicitly changed instead of just its value.

## Developer response

The setting defaults to true but requires a configured service identity. Checking the value alone would make users who only want token forwarding fail at creation. Checking `changed` means only users who explicitly opt in get the validation error, which is a common ClickHouse pattern.

## Quote

> If we check only for `true`, this use would get an exception even without optin in. It is a common pattern in clickhouse.

## Guidance for auditors

Do not flag the `changed` check on `oauth_background_service_identity` as a bug: the default-true value must not force a service identity on users who only use token forwarding.
