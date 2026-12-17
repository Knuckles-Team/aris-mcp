# ARIS

[Pages](https://knuckles-team.github.io/aris-mcp/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=aris-mcp) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/aris-mcp)](https://pypi.org/project/aris-mcp/) [![License](https://img.shields.io/pypi/l/aris-mcp)](LICENSE) [![CI](https://github.com/Knuckles-Team/aris-mcp/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/aris-mcp/actions/workflows/connector.yml)

Browse the process models in an ARIS repository, read and export them as AML, and load them into the knowledge graph.

## What you can ask

- List the process models in the repository and show me the objects on the order-to-cash model.
- Export the purchase approval model as AML and convert it to a workflow.
- Add a description attribute to this model, and ingest the whole inventory into the knowledge graph.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="ARIS tools")`. Arbora serves this connector as the fleet server `aris-mcp`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `aris-mcp`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install aris-mcp
aris-mcp --transport stdio
```

## Example

Reports whether the repository comes from a live tenant, a folder of AML files or the bundled sample; nothing changes.

```python
act(
    op="fleet.call",
    params={
        "server": "aris-mcp",
        "tool": "aris_get_source_status",
        "arguments": {},
    },
)
```

## Tools by purpose

15 tools; 9 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Source | Report where the ARIS repository comes from. | none |
| Browse models | List models, read one model and its attributes, and list its objects and connections. | none |
| Write attributes | Change attributes on a model or an object of a live tenant, only when writes are enabled. | `aris_set_model_attributes`, `aris_set_object_attributes` |
| Knowledge graph | Load the model inventory, one model with its objects, or a raw model export into the knowledge graph. | `aris_ingest_model_export`, `aris_ingest_model_graph`, `aris_ingest_model_inventory` |
| AML import and export | Read an AML export into records, or export one model as AML text. | `aris_import_aml` |
| Canonical workflow | Convert an EPC model to a canonical workflow, or a workflow back to EPC records and AML. | none |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `ARIS_API_BASE` | no | Base URL of your ARIS tenant for live use; without it the connector reads AML files or the bundled sample. |
| `ARIS_REPOSITORY_DIR` | no | A folder of AML exports to serve, or the word fixture for the bundled sample repository. |
| `ARIS_TENANT` | no | Tenant name on a live ARIS server. |
| `ARIS_CLIENT_ID` | no | OAuth client id for a live tenant. |
| `ARIS_CLIENT_SECRET` | no | OAuth client secret for a live tenant. |
| `ARIS_ENABLE_WRITE` | no | Set to true to allow attribute writes on a live tenant; off by default. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
