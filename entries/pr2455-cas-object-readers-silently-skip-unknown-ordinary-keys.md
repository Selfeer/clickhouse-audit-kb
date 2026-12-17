---
id: "pr2455-cas-object-readers-silently-skip-unknown-ordinary-keys"
pr: 2455
pr_title: "CAS: drop KeyStrictness, readers skip unknown ordinary keys"
base: "antalya-26.6"
pr_state: "merged"
title: "CAS object readers silently skip unknown ordinary keys"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["cas"]
paths: []
settings: []
keywords: ["CAS", "KeyStrictness", "skipUnknown", "unknown keys", "forward compatibility", "codec"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2455/commits/a61b9a1a46bc9ecc50cc211e790b464d71f8c2bc"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2455/commits/a61b9a1a46bc9ecc50cc211e790b464d71f8c2bc"
decided_at: "2026-09-30"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2455: CAS object readers silently skip unknown ordinary keys

## Finding

CAS JSON object readers (`cas_run`, fold seal, `cas_ref_ckpt`, `cas_ref_catalog`, `cas_gc_maintenance_state`) accept and ignore unknown keys instead of rejecting them.

## Developer response

Decision-changing fields are marked with the `!` rule, so strict readers no longer protect anything; strictness only turned every optional field into a compatibility-version bump. Unknown ordinary keys are skipped via `skipUnknown` on purpose.

## Quote

> Every object is JSON with the `!` rule for decision-changing fields, so strictness has no job left, and it made any optional field ... a compatibility-version bump.

## Guidance for auditors

Do not flag CAS readers ignoring unknown ordinary JSON keys: only `!`-marked decision-changing keys must be understood.
