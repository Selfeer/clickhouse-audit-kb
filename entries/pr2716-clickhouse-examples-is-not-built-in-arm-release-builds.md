---
id: "pr2716-clickhouse-examples-is-not-built-in-arm-release-builds"
pr: 2716
pr_title: "Antalya 26.8 - ThinLTO link cache"
base: "antalya-26.8"
pr_state: "merged"
title: "clickhouse-examples is not built in ARM release builds"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["ci", "build"]
paths: []
settings: []
keywords: ["clickhouse-examples", "arm_release", "ThinLTO", "link slots", "Parser memory check"]
applies_to: ["antalya-26.8"]
finding_source: "commit"
auditor: "strtgbb"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2716/commits/0d136eafa537f8101929d362e6bdc65712562378"
responder: "strtgbb"
response_url: "https://github.com/Altinity/ClickHouse/pull/2716/commits/0d136eafa537f8101929d362e6bdc65712562378"
decided_at: "2026-11-03"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2716: clickhouse-examples is not built in ARM release builds

## Finding

ARM release builds no longer build the `clickhouse-examples` target.

## Developer response

Nothing in Altinity CI uses it (its only consumer, `Parser memory check`, is disabled), and building it occupied ThinLTO link slots, delaying the main binary link by tens of minutes.

## Quote

> Nothing in Altinity CI uses it: its only consumer, `Parser memory check`, is disabled and compares against a master binary on the upstream bucket.

## Guidance for auditors

Do not flag the missing `clickhouse-examples` target in ARM release builds: it was removed on purpose to free ThinLTO link slots.
