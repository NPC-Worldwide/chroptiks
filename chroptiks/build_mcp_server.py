"""
Build a standalone MCP server project from the chroptiks NPC team.

This is a thin wrapper around npcpy.npc2mcp that points at the bundled
chroptiks/npc_team directory by default.

Usage:
    python -m chroptiks.build_mcp_server ./chroptiks_mcp_server
    python -m chroptiks.build_mcp_server ./custom_server --team /path/to/team
"""

import argparse
import os
import sys
from pathlib import Path


def _default_team_path() -> str:
    """Return the path to the bundled chroptiks npc_team directory."""
    here = Path(__file__).resolve().parent
    bundled = here / "npc_team"
    if bundled.is_dir():
        return str(bundled)
    raise FileNotFoundError("Bundled chroptiks/npc_team directory not found")


def main():
    parser = argparse.ArgumentParser(
        description="Compile the chroptiks NPC team into a standalone MCP server."
    )
    parser.add_argument("output_dir", help="Directory to write the generated MCP server")
    parser.add_argument("--team", type=str, default=None, help="Path to npc_team directory")
    args = parser.parse_args()

    team_path = args.team if args.team and os.path.isdir(args.team) else _default_team_path()

    try:
        from npcpy.npc2mcp import build_project
    except ImportError as e:
        print(f"Error: npcpy is required for build_mcp_server. {e}", file=sys.stderr)
        sys.exit(1)

    build_project(team_path=team_path, output_dir=args.output_dir)


if __name__ == "__main__":
    main()
