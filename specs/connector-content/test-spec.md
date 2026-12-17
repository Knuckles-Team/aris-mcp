# CONN-ARIS-MCP-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py` | The listings include the packaged skills, ontology and prompts. |
| T-003 | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R003` | `tests/test_ontology.py::test_every_class_reaches_a_core_class` | EPC ontology maps EPC to the canonical workflow and rolls up to core. |
| T-004 | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R004` | `tests/test_surface_contracts.py::test_skills_name_only_served_tools_and_link_to_tasks` | Skills name only served tools and write up the proven workflows. |
| T-005 | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R005` | `tests/test_surface_contracts.py::test_prompts_are_complete_agent_definitions` | Prompts are complete agent definitions. |
| T-006 | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R006` | `tests/test_surface_contracts.py::test_every_tool_is_called_by_a_contract_and_named_by_a_link` | Tool-use contracts, links, data locations and roles. |
| T-007 | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R007` | `tests/test_ontology_extends_core.py::test_attachment_roots_under_the_core_domain_entity` | The packaged Turtle roots the attached-object class under the core domain entity. |
| T-008 | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R009` | `tests/test_agent_rows.py` | The prompt `aris-process-modeler` has exactly one row and the row names only tools the prompt holds. |
| T-009 | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R010` | `tests/test_agent_rows.py` | The prompt `aris-process-operator` has exactly one row and the row names only tools the prompt holds. |
| T-010 | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R011` | `tests/test_connector_declaration.py::test_the_declaration_names_only_what_the_connector_serves` | Test: every named tool and parameter is served. |
| T-011 | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R012` | `tests/test_prompt_approval.py::test_every_prompt_waits_for_approval_on_the_destructive_tools_it_names` | — builds the real server, asserts  every audited tool carries the destructive declaration, every prompt lists the destructive tools it names for approval and states what it changes, and a prompt that drops the approval is refused. |

## Rows awaiting bound tests
- `CONN-ARIS-MCP-CONNECTOR-CONTENT-R002`: proof `tests/test_access_contracts.py::test_competency_contracts_certified`; the test carries the row's `spec` marker when it lands.

## Row test entries

- `CONN-ARIS-MCP-CONNECTOR-CONTENT-R008`: `tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical` (planned): the served surface reads byte-identical through the declaration module alone and through the aggregator's reachable modules.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-ARIS-MCP-CONNECTOR-CONTENT-R008` | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R008` (a malformed aggregator re-export refuses at the reader, naming the module and the line). | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R008` (the reader follows the aggregator's in-package imports; without the reachable modules it reads nothing rather than a partial surface). | n/a: the audit reads the package offline and holds no shared state. | n/a: the audit reads every reachable module in one run and reports all gaps at once. | n/a: the read is deterministic over the package content. | n/a: the read sets no limit and walks the package only. | n/a: the audit reads the package and holds no credentials. | n/a: the re-export is a module shape inside the package; a rollback restores the single-module declaration file. |
| `CONN-ARIS-MCP-CONNECTOR-CONTENT-R009` | n/a: the declaration is authored code | n/a: it needs only the SDK | n/a: read once at start | n/a: built whole | n/a: deterministic | n/a: bounded | n/a: it gates certification only | n/a: older SDKs never import the module |
| `CONN-ARIS-MCP-CONNECTOR-CONTENT-R012` | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R012` (a prompt that drops the approval fails the proving test) | n/a: the row changes static prompt text and one declaration; it holds no runtime state | n/a: the declaration and the prompts are read together by the proving test | n/a: reading a declaration is repeatable | n/a: the row sets no limit | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R012` (the destructive declaration is what the caller's approval rules read) | n/a: removing the row restores the prior declaration and prompt text |
| `CONN-ARIS-MCP-CONNECTOR-CONTENT-R013` | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R013` (a served tool that states no effect fails the proving test) | n/a: the row changes one declaration; it holds no runtime state | n/a: the declaration is read with the served list by the proving test | n/a: reading a declaration is repeatable | n/a: the row sets no limit | `CONN-ARIS-MCP-CONNECTOR-CONTENT-R013` (the declared effect is what the caller's approval rules read) | n/a: removing the row restores the prior declaration |
