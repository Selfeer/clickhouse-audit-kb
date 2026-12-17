---
id: "pr2290-malformed-export-descriptor-crashes-attach-startup"
pr: 2290
pr_title: "Plain merge tree partition exports"
base: "antalya-26.6"
pr_state: "merged"
title: "Malformed export descriptor crashes ATTACH / startup"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "merge-tree"]
paths: []
settings: []
keywords: ["malformed descriptor", "Poco::Ptr", "null dereference", "last_exception", "ATTACH", "startup crash"]
applies_to: ["antalya-26.6"]
finding_source: "ai-audit"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2290#issuecomment-5664302321"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2290#issuecomment-5664302321"
decided_at: "2026-09-14"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2290: Malformed export descriptor crashes ATTACH / startup

## Finding

Parsing the persisted export descriptor JSON (e.g. `json->getObject("last_exception")` followed by `getValue`) can dereference a null object on a malformed descriptor and crash ATTACH or server startup.

## Developer response

The JSON object is a `Poco::Ptr`, which performs a null check on dereference, so the cited blocks do not cause a null-pointer crash.

## Quote

> This is complaining about blocks like the below, but the json object is a Poco::Ptr, which has a null check

## Guidance for auditors

Do not flag `json->getObject(...)` dereferences in export descriptor parsing as null-pointer crashes: `Poco::Ptr` checks for null.
