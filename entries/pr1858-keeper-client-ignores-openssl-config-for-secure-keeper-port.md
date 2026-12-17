---
id: "pr1858-keeper-client-ignores-openssl-config-for-secure-keeper-port"
pr: 1858
pr_title: "Issue: CH keeper-client doesn't connect to secure Keeper port 9281"
base: ""
pr_state: null
title: "keeper-client ignores <openSSL> config for secure Keeper port"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "issue"
components: ["keeper"]
paths: []
settings: []
keywords: ["keeper-client", "9281", "secure port", "CERTIFICATE_VERIFY_FAILED", "openSSL", "tls-ca-file"]
applies_to: []
finding_source: "issue"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/issues/1858"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/issues/1858#issuecomment-4637840382"
decided_at: "2026-06-06"
last_verified_at: null
followup: "https://github.com/ClickHouse/ClickHouse/issues/71275"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1858: keeper-client ignores <openSSL> config for secure Keeper port

## Finding

`clickhouse keeper-client` fails to connect to the secure Keeper port 9281 with CERTIFICATE_VERIFY_FAILED.

## Developer response

Upstream `keeper-client`, unlike `clickhouse client`, does not read the `<openSSL>` config, so the CA, cert and key must be passed explicitly (`--secure --tls-ca-file ...` on 26.3+, or `SSL_CERT_FILE` with `secure://` host on older versions). The upstream fix PR was closed unmerged; it is a misconfiguration, not a fork bug.

## Quote

> The problem in ClickHouse itself is that `clickhouse keeper-client` (unlike `clickhouse client`) does not respect the config listed in `<openSSL>`.

## Guidance for auditors

Do not report `keeper-client` TLS failures on the secure Keeper port as a fork bug: pass `--tls-ca-file`/`--tls-cert-file`/`--tls-key-file` (or `SSL_CERT_FILE`) explicitly, as upstream requires.
