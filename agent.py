"""Minimal Customer Operations Agent entrypoint for live Foundry Toolbox Radar demo."""

from __future__ import annotations

from pathlib import Path
from typing import Any
import yaml


def load_toolbox(config_path: Path) -> list[dict[str, Any]]:
    """Load tool definitions from a Foundry Toolbox YAML manifest."""
    data = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    if isinstance(data, dict) and isinstance(data.get("tools"), list):
        return data["tools"]
    return []


def main() -> None:
    """Display the configured tools that the hosted agent would bind at runtime."""
    manifest = Path(__file__).parent / "toolbox.yaml"
    tools = load_toolbox(manifest)
    print(f"Loaded {len(tools)} tools from {manifest.name}:")
    for tool in tools:
        approval = "approval required" if tool.get("require_approval") else "read-only"
        print(f"  - {tool['name']} ({tool.get('authType')}, {approval})")


if __name__ == "__main__":
    main()
