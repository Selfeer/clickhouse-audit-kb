---
id: "pr1777-authentication-chain-stops-at-first-storage-that-finds-the-u"
pr: 1777
pr_title: "Antalya 26.3: address OAuth security audit"
base: "antalya-26.3"
pr_state: "merged"
title: "Authentication chain stops at first storage that finds the user"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "audit"
components: ["token-auth", "rbac"]
paths: ["src/Access/IAccessStorage.cpp", "src/Access/MultipleAccessStorage.cpp"]
settings: []
keywords: ["H-12", "MultipleAccessStorage", "authentication chain", "Invalid credentials", "WRONG_PASSWORD"]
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

# PR #1777: Authentication chain stops at first storage that finds the user

## Finding

When the same username exists in an earlier access storage with a non-matching auth method, that storage throws `Invalid credentials` and `MultipleAccessStorage` does not consult later storages (H-12, fix reverted).

## Developer response

This is generic ClickHouse access-storage behavior that predates token-based auth and is not part of this PR's scope.

## Quote

> H-12 is out of token auth scope: this is generic behavior of ClickHouse that existed before introduction of token-based auth.

## Guidance for auditors

Do not report first-match termination in `MultipleAccessStorage::authenticate` as a token-auth defect; it is pre-existing upstream behavior.
