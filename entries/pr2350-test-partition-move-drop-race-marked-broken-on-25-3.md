---
id: "pr2350-test-partition-move-drop-race-marked-broken-on-25-3"
pr: 2350
pr_title: "tests: mark test_partition_move_drop_race as broken"
base: "releases/25.3.14"
pr_state: "merged"
title: "test_partition_move_drop_race marked broken on 25.3"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "description"
components: ["ci", "merge-tree"]
paths: []
settings: []
keywords: ["test_partition_move_drop_race", "broken test", "25.3", "backport"]
applies_to: ["releases/25.3.14"]
finding_source: "description"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2350"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/2350"
decided_at: "2026-09-15"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2350: test_partition_move_drop_race marked broken on 25.3

## Finding

`test_partition_move_drop_race` is marked broken on 25.3 instead of being fixed.

## Developer response

Upstream backported the test to 25.3, but it needs machinery introduced in 25.8, so it always fails there.

## Quote

> It was backported to 25.3 by upstream in the commit 34cc5de43ae4. The test requires machinery introduced in 25.8 and therefore is always failing.

## Guidance for auditors

Do not flag `test_partition_move_drop_race` being broken on 25.3; it depends on 25.8 machinery.
