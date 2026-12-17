---
id: "pr2315-row-number-matching-alternative-for-global-right-full-join-n"
pr: 2315
pr_title: "Fix distributed global right join"
base: "antalya-26.6"
pr_state: "merged"
title: "Row-number matching alternative for GLOBAL RIGHT/FULL JOIN not adopted"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["distributed"]
paths: []
settings: []
keywords: ["GLOBAL RIGHT JOIN", "GLOBAL FULL JOIN", "row number", "unmatched rows", "initiator"]
applies_to: ["antalya-26.6"]
finding_source: "review"
auditor: "k-morozov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2315#issuecomment-5712541556"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2315#issuecomment-5934530121"
decided_at: "2026-10-01"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2315: Row-number matching alternative for GLOBAL RIGHT/FULL JOIN not adopted

## Finding

Instead of swapping sides, the right table could be sent to shards with row numbers; shards return matched row numbers and the initiator adds unmatched rows, so only the small table travels and FULL JOIN can also run on shards.

## Developer response

The author considers the idea good but too far-reaching, since it requires extra information in shard responses; it was left for future consideration.

## Quote

> Good idea, looks too global, introduce additional information in responses from nodes. Need to think.

## Guidance for auditors

Do not report the absence of row-number-based matched-row tracking for GLOBAL RIGHT/FULL JOIN as a defect of PR 2315: it was considered and postponed.
