---
id: "pr2647-26-6-cannot-mount-a-pool-after-a-26-8-writer"
pr: 2647
pr_title: "CAS: ref-log owner Move for part renames (format generation 2)"
base: "antalya-26.8"
pr_state: "merged"
title: "26.6 cannot mount a pool after a 26.8 writer"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["cas"]
paths: []
settings: []
keywords: ["min_reader_generation", "format generation", "downgrade", "ref-log Move", "mount refused"]
applies_to: ["antalya-26.8"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2647"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2647"
decided_at: "2026-10-27"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2647: 26.6 cannot mount a pool after a 26.8 writer

## Finding

After a 26.8 writable mount raises `min_reader_generation`, 26.6.x servers refuse to mount the CAS pool.

## Developer response

Logs carrying a `Move` use format generation 2, which older readers cannot interpret, so they are deliberately refused.

## Quote

> Logs carrying a `Move` are stamped format generation 2; the pool records `min_reader_generation`, which a 26.8 writable mount raises once (26.6.x then refuses to mount).

## Guidance for auditors

Do not flag 26.6.x refusing to mount a CAS pool written by 26.8; the format generation gate is intentional.
