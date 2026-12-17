---
id: "pr2378-antalya-protocol-version-carried-as-serverhello-name-suffix"
pr: 2378
pr_title: "Antalya 26.6: Add an Antalya-only protocol version advertised in the `ServerHello`"
base: "antalya-26.6"
pr_state: "merged"
title: "Antalya protocol version carried as ServerHello name suffix"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["distributed"]
paths: []
settings: []
keywords: ["ServerHello", "protocol version", "suffix", "Antalya protocol", "compatibility"]
applies_to: ["antalya-26.6"]
finding_source: "description"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2378"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2378"
decided_at: "2026-09-29"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2378: Antalya protocol version carried as ServerHello name suffix

## Finding

The Antalya protocol version is advertised as a suffix of the server name in `ServerHello` rather than as an upstream protocol version number.

## Developer response

This avoids consuming an upstream protocol-version slot; Antalya clients strip the suffix and cap the value, and older clients/servers remain compatible.

## Quote

> Adds an Antalya-only protocol version without consuming an upstream protocol-version slot. The server advertises it as a suffix in the `ServerHello` name

## Guidance for auditors

Do not flag the Antalya protocol version suffix in the ServerHello name as a hack; it deliberately avoids upstream version slots.
