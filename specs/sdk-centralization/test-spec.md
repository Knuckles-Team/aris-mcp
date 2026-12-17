# CONN-ARIS-MCP-SDK-CENTRALIZATION — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Level | Setup and input | Expected observation | Evidence |
|---|---|---|---|---|---|
| T-001 | `CONN-ARIS-MCP-SDK-CENTRALIZATION-R001` | Unit | Every child row. | See each child. |  |
| T-002 | `CONN-ARIS-MCP-SDK-CENTRALIZATION-R001.1` | Unit | `tests/test_sdk_transport.py::test_client_is_governed_and_sends_bearer_auth` | The session is an SDK client with bearer auth and the package imports no `requests`. |  |
| T-003 | `CONN-ARIS-MCP-SDK-CENTRALIZATION-R001.2` | Unit | `tests/test_auth.py::test_oauth_token_fetch_uses_resolved_tls_profile` | The token client is built with the resolved profile. |  |
| T-004 | `CONN-ARIS-MCP-SDK-CENTRALIZATION-R001.3` | Unit | `tests/test_sdk_transport.py::test_request_shapes_are_unchanged` | A request sends its JSON body and an error status raises as before. |  |
| T-005 | `CONN-ARIS-MCP-SDK-CENTRALIZATION-R001.4` | Unit | `tests/test_sdk_transport.py::test_dependencies_come_from_the_sdk` | `pyproject.toml` has no `requests` pin and the SDK floor is `0.3.11` or later. |  |

## Adoption of scion-sdk 0.10.0 (`CONN-ARIS-MCP-SDK-CENTRALIZATION-R002`)

| Requirement | Test | Observation |
|---|---|---|
| `CONN-ARIS-MCP-SDK-CENTRALIZATION-R002` | `tests/test_scion_sdk_0_10_imports.py::test_every_scion_sdk_import_resolves_on_the_pinned_release` | Every `scion_sdk` import resolves on the pinned release; a removed path fails the test. |

## Row test entries

- `CONN-ARIS-MCP-SDK-CENTRALIZATION-R003`: `tests/test_scion_sdk_served.py::test_the_installed_scion_sdk_satisfies_every_declared_requirement` — reads every scion-sdk requirement from pyproject.toml, asserts the installed scion-sdk satisfies each, and drives the SDK RefusalError the served refusals ride on.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-ARIS-MCP-SDK-CENTRALIZATION-R003` | n/a: the row reads a manifest and the installed distribution, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: an unsatisfied requirement fails the bound test whole | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-ARIS-MCP-SDK-CENTRALIZATION-R003` (the bound test fails when the installed scion-sdk leaves a declared range) |
