---
id: "pr1659-alter-accepts-watermark-value-that-makes-predicate-semantica"
pr: 1659
pr_title: "Antalya 26.1 - Add ALTER TABLE MODIFY SETTING support for Hybrid watermarks "
base: "antalya-26.1"
pr_state: "merged"
title: "ALTER accepts watermark value that makes predicate semantically invalid"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["distributed", "settings", "alter"]
paths: ["src/Storages/StorageDistributed.cpp"]
settings: ["hybrid_watermark_unit"]
keywords: ["hybridParam", "watermark", "MODIFY SETTING", "predicate validation", "dateDiff", "checkAlterIsPossible"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1659#issuecomment-4280950478"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1659#issuecomment-4294967040"
decided_at: "2026-04-22"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1659: ALTER accepts watermark value that makes predicate semantically invalid

## Finding

`ALTER TABLE ... MODIFY SETTING hybrid_watermark_x = 'banana'` succeeds because ALTER only checks the value parses as the declared type and does not rerun CREATE's predicate validation, so later reads fail (e.g. `dateDiff('banana', ts, now())`).

## Developer response

CREATE also accepts such values: function argument values like the `dateDiff` unit are checked only in `executeImpl`, not during DAG build with a column input, and the analyzer pass is invariant for same-typed values. Catching it would need forced constant folding at both CREATE and ALTER, with false-positive risks, so it remains a known limitation.

## Quote

> The bug the issue describes isn't specifically an ALTER bug — it's a pre-existing CREATE bug that ALTER mirrors.

## Guidance for auditors

Do not flag Hybrid watermark ALTER for accepting semantically invalid same-typed values; CREATE has the same limitation since value checks happen only at execution.
