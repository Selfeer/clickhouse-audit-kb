---
id: "pr1414-json-looking-file-paths-interpreted-as-control-commands"
pr: 1414
pr_title: "26.1 Antalya port - improvements for cluster requests"
base: "antalya-26.1"
pr_state: "merged"
title: "JSON-looking file paths interpreted as control commands"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "swarm"]
paths: ["src/Interpreters/ClusterFunctionReadTask.cpp"]
settings: []
keywords: ["CommandInTaskResponse", "JSON path", "control command", "protocol", "task response", "RelativePathWithMetadata"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "CarlosFelipeOR"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1414#issuecomment-4009305244"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1414#issuecomment-4012164667"
decided_at: "2026-03-06"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1414: JSON-looking file paths interpreted as control commands

## Finding

AI audit rated Medium: `RelativePathWithMetadata::CommandInTaskResponse` parses any JSON-shaped task path as a control command, so valid object keys that look like JSON can be misparsed and dropped as empty paths.

## Developer response

Embedding JSON in the path is a deliberate compromise: extending the wire protocol only in Antalya would conflict with future upstream protocol changes, so the JSON hack is used to pass extra info to nodes.

## Quote

> it's a compromise. We can't extend protocol only in Antalya branch because it produces conflicts with future versions when upstream extends protocol by different way. So this JSON is a dirty hack

## Guidance for auditors

Do not flag JSON-in-path command encoding in cluster task responses as a defect: it is an intentional workaround to avoid diverging from the upstream protocol.
