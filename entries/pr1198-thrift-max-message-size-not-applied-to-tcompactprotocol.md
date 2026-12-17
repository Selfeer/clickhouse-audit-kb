---
id: "pr1198-thrift-max-message-size-not-applied-to-tcompactprotocol"
pr: 1198
pr_title: "Set max message size on parquet v3 reader"
base: "antalya-25.8"
pr_state: "merged"
title: "Thrift max message size not applied to TCompactProtocol"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["parquet", "formats"]
paths: ["src/Processors/Formats/Impl/Parquet/ThriftUtil.cpp"]
settings: ["input_format_parquet_use_native_reader_v3"]
keywords: ["thrift", "TConfiguration", "maxMessageSize", "TCompactProtocol", "TMemoryBuffer", "MaxMessageSize reached"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1198#discussion_r2599900570"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1198#discussion_r2603736970"
decided_at: "2025-12-09"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1198: Thrift max message size not applied to TCompactProtocol

## Finding

A `TConfiguration` with enlarged `maxMessageSize` is passed to `TMemoryBuffer` but `TCompactProtocolT` is built with defaults; the auditor claimed Thrift enforces the limit in the protocol, so large Parquet metadata would still fail with `MaxMessageSize reached`.

## Developer response

In Thrift C++ the protocol delegates size checks to the transport: `max_message_size` only feeds `TTransport::resetConsumedMessageSize`, and `TProtocol` calls `TTransport::checkReadBytesAvailable`, so configuring the transport is sufficient.

## Quote

> As far as my understanding of TProtocol goes, it relies on TTransport for such things.

## Guidance for auditors

Do not flag `TCompactProtocolT` lacking the `TConfiguration`: Thrift enforces `maxMessageSize` in the transport (`checkReadBytesAvailable`), not the protocol.
