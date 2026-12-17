---
id: "pr2378-antalya-wire-features-use-a-separate-protocol-counter-instea"
pr: 2378
pr_title: "Antalya 26.6: Add an Antalya-only protocol version advertised in the `ServerHello`"
base: "antalya-26.6"
pr_state: "merged"
title: "Antalya wire features use a separate protocol counter instead of DBMS_TCP_PROTOCOL_VERSION"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["protocol", "distributed"]
paths: []
settings: []
keywords: ["DBMS_ANTALYA_PROTOCOL_VERSION", "DBMS_TCP_PROTOCOL_VERSION", "protocol version", "ServerHello", "rebase"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2378/commits/4ab65aef5baddda8d80061dce966e3d65d3f09af"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2378/commits/4ab65aef5baddda8d80061dce966e3d65d3f09af"
decided_at: "2026-09-15"
last_verified_at: null
followup: null
documented_in: "docs/en/antalya/protocol.md"
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2378: Antalya wire features use a separate protocol counter instead of DBMS_TCP_PROTOCOL_VERSION

## Finding

Antalya-only wire features are gated by a separate `DBMS_ANTALYA_PROTOCOL_VERSION` counter in its own header instead of bumping `DBMS_TCP_PROTOCOL_VERSION` / `DBMS_CLUSTER_PROCESSING_PROTOCOL_VERSION`.

## Developer response

Antalya rebases onto every upstream release; a slot taken in the upstream counters gets renumbered by the next rebase, so the same number would mean different things in two shipped builds. A counter in a number space upstream cannot reach avoids that.

## Quote

> An Antalya-only change that takes a slot in `DBMS_TCP_PROTOCOL_VERSION` or `DBMS_CLUSTER_PROCESSING_PROTOCOL_VERSION` is renumbered by the next rebase, so the same number comes to mean two different things in two shipped builds.

## Guidance for auditors

Do not ask Antalya-only wire changes to bump `DBMS_TCP_PROTOCOL_VERSION`: they must use `DBMS_ANTALYA_PROTOCOL_VERSION`.
