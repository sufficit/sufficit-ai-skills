# Health, capabilities, audit and jobs

QuePasa 5.26.1125.1212, canonical API v5.

[QuePasa API](../../SKILL.md#complete-api-reference) · [Operations](#operations)

## JSON schemas

- [Audit records, jobs, capabilities, probes and health](system-health.md)
- [Environment, authorization, connectivity and databases](system-environment.md)
- [Web server, messaging, security, queues and session routing](system-services.md)

## Operations

### `GET /api/v5/audit`

List HTTP API audit entries.

- Unversioned alias `GET /api/audit` when canonical aliases are enabled.
- Access. System administrator.
- Request. Query filters and pagination.
- HTTP 200. [`AuditPage`](system-health.md#auditpage).

### `GET /api/v5/capabilities`

Inspect features and directives for the authenticated principal.

- Unversioned alias `GET /api/capabilities` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. No request parameters.
- HTTP 200. [`Capabilities`](system-health.md#capabilities).

### `GET /api/v5/health`

Read the compatibility health report.

- Unversioned alias `GET /api/health` when canonical aliases are enabled.
- Access. Public. Some routes expose additional fields to an authenticated caller.
- Request. An authorized request can expose additional diagnostics.
- HTTP 200. [`api.HealthResponse`](system-health.md#apihealthresponse).

### `GET /api/v5/jobs`

List visible background jobs.

- Unversioned alias `GET /api/jobs` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. Query filters and pagination.
- HTTP 200. [`JobPage`](system-health.md#jobpage).

### `GET /api/v5/jobs/{id}`

Read a background job by ID.

- Unversioned alias `GET /api/jobs/{id}` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. Path id.
- HTTP 200. [`Job`](system-health.md#job).

### `GET /api/v5/livez`

Probe process liveness.

- Unversioned alias `GET /api/livez` when canonical aliases are enabled.
- Access. Public. Some routes expose additional fields to an authenticated caller.
- Request. No request parameters.
- HTTP 200. [`Probe`](system-health.md#probe).

### `GET /api/v5/readyz`

Probe readiness to accept traffic.

- Unversioned alias `GET /api/readyz` when canonical aliases are enabled.
- Access. Public. Some routes expose additional fields to an authenticated caller.
- Request. Check both HTTP status and status field.
- HTTP 200. [`Probe`](system-health.md#probe).

### `GET /api/v5/startupz`

Probe completion of gateway startup.

- Unversioned alias `GET /api/startupz` when canonical aliases are enabled.
- Access. Public. Some routes expose additional fields to an authenticated caller.
- Request. Check both HTTP status and status field.
- HTTP 200. [`Probe`](system-health.md#probe).

### `GET /api/v5/system/environment`

Read the public environment preview.

- Unversioned alias `GET /api/system/environment` when canonical aliases are enabled.
- Access. Public. Some routes expose additional fields to an authenticated caller.
- Request. No request parameters.
- HTTP 200. [`api.EnvironmentResponse`](system-health.md#apienvironmentresponse).

### `GET /api/v5/system/health`

Read gateway health and the installed version.

- Unversioned alias `GET /api/system/health` when canonical aliases are enabled.
- Access. Public. Some routes expose additional fields to an authenticated caller.
- Request. An authorized request can expose additional diagnostics.
- HTTP 200. [`api.HealthResponse`](system-health.md#apihealthresponse).

### `GET /api/v5/system/version`

Read the installed QuePasa version.

- Unversioned alias `GET /api/system/version` when canonical aliases are enabled.
- Access. Public. Some routes expose additional fields to an authenticated caller.
- Request. No request parameters.
- HTTP 200. [`Version`](system-health.md#version).

### `HEAD /api/v5/health`

Check the compatibility health endpoint without a response body.

- Unversioned alias `HEAD /api/health` when canonical aliases are enabled.
- Access. Public. Some routes expose additional fields to an authenticated caller.
- Request. No request parameters.
- HTTP 200. Empty body.

### `HEAD /api/v5/system/health`

Check gateway health without a response body.

- Unversioned alias `HEAD /api/system/health` when canonical aliases are enabled.
- Access. Public. Some routes expose additional fields to an authenticated caller.
- Request. No request parameters.
- HTTP 200. Empty body.
