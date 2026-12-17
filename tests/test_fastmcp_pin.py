"""The fastmcp-slim override admits 4.2 (CONN-ARIS-MCP-SDK-CENTRALIZATION-R004)."""

from __future__ import annotations

import tomllib
from pathlib import Path

from packaging.requirements import Requirement


def test_the_fastmcp_override_admits_the_release_with_skills_provider() -> None:
    data = tomllib.loads((Path(__file__).resolve().parents[1] / "pyproject.toml").read_text())
    overrides = [Requirement(r) for r in data["tool"]["uv"]["override-dependencies"]]
    (slim,) = [r for r in overrides if r.name == "fastmcp-slim"]
    assert slim.specifier.contains("4.2.0")
