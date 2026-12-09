---
name: sufficit-executor-capacity
description: Inspect and change Sufficit Run account ceilings, individual CPU, RAM and persistent disk limits for personal Genius executors, and capacity profiles for Run-backed Fleet agents.
metadata:
  version: "1.1.0"
  author: "Sufficit"
---

# Sufficit executor capacity

Identify the requested resource before writing. An account ceiling controls how many Run environments count against the owner, including suspended environments. An executor profile sets CPU and RAM defaults for one environment. An individual override changes a selected resource for that executor. A Fleet mission concurrency limit is a separate setting.

Resolve the owner, workspace, or Fleet context and agent from the authenticated inventory. Match stable IDs. Use the display name to find candidates and clarify only when the target remains ambiguous. Check the current effective configuration before interpreting a request to increase or double capacity. Use an individual override when the request targets only CPU, RAM or disk. For a Fleet profile change without an exact fit, confirm any approximation before applying it.

## Run authentication

Use the Sufficit Run API at `https://publish.run.sufficit.com.br` with a Sufficit Identity token. Request the `roles` scope when the operation checks roles. Use an approved HTTP client that supplies the operator's Run credential privately. The generic Genius `fetch` host list does not automatically attach credentials to Run, and the corporate API discovery covers a different API. When an authenticated Run client is unavailable, record that blocker. Keep tokens outside prompts, command output, and reports.

## Individual resources for a personal Genius executor

Use `GET /api/v1/executors/{workspaceId}/resources` to read the workspace's `revision`, `overrides`, configured CPU and RAM, and persistent disk. A `manager` or `administrator` can write to this route for an owned or explicitly shared executor. Send `PUT` with `expectedRevision` from the read, an audit `reason` and only the requested fields in `changes`.

```json
{"changes":{"memoryGiB":8},"expectedRevision":"<revision from GET>","reason":"Compile the simulator"}
```

- `memoryGiB` sets a RAM limit from 1 to 32 GiB. `cpuMillis` sets a CPU limit from 100 to 8000 millicores. For either field, `null` restores the tier default. The tier reservation is capped at the selected limit.
- `storageGiB` grows the persistent `/data` PVC to 10–256 GiB when its StorageClass allows expansion. The current size is the lower bound for that disk. Disk-only growth keeps an active pod running. A suspended executor applies the change on its next start.
- Unspecified fields retain their values. Individual overrides persist after suspend, resume, and tier changes. Changing CPU or RAM on a running executor requires idleness when the adjustment recreates the pod.
- On `409 executor_resources_changed`, read again and reassess before writing. On `409 executor_not_idle`, wait for idleness if the user wants the change applied. On `503 executor_storage_quota_pending`, read the current state and retry the same request while the original target remains valid. If context capacity is exceeded, report the shortfall returned by Run.
- Verify with GET. For disk, distinguish `storageRequested` from the `storageCapacity` confirmed by the PVC. Use the executor status to follow a pod replacement and report changes deferred until the next start.

## Personal tiers and account ceilings

The scoped `GET /api/v1/executors/{workspaceId}/tier` returns the current tier and resources. A manager or administrator with access to the executor can switch between `build` and `build-large` using `PUT` with `tier`, `expectedTier` and `reason`. Their default RAM limits are 4 and 8 GiB respectively, with the same CPU limits. Existing individual overrides still take precedence.

The following global administrative routes require the `administrator` role.

- **Owner ceiling.** Read `GET /api/v1/admin/owner-limits`. Locate the verified owner's `ownerFingerprint` and read `active`, `limit`, `override`, and `maximum`. Send `PUT /api/v1/admin/owner-limits/{ownerFingerprint}` with `{"limit":50,"reason":"Allow more cloud environments"}`, using the authorized target rather than the example number. An explicit `null` restores the default. Zero removes the ceiling, so reserve it for an explicit request. Re-read the list and report the effective limit and counted environments.
- **Personal executor profile.** Read `GET /api/v1/admin/executors` and select the workspace by its ID and owner. Use the returned `namespace` in `PUT /api/v1/admin/executors/{namespace}/tier`. Send `tier`, `expectedTier` from the observed profile, and `reason`. The administrative `standard-large` profile has a limit of 4 vCPU and 4 GiB. On `409 executor_not_idle`, wait for idle before retrying if the user wants the change applied. On `executor_tier_changed`, re-read and assess the requested change against the new profile. Re-read the executor. A suspended executor uses its selected profile on its next start.

These operations change limits. Retrying a failed migration, retiring an environment, and removing data are separate actions. Read the [Run executor contract](https://github.com/sufficit/sufficit-services-run/blob/main/EXECUTOR-CONTRACT.md) for the full payload and state definitions.

## Run-backed Fleet agents

In Genius, search for `executor capacity` with `fleet_api_docs` and inspect the returned operation IDs and schemas. Invoke them as the signed-in user through `fleet_api_call`. An API client outside Genius can use the [live Fleet OpenAPI](https://fleet.sufficit.com.br/swagger/v1/swagger.json). Infrastructure permission and access to the selected context are both required.

1. Read `GET /api/fleet/v1/agents/executor/capacity?contextId={contextId}&id={agentId}`. Record the revision and any pending request. The tier is the last profile verified by Fleet and may be `null` for an unobserved binding. For a relative change that depends on a verified baseline, use authorized Run inventory or establish the baseline with the operator before writing.
2. Send `PUT` to the same route with `revision`, a new UUID `requestId`, `reason`, and `tier`. Available service profiles are `standard`, `code`, and `standard-large` (4 vCPU, 4 GiB). Set `expectedTier` when the request depends on a known starting profile. With that field omitted, the controller records the initial Run profile before writing.
3. Treat HTTP 202 as acceptance. Poll GET for the same request ID until `verified` or `refused`. A verified suspended executor applies the profile on resume. If the PUT response was lost, check current status before resending an identical request with the same ID and body. A stale revision requires a new read and reassessment.

Report the applied profile and resources after verification, or the observed pending or refused state. The [public Fleet guide](https://wiki.sufficit.com.br/Sufficit/Fleet/#capacidade-do-executor-de-um-agente) describes the user-facing flow.
