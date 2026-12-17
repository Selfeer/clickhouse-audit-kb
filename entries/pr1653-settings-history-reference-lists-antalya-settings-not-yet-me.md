---
id: "pr1653-settings-history-reference-lists-antalya-settings-not-yet-me"
pr: 1653
pr_title: "[Before forward-ports] Antalya 26.3: patch for SettingsChangesHistory"
base: "antalya-26.3"
pr_state: "merged"
title: "Settings history reference lists Antalya settings not yet merged"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["settings", "ci"]
paths: ["tests/queries/0_stateless/02995_settings_26_1_6_20001_antalya.tsv"]
settings: ["object_storage_cluster"]
keywords: ["SettingsChangesHistory", "02995", "reference tsv", "forward-port", "extra settings"]
applies_to: ["antalya-26.3"]
finding_source: "review"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1653#discussion_r3092028694"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/1653#discussion_r3093455190"
decided_at: "2026-04-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1653: Settings history reference lists Antalya settings not yet merged

## Finding

The `02995_settings_*_antalya.tsv` reference lists Antalya-only settings such as `object_storage_cluster` before the features that add them are forward-ported.

## Developer response

The test compares the server's settings against the file, not the other way around, so extra entries for settings that do not exist yet are harmless.

## Quote

> A setting in CH is compared against this file, not the other way around. So it is fine to have some unincluded extra.

## Guidance for auditors

Do not flag extra Antalya settings in the `02995_settings_*` reference TSV that the build does not have yet: the check only verifies that server settings appear in the file.
