---
id: "pr2456-first-commit-after-v2-to-v3-upgrade-leaves-old-manifests-wit"
pr: 2456
pr_title: "Antalya 26.6: Backport of #116171 to write iceberg v3 next_seq_num and first_row_id"
base: "antalya-26.6"
pr_state: "merged"
title: "First commit after v2-to-v3 upgrade leaves old manifests without row ids"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergWrites.cpp", "src/Storages/ObjectStorage/DataLakes/Iceberg/MetadataGenerator.cpp"]
settings: []
keywords: ["row lineage", "first_row_id", "next-row-id", "v2 to v3 upgrade", "_row_id NULL", "generateManifestList"]
applies_to: ["antalya-26.6"]
finding_source: "ai-audit"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2456#issuecomment-6211456059"
responder: "subkanthi"
response_url: "https://github.com/Altinity/ClickHouse/pull/2456#issuecomment-6270673754"
decided_at: "2026-10-19"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2456: First commit after v2-to-v3 upgrade leaves old manifests without row ids

## Finding

After upgrading an Iceberg table from v2 to v3, the first ClickHouse commit copies parent manifest entries without assigning `first_row_id`, so pre-upgrade rows keep `_row_id = NULL` and `next-row-id` advances only by newly added rows, contrary to the spec.

## Developer response

The PR is only a backport; this behavior is a pre-existing bug inherited from upstream and will be fixed in a separate PR.

## Quote

> this PR is only the backport, the **Medium** is a pre-existing bug inherited from upstream that I plan to address in a separate PR

## Guidance for auditors

Do not attribute missing `first_row_id` assignment for pre-upgrade manifests after a v2-to-v3 upgrade to the 116171 backport: it is inherited upstream behavior slated for a separate fix.
