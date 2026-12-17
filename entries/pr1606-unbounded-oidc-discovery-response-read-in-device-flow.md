---
id: "pr1606-unbounded-oidc-discovery-response-read-in-device-flow"
pr: 1606
pr_title: "Add OAuth2 login to clickhouse-client (--login / --login=device)"
base: "antalya-26.1"
pr_state: "merged"
title: "Unbounded OIDC discovery response read in device flow"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["oauth", "token-auth", "client"]
paths: ["src/Client/OAuthProviderPolicy.cpp"]
settings: []
keywords: ["OIDC discovery", "openid-configuration", "copyToString", "unbounded", "memory exhaustion", "device flow"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1606#issuecomment-4313575887"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/1606#issuecomment-4315089176"
decided_at: "2026-04-24"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1606: Unbounded OIDC discovery response read in device flow

## Finding

Audit claimed `fetchDeviceEndpointFromIssuer` reads the `.well-known/openid-configuration` body with unbounded `copyToString`, letting a malicious issuer exhaust client memory.

## Developer response

The maintainer considered the finding non-critical for the release and postponed it to a follow-up PR.

## Quote

> these findings will be addressed in a follow up -- they are not critical for this release

## Guidance for auditors

Do not re-report the unbounded OIDC discovery body read in `OAuthProviderPolicy.cpp` as new; it is a known deferred follow-up.
