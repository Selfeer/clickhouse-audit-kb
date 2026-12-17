---
id: "pr2421-mount-lease-loss-with-many-one-row-inserts-was-a-rustfs-open"
pr: 2421
pr_title: "Issue: CAS: one-row inserts with merges stopped drop the mount lease and leave replicas one row apart"
base: "antalya-26.6"
pr_state: null
title: "Mount lease loss with many one-row inserts was a RustFS open-file limit in the harness"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "issue"
components: ["cas"]
paths: []
settings: []
keywords: ["mount lease not held", "one-row inserts", "Code 210", "os error 24", "nofile", "RustFS"]
applies_to: ["antalya-26.6"]
finding_source: "issue"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2421"
responder: "DimensionWieldr"
response_url: "https://github.com/Altinity/ClickHouse/issues/2421#issuecomment-5841336950"
decided_at: "2026-09-26"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2421: Mount lease loss with many one-row inserts was a RustFS open-file limit in the harness

## Finding

Two clients inserting thousands of one-row parts with merges stopped lose the CAS mount lease (Code 210) after about 1850 parts and leave replicas one row apart.

## Developer response

Later S08 runs finished with 0 failed inserts and matching replicas. The one run that hit Code 210 had RustFS on Docker's default 1024 open-file soft limit and returned `os error 24` on mount renewal; raising `nofile` to 262144 removed it, so it was a test-harness limit, not a CAS defect.

## Quote

> RustFS was still on Docker's default soft limit of 1024 open files and returned `os error 24` on the mount renewal. Both replicas stopped at 1917 rows. That was the test harness, and it went away after `nofile` was set to 262144.

## Guidance for auditors

Before reporting CAS mount-lease loss under many small inserts, check the object store's open-file limit (`os error 24`) and ephemeral-port exhaustion in the test environment.
