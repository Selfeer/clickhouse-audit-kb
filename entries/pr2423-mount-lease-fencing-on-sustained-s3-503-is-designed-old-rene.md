---
id: "pr2423-mount-lease-fencing-on-sustained-s3-503-is-designed-old-rene"
pr: 2423
pr_title: "Issue: CAS: a sustained S3 503 drops the mount lease without a renewal-failure log"
base: "antalya-26.6"
pr_state: null
title: "Mount lease fencing on sustained S3 503 is designed; old renewal log lines were removed"
verdict: "expected"
status: "active"
agreed: true
source_kind: "issue"
components: ["cas"]
paths: []
settings: ["mount_lease_ttl_ms", "mount_renew_period_ms"]
keywords: ["mount lease", "Code 210", "503", "CasMountLeaseRenewer", "watermark_renew", "fenced after"]
applies_to: ["antalya-26.6"]
finding_source: "issue"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2423"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/issues/2423#issuecomment-5812271867"
decided_at: "2026-09-24"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2423: Mount lease fencing on sustained S3 503 is designed; old renewal log lines were removed

## Finding

A sustained S3 503 on PUT/POST drops the CAS mount lease (Code 210 mount lease not held) without logging `CasMountLeaseKeeper` renewal-failure lines such as `background renewal failed transiently`.

## Developer response

Lease renewal is an S3 PUT, so if every PUT fails past the 30 s TTL the lease must fence, and Code 210 followed by recovery is the designed behavior. The searched log lines were removed before 26.6.4; the renewer now logs under `CasMountLeaseRenewer` (`fenced after ...`, `recovered after ...`) and writes `watermark_renew` to `system.cas_log`. An 8 s fault may miss the 10 s renew beat entirely.

## Quote

> Lease renewal is an S3 PUT. If every PUT fails for 40 seconds, the lease cannot be renewed and must fence after the 30-second TTL.

## Guidance for auditors

Do not report mount-lease loss under an S3 outage longer than the lease TTL, or the absence of `CasMountLeaseKeeper` log lines, as bugs: fencing is designed and renewal is logged by `CasMountLeaseRenewer` and `system.cas_log`.
