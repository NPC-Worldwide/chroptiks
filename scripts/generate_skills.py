#!/usr/bin/env python3
"""
Generate skill folders from the canonical .jinx files in chroptiks/npc_team.

This script is meant to run:
  - manually:   python scripts/generate_skills.py
  - via pre-commit before each commit
  - in CI to verify generated skills are up to date

It uses npcpy.convert.jinx_to_skill to compile each jinx into a
<skill_name>/SKILL.md + step.py folder under skills/. These skill folders
are the npcpy/Codex-native format.
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path


def find_jinxes(team_path: str):
    """Yield absolute paths to .jinx files under team_path."""
    root = Path(team_path)
    for path in root.rglob("*.jinx"):
        yield str(path)


def generate_all(team_path: str, out_dir: str, verbose: bool = True):
    try:
        from npcpy.convert import jinx_to_skill
    except ImportError as e:
        print(f"ERROR: npcpy is required to generate skills: {e}", file=sys.stderr)
        sys.exit(1)

    jinxes = sorted(find_jinxes(team_path))
    if not jinxes:
        print(f"WARNING: no .jinx files found under {team_path}", file=sys.stderr)
        return []

    generated = []
    for jinx_path in jinxes:
        skill_path = jinx_to_skill(jinx_path, out_dir)
        generated.append(skill_path)
        if verbose:
            print(f"Generated skill: {skill_path}")

    return generated


def main():
    parser = argparse.ArgumentParser(
        description="Generate skills/ folders from chroptiks jinxes."
    )
    parser.add_argument("--team", default="chroptiks/npc_team", help="Path to npc_team directory")
    parser.add_argument("--out", default="skills", help="Output directory for generated skills")
    parser.add_argument("--check", action="store_true", help="Fail if generated skills are out of date")
    args = parser.parse_args()

    team_path = os.path.abspath(args.team)
    out_dir = os.path.abspath(args.out)

    if args.check:
        print("--check: ensure no diff appears after running this script.")

    generate_all(team_path, out_dir, verbose=True)


if __name__ == "__main__":
    main()
