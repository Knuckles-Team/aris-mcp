# ARIS

Connects ARIS to list EPC process models, read model objects and connections, and import or export models as AML.

**Ask your agent**

- Which process models are available in ARIS?
- What objects and connections does this model contain?
- Which attributes are set on this model?

**Use it through Arbora.** Connect your assistant once with `arbora plugin install --harness <your harness>`,
then ask in plain words, or look for its tools with `find(intent="ARIS tools")`. [How to use Arbora](/use/).

**Install it on its own**

```
pip install aris-mcp
```

**What needs your approval.** Anything that changes data asks first, for example `aris_import_aml`, `aris_import_canonical_workflow`, `aris_ingest_model_export`, `aris_ingest_model_graph`.

## Overview

`aris-mcp` wraps the [Software AG ARIS](https://www.softwareag.com/en_corporate/platform/aris.html)
REST API with typed, deterministic MCP tools and a Pydantic AI agent. It provides:

- **`ArisApi`** — a granular `requests`-based REST facade covering model inventory,
  per-model EPC objects (functions / events / rule operators), control-flow
  connections, and attribute read/write surfaces of the ARIS API.
- **A FastMCP tool surface** with one typed tool per operation: model inventory,
  EPC structure, attribute read and gated write, AML import/export, conversion
  between EPC and the canonical workflow, and knowledge-graph ingest, over a live
  tenant, a directory of AML exports or the bundled fixture repository.
- **A Pydantic AI agent** (`aris-agent`) that drives the MCP tools for autonomous
  ARIS process-model exploration and Knowledge-Graph enrichment.

The server remains inactive when credentials are absent and connects to any ARIS
tenant (ARIS Connect / ARIS Enterprise / ARIS Cloud) over its REST API.

## Explore the documentation

<div class="grid cards" markdown>

- :material-rocket-start: **[Installation](installation.md)** — pip, source, extras, and the prebuilt Docker image.
- :material-server-network: **[Deployment](deployment.md)** — run the MCP and agent servers, Docker Compose, Caddy + ARIS.
- :material-console: **[Usage](usage.md)** — the MCP tools, the `ArisApi` client, and the CLI.
- :material-database-cog: **[Backing Platform](platform.md)** — connect to an ARIS tenant.
- :material-sitemap: **[Architecture](overview.md)** — the layered API / MCP / agent design.
- :material-tag-multiple: **[Concepts](concepts.md)** — the `CONCEPT:ARIS-*` registry.

</div>

## Quick start

```bash
pip install "aris-mcp[mcp]"
aris-mcp                       # stdio MCP server (default transport)
```

Connect it to an ARIS tenant:

```bash
export ARIS_API_BASE=http://your-aris/abs/api
export ARIS_TOKEN=your-api-token
aris-mcp --transport streamable-http --host 0.0.0.0 --port 8000
```

See **[Installation](installation.md)** and **[Deployment](deployment.md)** for the
full matrix (PyPI extras, Docker image, all transports, reverse proxy, DNS).

## Spec delivery

[Spec delivery dashboard](spec-delivery/). No owned specs are recorded yet.
Missing requirement and code mappings remain unknown.
