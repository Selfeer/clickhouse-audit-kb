---
id: "pr2989-experimental-transactions-shared-keeper-tail-ptr-ahead-of-a"
pr: 2989
pr_title: "Issue: Antalya-26.8 - Transactions: nodes sharing one Keeper transaction log throw LOGICAL_ERROR \"Got unexpected tail_ptr\"; sanitizer builds abort"
base: "antalya-26.8"
pr_state: null
title: "Experimental transactions: shared Keeper tail_ptr ahead of a node's oldest snapshot throws LOGICAL_ERROR"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "issue"
components: ["transactions", "keeper"]
paths: []
settings: ["allow_experimental_transactions"]
keywords: ["tail_ptr", "Got unexpected tail_ptr", "transaction log", "LOGICAL_ERROR", "atomic_insert", "oldest snapshot"]
applies_to: ["antalya-26.8"]
finding_source: "issue"
auditor: "CarlosFelipeOR"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2989"
responder: "CarlosFelipeOR"
response_url: "https://github.com/Altinity/ClickHouse/issues/2989#issuecomment-7518346864"
decided_at: "2026-12-08"
last_verified_at: null
followup: "https://github.com/ClickHouse/ClickHouse/pull/117822"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2989: Experimental transactions: shared Keeper tail_ptr ahead of a node's oldest snapshot throws LOGICAL_ERROR

## Finding

With `allow_experimental_transactions`, a node with no running transactions advances the shared `/clickhouse/txn/tail_ptr` past another node's oldest open snapshot, so that node throws LOGICAL_ERROR "Got unexpected tail_ptr" and sanitizer/debug builds abort.

## Developer response

The bug only affects an experimental feature, is not a 26.8 regression, and reproduces on Antalya 25.8 and upstream 26.3/26.8 LTS. Upstream removed this code in the transaction log redesign (ClickHouse#117822), which is not backported to 26.8, so the fix arrives with Antalya versions based on 26.11 or later.

## Quote

> This only affects `allow_experimental_transactions`, an experimental feature, and it is not a 26.8 regression. The bug reproduces with the same steps since at least Antalya 25.8, and also on upstream 26.3 and 26.8 LTS

## Guidance for auditors

Do not report the experimental-transactions `tail_ptr` LOGICAL_ERROR on antalya-26.8 or older as a fork regression: it is upstream behavior fixed only in 26.11+ by the transaction log redesign.
