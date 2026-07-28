import json
import os

import matplotlib
import numpy as np
import pytest

matplotlib.use("Agg")

npcpy = pytest.importorskip("npcpy")

from npcpy.npc_compiler import Team

TEAM_PATH = os.path.join(os.path.dirname(__file__), "..", "chroptiks", "npc_team")


def test_team_loads():
    team = Team(team_path=TEAM_PATH)
    assert "chroptiks" in team.npcs
    assert len(team.jinxes_dict) >= 8


def test_hist1d_jinx(tmp_path):
    team = Team(team_path=TEAM_PATH)
    npc = team.npcs["chroptiks"]

    x = np.random.randn(100).tolist()
    out_path = tmp_path / "hist1d.png"
    result = npc.jinxes_dict["hist1d_plot"].execute(
        input_values={
            "data_json": json.dumps(x),
            "kwargs_json": json.dumps({"bins": 15, "xlabel": "X", "ylabel": "N"}),
            "output_path": str(out_path),
        },
        npc=npc,
    )

    assert "output" in result
    payload = json.loads(result["output"])
    assert payload["plot_type"] == "hist1d"
    assert os.path.isfile(payload["path"])


def test_hist2d_jinx(tmp_path):
    team = Team(team_path=TEAM_PATH)
    npc = team.npcs["chroptiks"]

    x = np.random.randn(100).tolist()
    y = (np.array(x) + np.random.randn(100)).tolist()
    out_path = tmp_path / "hist2d.png"
    result = npc.jinxes_dict["hist2d_plot"].execute(
        input_values={
            "data_json": json.dumps({"x": x, "y": y}),
            "kwargs_json": json.dumps({"nx": 20, "ny": 20}),
            "output_path": str(out_path),
        },
        npc=npc,
    )

    payload = json.loads(result["output"])
    assert payload["plot_type"] == "hist2d"
    assert os.path.isfile(payload["path"])


def test_quick_summary_jinx(tmp_path):
    team = Team(team_path=TEAM_PATH)
    npc = team.npcs["chroptiks"]

    x = np.random.randn(100).tolist()
    y = (np.array(x) + np.random.randn(100)).tolist()
    out_path = tmp_path / "summary.png"
    result = npc.jinxes_dict["quick_summary_plot"].execute(
        input_values={
            "data_json": json.dumps({"x": x, "y": y}),
            "plot_type": "auto",
            "kwargs_json": json.dumps({}),
            "output_path": str(out_path),
        },
        npc=npc,
    )

    payload = json.loads(result["output"])
    assert "path" in payload
    assert os.path.isfile(payload["path"])
