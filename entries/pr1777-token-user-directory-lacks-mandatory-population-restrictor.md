---
id: "pr1777-token-user-directory-lacks-mandatory-population-restrictor"
pr: 1777
pr_title: "Antalya 26.3: address OAuth security audit"
base: "antalya-26.3"
pr_state: "merged"
title: "Token user directory lacks mandatory population restrictor"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["token-auth", "oauth", "rbac"]
paths: ["src/Access/TokenAccessStorage.cpp"]
settings: []
keywords: ["H-11", "TokenAccessStorage", "auto-provisioning", "roles_filter", "population restrictor", "IdP"]
applies_to: ["antalya-26.3"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1777#issuecomment-4510311808"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/1777#issuecomment-4510554700"
decided_at: "2026-05-21"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1777: Token user directory lacks mandatory population restrictor

## Finding

`TokenAccessStorage` requires only `processor`; `roles_filter` and `networks` are optional, so broad IdP populations can be auto-provisioned (H-11, fix reverted).

## Developer response

User admission is meant to be managed on the IdP side, which is the purpose of token-based auth; users who should be restricted can simply be granted no roles.

## Quote

> User management shall happen on the IdP side -- this is actually the main purpose of token-based auth. If you really need to limit some users -- do not grant them any roles.

## Guidance for auditors

Do not require a mandatory admission restrictor for the token user directory; population control is delegated to the IdP and role grants.
