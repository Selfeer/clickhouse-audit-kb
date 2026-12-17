---
id: "pr1897-iceberg-rejects-decimal-precision-above-38-on-purpose"
pr: 1897
pr_title: "Issue: Creating Iceberg table with decimal column is not supported"
base: ""
pr_state: null
title: "Iceberg rejects Decimal precision above 38 on purpose"
verdict: "expected"
status: "active"
agreed: true
source_kind: "issue"
components: ["iceberg"]
paths: []
settings: []
keywords: ["Decimal", "precision 38", "Decimal256", "Iceberg decimal", "BAD_ARGUMENTS", "CREATE TABLE Iceberg"]
applies_to: []
finding_source: "issue"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/issues/1897"
responder: "DimensionWieldr"
response_url: "https://github.com/Altinity/ClickHouse/issues/1897#issuecomment-7496772241"
decided_at: "2026-12-07"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1897: Iceberg rejects Decimal precision above 38 on purpose

## Finding

Creating an Iceberg table with a Decimal column fails with `Unsupported type for iceberg`; on 26.8 `Decimal(76, 18)` is still rejected with `Iceberg decimal type supports precision up to 38`.

## Developer response

Decimal up to precision 38 works in 26.8.39; precision above 38 is rejected deliberately because the Iceberg spec limits decimal precision to 38.

## Quote

> Also works on my end. Noting that decimal precision above 38 is rejected (on purpose).

## Guidance for auditors

Do not report BAD_ARGUMENTS for Iceberg Decimal columns with precision above 38: the limit is intentional.
