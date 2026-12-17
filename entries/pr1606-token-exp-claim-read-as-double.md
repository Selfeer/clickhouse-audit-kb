---
id: "pr1606-token-exp-claim-read-as-double"
pr: 1606
pr_title: "Add OAuth2 login to clickhouse-client (--login / --login=device)"
base: "antalya-26.1"
pr_state: "merged"
title: "Token exp claim read as double"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "review"
components: ["oauth", "token-auth"]
paths: ["src/Access/TokenProcessorsOpaque.cpp"]
settings: []
keywords: ["exp claim", "picojson", "double", "time_t", "token expiry"]
applies_to: ["antalya-26.1"]
finding_source: "review"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1606#discussion_r3020764152"
responder: "BorisTyshkevich"
response_url: "https://github.com/Altinity/ClickHouse/pull/1606#discussion_r3021459992"
decided_at: "2026-04-01"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1606: Token exp claim read as double

## Finding

The opaque token processor reads the `exp` claim as `double` even though `exp` is an integer number of seconds since the epoch.

## Developer response

picojson stores every JSON number as `double`, so `is<time_t>()` always fails. Reading as `double` and then casting to `time_t` is the only way to extract the value, and it is exact for integer epochs.

## Quote

> Using double is not "accidentally working" — it's the only way to extract a number from picojson. The static_cast<time_t> then truncates to integer, which is fine since the value was integer to begin with

## Guidance for auditors

Do not flag reading JWT/opaque token `exp` as `double`: picojson has only a double numeric type, and the value is cast to `time_t`.
