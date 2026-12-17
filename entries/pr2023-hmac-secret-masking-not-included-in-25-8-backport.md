---
id: "pr2023-hmac-secret-masking-not-included-in-25-8-backport"
pr: 2023
pr_title: "Antalya 25.8: Bump to 25.8.28"
base: "antalya-25.8"
pr_state: "merged"
title: "HMAC secret masking not included in 25.8 backport"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "commit"
components: ["functions", "system-tables"]
paths: ["src/Functions/HMAC.cpp"]
settings: []
keywords: ["HMAC", "findHMACSecretArguments", "secret masking", "encrypt", "decrypt", "query_log"]
applies_to: ["antalya-25.8"]
finding_source: "commit"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2023/commits/80a1883b19a51da15cf5e75b61005d5f3f23cf52"
responder: "Algunenano"
response_url: "https://github.com/Altinity/ClickHouse/pull/2023/commits/80a1883b19a51da15cf5e75b61005d5f3f23cf52"
decided_at: "2026-06-26"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2023: HMAC secret masking not included in 25.8 backport

## Finding

The 25.8 backport of secret-argument masking does not mask `HMAC` arguments: `findHMACSecretArguments` and the HMAC test cases were removed.

## Developer response

25.8 has no `HMAC` SQL function (added later), so the HMAC cases threw `UNKNOWN_FUNCTION`; the masking this backport targets (`encrypt`/`decrypt`) still applies.

## Quote

> The 25.8 release has no `HMAC` SQL function (`src/Functions/HMAC.cpp` was added later), so the HMAC cases throw `UNKNOWN_FUNCTION`.

## Guidance for auditors

Do not flag missing HMAC secret masking on 25.8: the `HMAC` function does not exist on that branch.
