---
id: "pr1294-exporting-outdated-parts-does-not-work-for-partition-export"
pr: 1294
pr_title: "export part - skip or throw on pending mutations and patch parts"
base: "antalya-25.8"
pr_state: "merged"
title: "Exporting outdated parts does not work for partition export"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["export-partition", "export-part"]
paths: []
settings: []
keywords: ["outdated parts", "export partition", "export part", "setting ignored"]
applies_to: ["antalya-25.8"]
finding_source: "description"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1294#issuecomment-3750716367"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1294#issuecomment-3750716367"
decided_at: "2026-01-14"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1294: Exporting outdated parts does not work for partition export

## Finding

The setting that allows exporting outdated parts works for EXPORT PART but has no effect for EXPORT PARTITION.

## Developer response

The author tested that outdated parts can be exported via part export when the setting is on, and states that it not working for partition export is expected.

## Quote

> I have also manually tested that outdated parts can be exported if the setting is set to true. It does not work for partition export, and it is expected.

## Guidance for auditors

Do not flag EXPORT PARTITION ignoring the allow-outdated-parts export setting: it is intended to apply to EXPORT PART only.
