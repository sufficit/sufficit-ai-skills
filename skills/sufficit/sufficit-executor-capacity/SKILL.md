---
name: sufficit-executor-capacity
description: Inspect and change Sufficit Run cloud environment limits and CPU/RAM profiles for personal Genius executors and Run-backed Fleet agents. Use for executor_limit_reached, cloud quota increases, and executor resizing through the Run or Fleet API.
metadata:
  version: "1.0.0"
  author: "Sufficit"
---

# Sufficit executor capacity

Identify the requested resource before writing. An account ceiling controls how many Run environments count against the owner, including suspended environments. An executor profile controls CPU and RAM for one environment. A Fleet mission concurrency limit is a separate setting.

Resolve the owner, workspace, or Fleet context and agent from the authenticated inventory. Match stable IDs. Use the display name to find candidates and clarify only when the target remains ambiguous. Check the current limit and profile before interpreting a request to increase or double capacity. If no fixed profile meets the requested resources, report the available profile and ask before applying an approximation.

## Personal Genius executors and account ceilings

Use the Sufficit Run administrator API at `https://publish.run.sufficit.com.br`. Its administrator routes require an authenticated Identity principal with the `administrator` role. Use an approved HTTP client that supplies the operator's Run credential privately. The generic Genius `fetch` host list does not automatically attach credentials to Run, and the corporate API discovery covers a different API. When an authenticated Run client is unavailable, record that blocker. Keep tokens outside prompts, command output, and reports.

- **Owner ceiling.** Read `GET /api/v1/admin/owner-limits`. Locate the verified owner's `ownerFingerprint` and read `active`, `limit`, `override`, and `maximum`. Send `PUT /api/v1/admin/owner-limits/{ownerFingerprint}` with `{"limit":50,"reason":"Allow more cloud environments"}`, using the authorized target rather than the example number. An explicit `null` restores the default. Zero removes the ceiling, so reserve it for an explicit request. Re-read the list and report the effective limit and counted environments.
- **Personal executor profile.** Read `GET /api/v1/admin/executors` and select the workspace by its ID and owner. Use the returned `namespace` in `PUT /api/v1/admin/executors/{namespace}/tier`. Send `tier`, `expectedTier` from the observed profile, and `reason`. The administrative `standard-large` profile has a limit of 4 vCPU and 4 GiB. On `409 executor_not_idle`, wait for idle before retrying if the user wants the change applied. On `executor_tier_changed`, re-read and assess the requested change against the new profile. Re-read the executor. A suspended executor uses its selected profile on its next start.

These operations change limits. Retrying a failed migration, retiring an environment, and removing data are separate actions. Read the [Run executor contract](https://github.com/sufficit/sufficit-services-run/blob/main/EXECUTOR-CONTRACT.md) for the full payload and state definitions.

## Run-backed Fleet agents

In Genius, search for `executor capacity` with `fleet_api_docs` and inspect the returned operation IDs and schemas. Invoke them as the signed-in user through `fleet_api_call`. An API client outside Genius can use the [live Fleet OpenAPI](https://fleet.sufficit.com.br/swagger/v1/swagger.json). Infrastructure permission and access to the selected context are both required.

1. Read `GET /api/fleet/v1/agents/executor/capacity?contextId={contextId}&id={agentId}`. Record the revision and any pending request. The tier is the last profile verified by Fleet and may be `null` for an unobserved binding. For a relative change that depends on a verified baseline, use authorized Run inventory or establish the baseline with the operator before writing.
2. Send `PUT` to the same route with `revision`, a new UUID `requestId`, `reason`, and `tier`. Available service profiles are `standard`, `code`, and `standard-large` (4 vCPU, 4 GiB). Set `expectedTier` when the request depends on a known starting profile. With that field omitted, the controller records the initial Run profile before writing.
3. Treat HTTP 202 as acceptance. Poll GET for the same request ID until `verified` or `refused`. A verified suspended executor applies the profile on resume. If the PUT response was lost, check current status before resending an identical request with the same ID and body. A stale revision requires a new read and reassessment.

Report the applied profile and resources after verification, or the observed pending or refused state. The [public Fleet guide](https://wiki.sufficit.com.br/Sufficit/Fleet/#capacidade-do-executor-de-um-agente) describes the user-facing flow.
