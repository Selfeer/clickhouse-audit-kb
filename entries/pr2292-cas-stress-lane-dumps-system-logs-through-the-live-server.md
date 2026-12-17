---
id: "pr2292-cas-stress-lane-dumps-system-logs-through-the-live-server"
pr: 2292
pr_title: "Enable cas s3 stress"
base: "antalya-26.6"
pr_state: "merged"
title: "CAS stress lane dumps system logs through the live server"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["ci", "cas"]
paths: ["tests/ci/stress_runner.sh", "tests/ci/clickhouse_proc.py"]
settings: ["cas_gc_interval_sec"]
keywords: ["stress test", "log dump", "clickhouse-local", "readonly", "pipefail", "final.log"]
applies_to: ["antalya-26.6"]
finding_source: "qa-review"
auditor: "CarlosFelipeOR"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2292#issuecomment-5547561840"
responder: "alsugiliazova"
response_url: "https://github.com/Altinity/ClickHouse/pull/2292#issuecomment-5570592214"
decided_at: "2026-09-07"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2292: CAS stress lane dumps system logs through the live server

## Finding

The CAS stress lane dumps `query_log`/`trace_log` with the client before `stop_server` instead of using the readonly `clickhouse-local` path (`<readonly>true</readonly>` next to `<metadata_type>cas</metadata_type>`) used by other lanes; the pipeline lacks `pipefail` and its output lands in `final.log`.

## Developer response

The author agreed the readonly `clickhouse-local` dump is the right design and that the client-before-stop path is a workaround, but kept it for this PR and will switch in a follow-up.

## Quote

> Will switch the dump to the readonly `clickhouse-local` path in a follow-up.

## Guidance for auditors

Do not re-report the CAS stress lane's live-server log dump as new: switching to the readonly clickhouse-local dump is an acknowledged follow-up.
