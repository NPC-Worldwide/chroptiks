import os

import pytest

pytest.importorskip("npcpy")
mcp = pytest.importorskip("mcp")

from chroptiks.mcp_server import ChroptiksServerState, build_server, discover_team_path


def test_team_path_discovery():
    path = discover_team_path()
    assert os.path.isdir(path)
    assert path.endswith("npc_team")


def test_server_state_loads():
    team_path = discover_team_path()
    state = ChroptiksServerState(team_path=team_path)
    assert state.active_npc is not None
    assert state.active_npc.name == "chroptiks"
    assert len(state.team.jinxes_dict) >= 8


def test_mcp_server_builds():
    team_path = discover_team_path()
    state = ChroptiksServerState(team_path=team_path)
    server = build_server(state)
    assert server is not None
    tool_names = getattr(server._tool_manager, "_tools", {}).keys()
    assert "hist1d_plot" in tool_names
    assert "hist2d_plot" in tool_names
    assert "scatter_plot" in tool_names
