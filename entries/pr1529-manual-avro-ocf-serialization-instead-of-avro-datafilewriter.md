---
id: "pr1529-manual-avro-ocf-serialization-instead-of-avro-datafilewriter"
pr: 1529
pr_title: "Feature: Support TRUNCATE TABLE for Iceberg engine"
base: "antalya-26.1"
pr_state: "merged"
title: "Manual Avro OCF serialization instead of avro::DataFileWriter"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg", "formats"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergWrites.cpp"]
settings: []
keywords: ["Avro", "DataFileWriter", "OCF", "zigzag", "varint", "truncate"]
applies_to: ["antalya-26.1"]
finding_source: "review"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1529#discussion_r2994747192"
responder: "il9ue"
response_url: "https://github.com/Altinity/ClickHouse/pull/1529#discussion_r2998611551"
decided_at: "2026-03-27"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1529: Manual Avro OCF serialization instead of avro::DataFileWriter

## Finding

TRUNCATE writes Avro manifest files by hand (zigzag varint encoding, manual OCF layout) instead of using an existing Avro writer abstraction.

## Developer response

`avro::DataFileWriter` was tried first. In the vendored Avro C++ version its constructor writes the header eagerly, and setting `avro.schema` metadata afterwards corrupts the stream writer and causes a NULL dereference (a confirmed server segfault). Manual serialization avoids that bug.

## Quote

> in the vendored Avro C++ version, writeHeader() is called eagerly in the constructor committing the binary encoder state. Calling setMetadata("avro.schema", ...) post-construction corrupts StreamWriter::next_ causing a NULL dereference on close().

## Guidance for auditors

Do not suggest replacing the manual Avro OCF writing in Iceberg TRUNCATE with `avro::DataFileWriter`: the vendored library segfaults in this use.
